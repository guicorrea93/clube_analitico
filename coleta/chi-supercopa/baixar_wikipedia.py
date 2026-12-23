"""Baixa as páginas da Wikipédia em espanhol da Supercopa de Chile (o palmarés e a página de cada edição, 2013-2026) para
data/coleta/chi-supercopa/wikipedia/es_<chave>.txt (wikitexto cru, action=raw), com espera entre os pedidos. Não baixa de
novo o que já existe (--de-novo baixa tudo).

Uso: python coleta/chi-supercopa/baixar_wikipedia.py [--de-novo]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = RAIZ / "data" / "coleta" / "chi-supercopa" / "wikipedia"
PAGINAS = {"palmares": "Supercopa de Chile", **{str(a): f"Supercopa de Chile {a}" for a in range(2013, 2027)}}


def url(titulo: str) -> str:
    return "https://es.wikipedia.org/w/index.php?" + urllib.parse.urlencode({"title": titulo, "action": "raw"})


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    de_novo = "--de-novo" in sys.argv
    for chave, titulo in PAGINAS.items():
        b = pegar(url(titulo), PASTA / f"es_{chave}.txt", espera=1.5, de_novo=de_novo)
        print(chave, titulo, len(b) if b else "NÃO EXISTE", flush=True)
