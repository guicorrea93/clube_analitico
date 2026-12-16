"""Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão venezuelana (2000/01 a 2026; os
títulos são os links do historial do artigo "Segunda División de Venezuela", que também é baixado, como es_principal.txt)
para data/coleta/ven-2/wikipedia/es_<chave>.txt. Os títulos antigos ("Segunda División Venezolana 2011/12") redirecionam:
o download segue o redirecionamento e grava a página de destino.

São a base dos jogos de 2011/12 a 2026 e a conferência (campeão, vice) de 2000/01 a 2010/11.

Uso: python coleta/ven-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ven-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

_SDV = "Segunda División Venezolana"
PAGINAS = {
    "principal": "Segunda División de Venezuela",
    **{f"{a}-{(a + 1) % 100:02d}": f"{_SDV} {a}/{(a + 1) % 100:02d}" for a in range(2000, 2015) if a != 2008},
    "2008-09": "Segunda División de Venezuela 2008/09",
    "2015": f"Torneo de Adecuación 2015 ({_SDV})",
    **{str(a): f"Segunda División de Venezuela {a}" for a in range(2016, 2027)},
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
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(chave, "404" if t is None else f"{len(t)} bytes", flush=True)
