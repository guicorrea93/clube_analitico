"""Baixa da Wikipédia em espanhol o texto-fonte das páginas "Segunda Categoría de Ecuador <ano>" de 2011 a 2026 para
data/coleta/ecu-3/wikipedia/es_<ano>.txt (a etapa nacional dessas edições e a ficha, segunda fonte do campeão e do vice).

Uso: python coleta/ecu-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ecu-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
PAGINAS = {str(a): f"Segunda Categoría de Ecuador {a}" for a in range(2011, 2027)}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    PASTA.mkdir(parents=True, exist_ok=True)
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=2.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)}{' REDIRECT ' + t[:60] if t.startswith('#RED') else ''}", end="; ", flush=True)
