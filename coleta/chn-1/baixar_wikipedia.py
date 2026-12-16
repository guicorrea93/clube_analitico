"""Baixa da Wikipédia em inglês, para data/coleta/chn-1/wikipedia/:
- os artigos da liga ("List of Chinese football champions", en_campeoes.txt: os campeões e vices desde 1951 e os links
  das temporadas; "Chinese Super League", en_csl.txt: a história);
- o artigo de cada temporada (temporadas/<ano>.txt, com a tabela final e, em várias, a matriz de resultados):
  "1987 Chinese Jia-A League" ... "2003 Chinese Jia-A League" e "2004 Chinese Super League" em diante (os nomes dos
  links da lista de campeões);
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_chn.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/chn-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "chn-1" / "wikipedia"
PAGINAS = {"en_campeoes": "List_of_Chinese_football_champions", "en_csl": "Chinese_Super_League"}
FORA_DOS_CLUBES = re.compile(r"AFC|Asian|Cup|Champions|national|National|season|League\b|Stadium|Derby|derby|Association")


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


def candidatos(ano: int) -> list[str]:
    """Títulos possíveis do artigo da temporada, na ordem de tentativa."""
    nomes = ["Chinese Jia-A League"] if ano <= 2003 else ["Chinese Super League"]
    return [f"{ano} {n}" for n in nomes]


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[([^|\]#]+?\b(?:F\.C\.|FC|Football Club|Football Team))(?:\|[^\]]*)?\]\]", t):
            if not FORA_DOS_CLUBES.search(alvo):
                alvos.add(alvo.strip())
    return sorted(alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for ano in range(1994, 2027):   # parte 1 (1994 a 2026); a parte 2 traz 1987 a 1993
        destino = PASTA / "temporadas" / f"{ano}.txt"
        achou = None
        for titulo in candidatos(ano):
            if baixar(titulo, destino):
                achou = titulo
                break
        print(ano, achou or "404", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
