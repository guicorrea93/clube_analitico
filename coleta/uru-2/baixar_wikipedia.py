"""Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão uruguaia para data/coleta/uru-2/wikipedia/:
- temporadas: "Campeonato Uruguayo de Primera División "B" <ano>" (1942-1955, 1960, 1970, 1993, 1995) e "Campeonato Uruguayo
  de Segunda División <ano>" (2005, 2006, 2009-10 a 2015-16, 2016 a 2025) -> es_<chave>.txt;
- listas de campeões de antes de 1942: "Segunda División de Uruguay (1903-1914)" (es_1903-1914.txt) e "Divisional Intermedia
  de Fútbol de Uruguay" (es_intermedia.txt); o artigo da Segunda División Profesional (es_geral.txt).

Uso: python coleta/uru-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uru-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

_B = 'Campeonato Uruguayo de Primera División "B" {}'
_S = "Campeonato Uruguayo de Segunda División {}"
PAGINAS = {
    **{str(a): _B.format(a) for a in [*range(1942, 1956), 1960, 1970, 1993, 1995]},
    "2005": _S.format(2005), "2006": _S.format(2006),
    **{f"{a}-{(a + 1) % 100:02d}": _S.format(f"{a}-{(a + 1) % 100:02d}") for a in range(2009, 2016)},
    **{str(a): _S.format(a) for a in range(2016, 2026)},
    "1903-1914": "Segunda División de Uruguay (1903-1914)", "intermedia": "Divisional Intermedia de Fútbol de Uruguay",
    "geral": "Segunda División Profesional de Uruguay",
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
