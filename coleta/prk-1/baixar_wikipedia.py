"""Baixa da Wikipédia em inglês, para data/coleta/prk-1/wikipedia/:
- o artigo da liga ("DPR Korea Premier Football League", en_dpr_korea_premier_football_league.txt: a história, os
  campeões e os links das temporadas);
- o artigo do futebol no país ("Football in North Korea", en_football_in_north_korea.txt), o da federação e a lista
  de campeões ("List of North Korean football champions", en_list_of_north_korean_football_champions.txt);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2017-18.txt", "2013.txt"), pelo nome do link
  ("2017–18 DPR Korea Premier Football League", "2013 DPR Korea Premier Football League" e parecidos).
- com --clubes, os artigos dos clubes (clubes/<título>.txt): todos os links "[[... Sports Club]]", "[[... SC]]" e
  "[[... Sports Group]]" dos artigos baixados, mais CLUBES_EXTRA (o campeão de 1989, a universidade de 1995 e o time do
  Exército de 2017). É a base da identidade dos clubes (clubes_prk.py).
Redirecionamento é seguido.

Uso: python coleta/prk-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "prk-1" / "wikipedia"
PAGINAS = {"en_dpr_korea_premier_football_league": "DPR Korea Premier Football League",
           "en_football_in_north_korea": "Football in North Korea",
           "en_dpr_korea_football_association": "DPR Korea Football Association",
           "en_list_of_north_korean_football_champions": "List of North Korean football champions"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
CLUBES_EXTRA = ["Chandongja Sports Club", "Ch'andongja Sports Club", "Chadongcha Sports Club",
                "North Hwanghae Provincial College of Physical Education", "February 8 Sports Club"]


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
    """{"2017-18": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_dpr_korea_premier_football_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:DPR Korea|North Korean?) (?:Premier Football League|Premier League|League|"
              r"Football League|Championship|First Class League|Highest Class Football League))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube ligados nos artigos já baixados."""
    alvos = set()
    for f in list(PASTA.glob("*.txt")) + list((PASTA / "temporadas").glob("*.txt")):
        alvos |= set(re.findall(r"\[\[([^\]|#]*(?:Sports Club|SC|Sports Group))\s*[\]|]", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes() + CLUBES_EXTRA:
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
