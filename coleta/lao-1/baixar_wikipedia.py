"""Baixa da Wikipédia em inglês, para data/coleta/lao-1/wikipedia/:
- o artigo da liga ("Lao League 1", en_lao_league_1.txt: a história, os campeões e os links das temporadas) e o do
  futebol no país ("Football in Laos");
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2015.txt", "2024-25.txt"), pelo nome do link
  ("2015 Lao Premier League", "2020 Lao League 1", "2024–25 Lao League 1"; também "Lao League" dos anos antigos).
  Redirecionamento é seguido; o artigo que não existe fica de fora (404).
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas ("name_XXX=[[...]]") e nos resultados, para a
  identidade (clubes/). Redirecionamento é seguido.

Uso: python coleta/lao-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "lao-1" / "wikipedia"
PAGINAS = {"en_lao_league_1": "Lao League 1", "en_football_in_laos": "Football in Laos"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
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
    """{"2024-25": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_lao_league_1.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Lao (?:Premier )?League(?: 1)?)(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas e nas matrizes dos artigos de temporada."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", t))
        alvos |= set(re.findall(r"team\d+\s*=\s*\[\[([^|\]#]+)", t))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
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
