"""Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível paraguaio (Primera B, região de Assunção) para
data/coleta/par-3/wikipedia/:
- temporadas: "Primera de Ascenso <ano>" (2005-2007), "Primera División B <ano>" (2008-2016) e "Primera División B <ano>
  (Paraguay)" (2017-2026, sem 2020: campeonato cancelado) -> es_<ano>.txt;
- o artigo "Primera División B Metropolitana (Paraguay)" (es_geral.txt), com a lista de campeões e vices desde 1939.
E a lista de campeões do 3º nível da RSSSF (para3champ.html) em data/coleta/par-3/rsssf/.

Uso: python coleta/par-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "par-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"


def _titulo(a: int) -> str:
    if a <= 2007:
        return f"Primera de Ascenso {a}"
    return f"Primera División B {a}" if a <= 2016 else f"Primera División B {a} (Paraguay)"


PAGINAS = {
    **{str(a): _titulo(a) for a in range(2005, 2027) if a != 2020},
    "geral": "Primera División B Metropolitana (Paraguay)",
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    if not alvo:
        pegar("https://www.rsssf.org/tablesp/para3champ.html", PASTA.parent / "rsssf" / "para3champ.html")
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=2.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)} bytes{' REDIRECT ' + t[:80] if t.startswith('#RED') else ''}", flush=True)
