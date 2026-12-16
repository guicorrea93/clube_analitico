"""Baixa da Wikipédia em inglês, para data/coleta/aus-1/wikipedia/:
- os artigos das ligas ("A-League Men", en_aleague.txt; "National Soccer League", en_nsl.txt) e a lista de campeões
  ("List of Australian soccer champions", en_campeoes.txt);
- o artigo de cada temporada (temporadas/<temporada>.txt, com a tabela final, a fase final e, nas mais novas, a matriz
  de resultados), tentando os nomes de cada época ("1977 National Soccer League", "2005–06 A-League", "2023–24 A-League
  Men");
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_aus.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/aus-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "aus-1" / "wikipedia"
PAGINAS = {"en_aleague": "A-League_Men", "en_nsl": "National_Soccer_League",
           "en_campeoes": "List_of_Australian_soccer_champions"}
FORA_DOS_CLUBES = re.compile(r"AFC|OFC|Asian|rivalry|Cup|Shield|Champions|national|season|League\b(?! FC)|Grand Final|"
                             r"Derby")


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


def candidatos(tp: str) -> list[str]:
    """Títulos possíveis do artigo da temporada, na ordem de tentativa."""
    a = int(tp[:4])
    rot = tp.replace("/", "–")
    if a <= 2003:
        nomes = ["National Soccer League", "NSL season"]
    elif a <= 2020:
        nomes = ["A-League", "A-League Men"]
    else:
        nomes = ["A-League Men", "A-League"]
    return [f"{rot} {n}" for n in nomes]


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[([^|\]#]+?(?:F\.C\.|FC|F\.C|S\.C\.|SC|United|City|Club|Hellas|Juventus|Wanderers|"
                               r"Victory|Roar|Glory|Mariners|Jets|Phoenix|Heart|Olympic|Knights|Strikers)[^|\]#]*)"
                               r"(?:\|[^\]]*)?\]\]", t):
            if not FORA_DOS_CLUBES.search(alvo):
                alvos.add(alvo.strip())
    return sorted(alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(AQUI))
    from campeoes import lista  # noqa: E402
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for x in lista():
        tp = x["temporada"]
        destino = PASTA / "temporadas" / f"{tp.replace('/', '-')}.txt"
        achou = None
        for titulo in candidatos(tp):
            if baixar(titulo, destino):
                achou = titulo
                break
        print(tp, achou or "404", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
