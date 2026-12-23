"""Baixa da Wikipédia em inglês, para data/coleta/mya-1/wikipedia/:
- o artigo da liga ("Myanmar National League", hoje um redirecionamento para "M League"; en_myanmar_national_league.txt:
  a história, os campeões e os links das temporadas);
- o artigo do futebol do país ("Football in Myanmar", en_football_in_myanmar.txt) e o da liga antiga, se houver;
- o artigo de cada temporada (temporadas/<temporada>.txt: "2013.txt", "2024-25.txt"), pelo nome do link ("2013 Myanmar
  National League", "2024–25 Myanmar National League"...);
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/; os links dos "name_XXX=").
Redirecionamento é seguido.

Uso: python coleta/mya-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mya-1" / "wikipedia"
PAGINAS = {"en_myanmar_national_league": "Myanmar National League",
           "en_football_in_myanmar": "Football in Myanmar",
           "en_list_of_myanmar_football_champions": "List of Myanmar football champions",
           "en_myanmar_premier_league": "Myanmar Premier League"}
# artigos de temporada que o artigo da liga não liga: os da Myanmar Premier League (1996-2009), ligados pelo artigo dela
TEMPORADAS_EXTRA: dict[str, str] = {f"premier-{a}": f"{a} Myanmar Premier League" for a in (2000, 2003, 2004, 2005, 2006,
                                                                                         2007, 2008)}


def baixar(titulo: str, destino: Path, saltos: int = 3) -> int | None:
    url = "https://en.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2013": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_myanmar_national_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Myanmar National League|MNL|M League|Myanmar Premier League))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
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
