"""Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da Primera B colombiana (1991-2025,
"Primera B <ano> (Colombia)"; 1995-96, 1996-97, 2021-I e 2021-II à parte) para data/coleta/col-2/wikipedia/es_<chave>.txt.
São a base dos jogos onde a RSSSF não tem e a conferência onde tem.

Uso: python coleta/col-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "col-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

PAGINAS = {**{str(a): f"Primera B {a} (Colombia)" for a in range(1991, 2026) if a not in (1995, 1996, 2021)},
           "1995": "Primera B 1995 (Colombia)", "1995-96": "Primera B 1995-96 (Colombia)", "1996-97": "Primera B 1996-97 (Colombia)",
           "1997": "Primera B 1997 (Colombia)",
           "2021-I": "Primera B 2021-I (Colombia)", "2021-II": "Primera B 2021-II (Colombia)"}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=1.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)} bytes{' REDIRECT ' + t[:80] if t.startswith('#RED') else ''}", flush=True)
