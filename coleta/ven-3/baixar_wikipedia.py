"""Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível venezuelano para data/coleta/ven-3/wikipedia/
es_<chave>.txt:
- Segunda División B (o 3º nível de 2006/07 a 2011/12): "Segunda División B de Venezuela <aaaa-aa>" e o artigo geral
  (es_segb.txt, com a lista de campeões e vices);
- Tercera División (o 3º nível de 2012/13 em diante): "Tercera División de Venezuela <ano>", o "Torneo de Adecuación 2015"
  e o artigo geral (es_tercera.txt, com a lista de campeões e vices);
- o artigo "Torneo Aspirantes" (es_aspirantes.txt; o 3º nível de 1999/00 a 2005/06).
Os títulos antigos redirecionam: o download segue o redirecionamento e grava a página de destino. Baixa também a lista de
campeões do 3º e do 4º nível da RSSSF (venez3champ.html) em data/coleta/ven-3/rsssf/.

Uso: python coleta/ven-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ven-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

PAGINAS = {
    "segb": "Segunda División B de Venezuela", "tercera": "Tercera División de Venezuela", "aspirantes": "Torneo Aspirantes",
    **{f"{a}-{(a + 1) % 100:02d}": f"Segunda División B de Venezuela {a}-{(a + 1) % 100:02d}" for a in range(2006, 2012)},
    **{f"{a}-{(a + 1) % 100:02d}": f"Tercera División de Venezuela {a}-{(a + 1) % 100:02d}" for a in range(2012, 2015)},
    "2015": "Torneo de Adecuación 2015 (Tercera División de Venezuela)",
    **{str(a): f"Tercera División de Venezuela {a}" for a in (2016, 2017, 2018, 2019, 2023, 2024)},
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
        pegar("https://www.rsssf.org/tablesv/venez3champ.html", PASTA.parent / "rsssf" / "venez3champ.html")
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(chave, "404" if t is None else f"{len(t)} bytes", flush=True)
