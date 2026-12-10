"""Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão paraguaia para data/coleta/par-2/wikipedia/:
- temporadas: "División Intermedia <ano>" (1998-2025, sem 2020: campeonato cancelado) -> es_<ano>.txt;
- o artigo da División Intermedia (es_geral.txt), com a lista de campeões desde 1910 ("Segunda División de Paraguay",
  es_segunda.txt, é só um redirecionamento para ele);
- o anexo de resultados de 2011 (es_2011-anexo.txt).

Uso: python coleta/par-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "par-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

PAGINAS = {
    **{str(a): f"División Intermedia {a}" for a in range(1998, 2026) if a != 2020},
    "geral": "División Intermedia (Paraguay)", "segunda": "Segunda División de Paraguay",
    # 2011: a página só tem a matriz de resultados (sem data, com células que não fecham com a tabela); o anexo tem os jogos
    # rodada a rodada, com data
    "2011-anexo": "Anexo:Resultados del Torneo de la División Intermedia de Paraguay 2011",
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=2.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)} bytes{' REDIRECT ' + t[:80] if t.startswith('#RED') else ''}", flush=True)
