"""Baixa da Wikipédia em inglês, para data/coleta/idn-1/wikipedia/ (wikitexto, action=raw; redirecionamento seguido):
- os artigos das ligas (a história, os campeões e os links das temporadas): a Super League atual (o mesmo artigo da
  Liga 1 e da Indonesia Super League, que redirecionam para ele), a Liga Indonesia Premier Division (1ª divisão de
  1994/95 a 2007/08, 2ª de 2008/09 em diante), a Galatama (1979-1994), a Perserikatan
  (amadora, 1930/1951-1994), a Indonesian Premier League (LPI, 2011-2013), o Indonesia Soccer Championship (2016) e a
  lista de campeões ("List of Indonesian football champions");
- o artigo de cada temporada (temporadas/<temporada com hífen>_<liga>.txt: "1994-95_premier-division.txt",
  "2014_isl.txt", "2025-26_super-league.txt"), pelos links desses artigos.
- com --clubes: os artigos dos clubes ligados nas tabelas e nos jogos dos artigos das temporadas ("name_XXX = [[...]]",
  "team1 = [[...]]"), em clubes/<título>.txt (os ":id:" da Wikipédia em indonésio, em clubes/id_<título>.txt), para a
  identidade dos clubes (clubes_idn.py).

Uso: python coleta/idn-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "idn-1" / "wikipedia"
PAGINAS = {
    "en_super_league": "Super League (Indonesia)",
    "en_premier_division": "Liga Indonesia Premier Division",
    "en_galatama": "Galatama",
    "en_perserikatan": "Perserikatan",
    "en_lpi": "Indonesian Premier League",
    "en_tsc": "2016 Indonesia Soccer Championship A",
    "en_campeoes": "List of Indonesian football champions",
}
# liga do link de temporada -> sufixo do arquivo (só a 1ª divisão: a 2ª, "Liga 2", "First Division", fica de fora)
LIGAS = [
    (r"Super League \(Indonesia\)", "super-league"),
    (r"Liga 1 \(Indonesia\)", "liga-1"),
    (r"Liga 1", "liga-1"),
    (r"Indonesia Super League", "isl"),
    (r"Liga Indonesia Premier Division", "premier-division"),
    (r"Liga Indonesia", "premier-division"),
    (r"Indonesian Premier League", "lpi"),
    (r"Indonesia Soccer Championship A", "tsc"),
    (r"Galatama", "galatama"),
    (r"Perserikatan", "perserikatan"),
]


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#(?:REDIRECT|ALIH)\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"1994-95_premier-division": título do artigo} pelos links dos artigos das ligas."""
    saida = {}
    for f in PASTA.glob("en_*.txt"):
        t = f.read_text(encoding="utf-8")
        for tit in set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? [^\]|#]+?)\s*(?=[\]|#])", t)):
            tp, resto = re.match(r"(\d{4}(?:[–-]\d{2,4})?) (.+)", tit).groups()
            for padrao, suf in LIGAS:
                if re.fullmatch(padrao, resto):
                    ano = int(tp[:4])
                    # a Premier Division vira 2ª divisão em 2008/09; 2026/27 está em andamento
                    if (suf == "premier-division" and ano >= 2008) or ano >= 2026:
                        break
                    saida.setdefault(tp.replace("–", "-") + "_" + suf, tit)
                    break
    return dict(sorted(saida.items()))


def clubes() -> list[str]:
    """Os artigos dos clubes ligados nos artigos das temporadas (sem a Perserikatan)."""
    arts = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        if "perserikatan" in f.name:
            continue
        t = f.read_text(encoding="utf-8")
        arts |= {v.strip() for v in re.findall(r"\|\s*(?:name_[^\s=|]+|team[12])\s*=\s*\[\[([^|\]#]+)", t)}
    return sorted(a for a in arts if "All-Star" not in a)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--clubes" in sys.argv:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            lingua, t = ("id", titulo[4:]) if titulo.startswith(":id:") else ("en", titulo)
            nome = ("id_" if lingua == "id" else "") + re.sub(r'[\\/:*?"<>|]', "_", t)
            n = baixar(t, PASTA / "clubes" / f"{nome}.txt", lingua=lingua)
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
        raise SystemExit
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
