"""Baixa da Wikipédia em inglês, para data/coleta/irq-1/wikipedia/:
- os artigos da liga ("Iraq Stars League", en_isl.txt, e "List of Iraqi football champions", en_campeoes.txt: a
  história, os campeões e os links das temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt, com a tabela final e, nas mais novas, a matriz de
  resultados), pelo nome do link da lista de campeões ("1974–75 Iraqi National League", "1995–96 Iraqi Advanced League",
  "2000–01 Iraqi Elite League", "2023–24 Iraq Stars League"...); 1988/89 tem dois ("Iraqi National League" e "Iraqi
  Pan-National League", a fase nacional); fora os de outras competições (a 2ª divisão "Premier Division League", a
  copa do Golfo);
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_irq.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/irq-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "irq-1" / "wikipedia"
PAGINAS = {"en_isl": "Iraq_Stars_League", "en_campeoes": "List_of_Iraqi_football_champions"}
FORA_DOS_CLUBES = re.compile(r"AFC|Asian|Cup|Champions|national|National|season|League\b|Stadium|Derby|derby|Association")
FORA_DAS_TEMPORADAS = re.compile(r"Premier Division League|AGCFF|Gulf")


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


def temporadas() -> dict[str, list[str]]:
    """{"1974/75": [títulos dos artigos]} pelos links dos artigos da liga."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS)
    saida: dict[str, list[str]] = {}
    for tit in sorted(set(re.findall(r"\[\[((?:19|20)\d\d[–-]\d\d(?:\d\d)?\s[^|\]]*(?:League|Division)[^|\]]*)", t))):
        if FORA_DAS_TEMPORADAS.search(tit):
            continue
        m = re.match(r"(\d{4})[–-](\d{2})(\d{2})?", tit)
        tp = f"{m.group(1)}/{(m.group(3) or m.group(2))}"
        saida.setdefault(tp, []).append(tit)
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[([^|\]#]+?\b(?:SC|S\.C\.|FC|F\.C\.|Club))(?:\|[^\]]*)?\]\]", t):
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
    for tp, titulos in temporadas().items():
        for k, titulo in enumerate(titulos):
            nome = tp.replace("/", "-") + ("" if k == 0 else f"_{k + 1}")
            n = baixar(titulo, PASTA / "temporadas" / f"{nome}.txt")
            print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
