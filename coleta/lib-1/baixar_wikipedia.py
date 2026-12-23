"""Baixa da Wikipédia em inglês, para data/coleta/lib-1/wikipedia/:
- o artigo da liga ("Lebanese Premier League", en_lebanese_premier_league.txt: a história, os campeões e os links das
  temporadas) e o da lista de campeões, se houver ("List of Lebanese football champions");
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1996-97.txt", "2023-24.txt"), pelo nome do link
  ("2023–24 Lebanese Premier League");
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/; os links dos "name_XXX=").
  Redirecionamento é seguido.

Uso: python coleta/lib-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "lib-1" / "wikipedia"
PAGINAS = {"en_lebanese_premier_league": "Lebanese Premier League",
           "en_football_in_lebanon": "Football in Lebanon",
           "en_lista_campeoes": "List of Lebanese football champions"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
# os campeões antigos, que não aparecem nas tabelas das temporadas que a Wikipédia tem
CLUBES_EXTRA: list[str] = ["Al Nahda SC", "AS DPHB", "Homenetmen Beirut (football)", "Homenmen AA Beirut",
                           "Racing Club Beirut", "Al Shabiba Mazraa Beirut", "Olympic Beirut", "Nejmeh SC", "Al Ansar FC",
                           "Sagesse SC", "Al Ahed FC", "Safa SC"]


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#(?:REDIRECT|تحويل)\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2008-09": título do artigo} pelos links do artigo da liga e da lista de campeões (só a 1ª divisão)."""
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Lebanese (?:Premier League|First Division|Championship))(?=[\]|#])"
    for nome in ("en_lebanese_premier_league", "en_lista_campeoes"):
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit in sorted(set(re.findall(padrao, arq.read_text(encoding="utf-8")))):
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
    liga = (PASTA / "en_lebanese_premier_league.txt").read_bytes()
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # as temporadas antigas (até 1972/73) redirecionam para o artigo da liga: não guarda a cópia
        if n is not None and destino.read_bytes() == liga:
            destino.unlink()
            print(tp, titulo, "redireciona para a liga", flush=True)
            continue
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes() + CLUBES_EXTRA:
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
