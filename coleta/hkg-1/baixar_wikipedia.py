"""Baixa da Wikipédia em inglês, para data/coleta/hkg-1/wikipedia/:
- o artigo da liga atual ("Hong Kong Premier League", en_hong_kong_premier_league.txt), o da antiga 1ª divisão ("Hong
  Kong First Division League", en_hong_kong_first_division_league.txt; desde 2014/15 é a 2ª divisão) e a lista de
  campeões ("List of Hong Kong football champions", en_list_of_hong_kong_football_champions.txt: campeão, vice, 3º e
  artilheiro de cada temporada, de 1908/09 a 2025/26, e os links das temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1908-09.txt", "2023-24.txt"), pelos links da lista
  de campeões ("1908–09 Hong Kong First Division League" até 2013/14, "2014–15 Hong Kong Premier League" depois). Os
  artigos "Hong Kong First Division League" de 2014/15 em diante são da 2ª divisão e ficam de fora.
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/; os links dos "name_XXX="). Fica para
  depois do escopo.
Redirecionamento é seguido.

Uso: python coleta/hkg-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "hkg-1" / "wikipedia"
LISTA = "en_list_of_hong_kong_football_champions"
PAGINAS = {"en_hong_kong_premier_league": "Hong Kong Premier League",
           "en_hong_kong_first_division_league": "Hong Kong First Division League",
           LISTA: "List of Hong Kong football champions"}
# artigos de temporada que a lista não liga (preenchido depois de ver a lista, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}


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
    """{"1908-09": título do artigo} pelos links da lista de campeões (só a 1ª divisão de cada época)."""
    t = (PASTA / f"{LISTA}.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}[–-]\d{2,4} Hong Kong (?:First Division League|Premier League))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}[–-]\d{2,4})", tit).group(1).replace("–", "-")
        ano = int(tp[:4])
        # a "First Division" é a 1ª divisão até 2013/14; a "Premier League", de 2014/15 em diante; 2026/27, em
        # andamento, fica de fora
        if ("Premier" in tit) == (ano >= 2014) and ano < 2026:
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
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
