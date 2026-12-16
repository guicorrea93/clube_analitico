"""Baixa da Wikipédia em inglês, para data/coleta/tha-1/wikipedia/:
- a lista de campeões ("List of Thai football champions", en_campeoes.txt: campeão, vice e 3º de cada temporada da
  liga) e o artigo da liga ("Thai League 1", en_thai_league_1.txt);
- o artigo de cada temporada (temporadas/<temporada>.txt, com a tabela final e, nas mais novas, a matriz de
  resultados), pelos links da lista de campeões: a tabela onde a RSSSF não tem e a terceira fonte;
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_tha.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/tha-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tha-1" / "wikipedia"
PAGINAS = {"en_campeoes": "List_of_Thai_football_champions", "en_thai_league_1": "Thai_League_1"}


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


FORA_DOS_CLUBES = re.compile(r"AFC|ASEAN|Asian|Leicester|Manchester|Al-Shabab|Balestier|Home United|Kingfisher|Navbakhor|"
                             r"Singapore|TSW|Tampines|Woodlands|rivalry")


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem os estrangeiros e as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[([^|\]#]+?(?:F\.C\.|FC|F\.C|S\.C\.|United|Club)[^|\]#]*)(?:\|[^\]]*)?\]\]", t):
            if not FORA_DOS_CLUBES.search(alvo):
                alvos.add(alvo.strip())
    return sorted(alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


def temporadas() -> dict[str, str]:
    """{temporada ("1996/97", "2006"): título do artigo}, dos links da lista de campeões da era da liga."""
    t = (PASTA / "en_campeoes.txt").read_text(encoding="utf-8")
    t = t[t.find("=== Early Professional era"):t.find("==Total titles")]
    saida = {}
    for titulo, rot in re.findall(r"\[\[([^|\]]+)\|(\d{4}(?:[–-]\d{2})?)\]\]", t):
        saida.setdefault(rot.replace("–", "/").replace("-", "/"), titulo)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp.replace('/', '-')}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
