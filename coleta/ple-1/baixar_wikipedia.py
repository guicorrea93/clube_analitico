"""Baixa da Wikipédia em inglês, para data/coleta/ple-1/wikipedia/:
- o artigo da liga da Cisjordânia ("West Bank Premier League", en_west_bank_premier_league.txt: a história, os
  campeões e os links das temporadas), o da liga de Gaza ("Gaza Strip League", en_gaza_strip_league.txt), o do futebol
  no país ("Football in the State of Palestine") e o da federação ("Palestinian Football Association");
- o artigo de cada temporada (temporadas/<temporada>.txt: "2019-20.txt"), pelos links dos artigos
  ("2019–20 West Bank Premier League"...). As temporadas de Gaza levam o sufixo "-gaza" ("2019-20-gaza.txt");
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/). Redirecionamento é seguido.

Uso: python coleta/ple-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ple-1" / "wikipedia"
PAGINAS = {"en_west_bank_premier_league": "West Bank Premier League", "en_gaza_strip_league": "Gaza Strip League",
           "en_football_in_palestine": "Football in the State of Palestine",
           "en_palestinian_football_association": "Palestinian Football Association",
           "en_palestine_cup": "Palestine Cup"}
# artigos de temporada que os artigos da liga não ligam (preenchido depois de ver os artigos, se faltar algum)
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
    """{"2019-20": título do artigo} pelos links dos artigos da liga (a de Gaza com sufixo)."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:West Bank Premier League|West Bank League|Gaza Strip League|West Bank First Division))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if "Gaza" in tit:
            tp += "-gaza"
        elif "First Division" in tit:
            tp += "-1st"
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
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que ainda não existe redireciona para o da liga: não guarda
        if n is not None and any(destino.read_bytes() == (PASTA / f"{p}.txt").read_bytes()
                                 for p in PAGINAS if (PASTA / f"{p}.txt").exists()):
            destino.unlink()
            n = "redireciona para o artigo da liga"
        print(tp, titulo, "404" if n is None else (f"{n} bytes" if isinstance(n, int) else n), flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
