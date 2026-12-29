"""Baixa da Wikipédia em espanhol o texto-fonte (wikitexto) das páginas do 3º nível uruguaio para data/coleta/uru-3/wikipedia/
(parte 3b do parecer de 23/12/2026; antes o arquivo era a cópia do da uru-2 e baixava as páginas da 2ª divisão):
- "Primera División Amateur de Uruguay" (es_primera_amateur.txt): a tabela "Ediciones disputadas" (1972-2026: campeão,
  subcampeão, goleador), 2ª fonte do artilheiro (D-75, URU3-013) e do vice (URU3-015, URU3-016);
- "Tercera categoría de fútbol en Uruguay" (es_tercera_categoria.txt): os títulos por ano de 1913 em diante.

Uso: python coleta/uru-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uru-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

PAGINAS = {"primera_amateur": "Primera División Amateur de Uruguay",
           "tercera_categoria": "Tercera categoría de fútbol en Uruguay"}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=2.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)} bytes{' REDIRECT ' + t[:80] if t.startswith('#RED') else ''}", flush=True)
