"""Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível chileno para data/coleta/chi-3/wikipedia/
es_<chave>.txt:
- Tercera División (o 3º nível de 1981 a 2011): "Tercera División de Chile <ano>" (1981-2008; 1985 em dois torneios,
  "Torneo Apertura/Clausura de la Tercera División de Chile 1985"), "Tercera División A de Chile <ano>" (2009-2011) e o
  artigo geral (es_tercera.txt, com o historial de campeões e vices);
- Segunda División Profesional (o 3º nível de 2012 em diante): "Segunda División Profesional de Chile <temporada>", os
  torneios de Transición de 2013 e 2017, "Liga de Segunda 2026" e o artigo geral (es_segunda.txt, com o historial).
Os títulos antigos redirecionam: o download segue o redirecionamento e grava a página de destino. Baixa também a lista de
campeões do 3º nível da RSSSF (chile3champ.html, 1981-2012) em data/coleta/chi-3/rsssf/.

Uso: python coleta/chi-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "chi-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

_TD, _SDP = "Tercera División de Chile", "Segunda División Profesional de Chile"
PAGINAS = {
    "tercera": "Tercera División A de Chile", "segunda": "Liga de Segunda",
    **{str(a): f"{_TD} {a}" for a in range(1981, 2009) if a != 1985},
    "1985-A": f"Torneo Apertura de la {_TD} 1985", "1985-C": f"Torneo Clausura de la {_TD} 1985",
    **{str(a): f"Tercera División A de Chile {a}" for a in range(2009, 2012)},
    "2012": f"{_SDP} 2012", "2013-T": f"Torneo Transición de la {_SDP} 2013",
    **{f"{a}-{(a + 1) % 100:02d}": f"{_SDP} {a}-{(a + 1) % 100:02d}" for a in range(2013, 2017)},
    "2017-T": f"Torneo Transición de la {_SDP} 2017",
    **{str(a): f"{_SDP} {a}" for a in range(2018, 2026)},
    "2026": "Liga de Segunda 2026",
}


def baixar(chave: str, titulo: str) -> str | None:
    destino = PASTA / f"es_{chave}.txt"
    for _ in range(3):   # segue até dois redirecionamentos
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), destino, espera=1.0)
        if b is None:
            return None
        t = b.decode("utf-8", "ignore")
        m = re.match(r"#(?:REDIRECT|REDIRECCIÓN)\s*\[\[([^\]|#]+)", t, re.I)
        if not m:
            return t
        destino.unlink()
        titulo = m.group(1).strip()
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    if not alvo:
        pegar("https://www.rsssf.org/tablesc/chile3champ.html", PASTA.parent / "rsssf" / "chile3champ.html")
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(chave, "404" if t is None else f"{len(t)} bytes", flush=True)
