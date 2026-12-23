"""Baixa da Wikipédia em inglês, para data/coleta/tpe-1/wikipedia/:
- os artigos das ligas: "Taiwan Football Premier League" (2017 em diante), "Enterprise Football League" (1983 a 2008)
  e "Intercity Football League" (2007 a 2015/16), mais "Football in Taiwan";
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2018.txt", "2025-26.txt"), pelos links dos
  artigos das ligas ("2018 Taiwan Football Premier League", "2010 Intercity Football League"). O de 2007 e o de 2008 da
  Intercity ficam com o sufixo "-intercity" (no ano a liga principal era a Enterprise). As temporadas de 1983 a 2008
  ("Chinese Taipei National Football League 1999", "Enterprise Football League 2008") saem dos links do artigo da
  Enterprise. Não há artigo de 2023 da TFPL (link vermelho em 23/12/2026).
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/; os links dos "name_XXX=").
Redirecionamento é seguido.

Copiado de coleta/bhr-1/baixar_wikipedia.py (23/12/2026); trocados os artigos, o padrão das temporadas e a pasta.

Uso: python coleta/tpe-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tpe-1" / "wikipedia"
PAGINAS = {"en_taiwan_football_premier_league": "Taiwan Football Premier League",
           "en_enterprise_football_league": "Enterprise Football League",
           "en_intercity_football_league": "Intercity Football League",
           "en_football_in_taiwan": "Football in Taiwan"}
# artigos de temporada que os artigos das ligas não ligam (preenchido depois de ver os artigos, se faltar algum)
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
    """{"2018": título do artigo} pelos links dos artigos das ligas (só a 1ª divisão)."""
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (Taiwan Football Premier League|Intercity Football League|Enterprise Football League))(?=[\]|#])"
    for nome in PAGINAS:
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit, liga in set(re.findall(padrao, arq.read_text(encoding="utf-8"))):
            tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
            if liga.startswith("Intercity") and tp in ("2007", "2008"):
                tp += "-intercity"
            saida[tp] = tit.replace("-", "–") if re.search(r"\d{4}-\d{2}", tit) else tit
    # as temporadas antigas têm o ano no fim: "Chinese Taipei National Football League 1999", "... 2000-01",
    # "Fubon Enterprise Football League 2006", "Enterprise Football League 2008"
    arq = PASTA / "en_enterprise_football_league.txt"
    if arq.exists():
        padrao = (r"\[\[((?:Chinese Taipei National Football League|Fubon Enterprise Football League|"
                  r"Enterprise Football League) (\d{4}(?:-\d{2})?))(?=[\]|#])")
        for tit, tp in set(re.findall(padrao, arq.read_text(encoding="utf-8"))):
            saida[tp] = tit
    return dict(sorted(saida.items()))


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
