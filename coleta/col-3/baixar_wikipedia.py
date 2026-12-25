"""Baixa da Wikipédia em espanhol o texto-fonte das páginas "Primera C <ano> (Colombia)" de 2021 a 2026 para
data/coleta/col-3/wikipedia/es_<ano>.txt (a ficha é a fonte do campeão e do vice dessas edições) e a lista da RSSSF
col3champ.html para data/coleta/col-3/rsssf/.

Uso: python coleta/col-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "col-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

PAGINAS = {str(a): f"Primera C {a} (Colombia)" for a in range(2021, 2027)}
# o artigo da competição (Historial de campeones e Historia): D-204 e D-205 (23/12/2026), COL3-001 a 005 e 009
PAGINAS["historial"] = "Categoría Primera C"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    PASTA.mkdir(parents=True, exist_ok=True)
    pegar("https://www.rsssf.org/tablesc/col3champ.html", PASTA.parent / "rsssf" / "col3champ.html")
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=1.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)} bytes{' REDIRECT ' + t[:80] if t.startswith('#RED') else ''}", flush=True)
