"""Baixa da Wikipédia em espanhol o texto-fonte das temporadas da Primera B Metropolitana que a RSSSF não traz para
data/coleta/arg-3/wikipedia/es_<chave>.txt: 2012-13 (a página anual da RSSSF não tem o 3º nível) e 2026.

Uso: python coleta/arg-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "arg-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
PAGINAS: dict[str, list[str]] = {
    "2012-13": ["Campeonato de Primera B 2012-13 (Argentina)"],
    "2026": ["Campeonato de Primera B 2026 (Argentina)"],
}


def baixar(chave: str, titulos: list[str]) -> str | None:
    destino = PASTA / f"es_{chave}.txt"
    for titulo in titulos:
        for _ in range(3):   # segue até dois redirecionamentos
            b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), destino, espera=1.0)
            if b is None:
                break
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
    PASTA.mkdir(parents=True, exist_ok=True)
    for chave, titulos in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulos)
        print(f"{chave}:{'404' if t is None else len(t)}", end="  ", flush=True)
    print()
