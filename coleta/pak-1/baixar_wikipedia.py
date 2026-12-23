"""Baixa da Wikipédia em inglês, para data/coleta/pak-1/wikipedia/:
- o artigo da liga ("Pakistan Premier League", en_ppl.txt: a história, os campeões e os links das temporadas), o do
  campeonato nacional de antes ("National Football Championship (Pakistan)", en_national_championship.txt), o da
  2ª divisão ("PFF League", en_pff_league.txt), o do futebol no país (en_football_in_pakistan.txt) e o da federação
  (en_pff.txt: a suspensão da FIFA e a crise da federação);
- o artigo de cada temporada (temporadas/<temporada>.txt: "2018-19.txt", "1984.txt"), pelos links dos artigos.
  Quando o mesmo ano tem mais de um artigo (a liga e o campeonato nacional), o do campeonato leva o sufixo "-nfc";
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/). Redirecionamento é seguido.

Uso: python coleta/pak-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "pak-1" / "wikipedia"
PAGINAS = {"en_ppl": "Pakistan Premier League", "en_national_championship": "National Football Championship (Pakistan)",
           "en_pff_league": "PFF League", "en_football_in_pakistan": "Football in Pakistan",
           "en_pff": "Pakistan Football Federation", "en_list_of_champions": "List of Pakistan football champions"}
# artigos de temporada que os artigos da liga não ligam (preenchido depois de ver os artigos, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
# títulos com o ano diferente do da temporada (o artigo de 2004 é ligado como "2004–05"; o de 2012–13 como "2012")
APELIDOS = {"2004–05 Pakistan Premier League": "2004", "2004 National A Division Football League": "2004",
            "2012 Pakistan Premier League": "2012-13"}


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2018-19": título do artigo} pelos links dos artigos da liga (o campeonato nacional com sufixo "-nfc")."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Pakistan Premier League|Pakistan Premier Football League|"
              r"National Football Championship(?: \(Pakistan\))?|National Football League \(Pakistan\)|"
              r"Pakistan National Football Championship|National A-Division Football Championship|"
              r"National A Division Football League))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if "Championship" in tit:
            tp += "-nfc"
        tp = APELIDOS.get(tit, tp)
        if tp in saida and tit in APELIDOS and saida[tp] not in APELIDOS:
            continue
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]")."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    liga = {(PASTA / f"{n}.txt").read_bytes() for n in PAGINAS if (PASTA / f"{n}.txt").exists()}
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que ainda não existe redireciona para o da liga: não guarda
        if n is not None and destino.read_bytes() in liga:
            destino.unlink()
            n = "redireciona para o artigo da liga"
        # dois títulos que redirecionam para o mesmo artigo: guarda uma vez só
        elif n is not None and any(f != destino and f.read_bytes() == destino.read_bytes()
                                   for f in (PASTA / "temporadas").glob("*.txt")):
            destino.unlink()
            n = "igual a outro artigo já guardado"
        print(tp, titulo, "404" if n is None else (f"{n} bytes" if isinstance(n, int) else n), flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
