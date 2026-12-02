"""Baixa uma lista de páginas da RSSSF para uma pasta (as que não existem são puladas e listadas).

Uso: python coleta/comum-sulamerica/baixar_rsssf_lista.py <pasta destino> <url base com {p}> <página> [página ...]
Ex.: ... data/coleta/arg-2/rsssf "https://www.rsssf.org/tablesa/{p}.html" arg2-27 arg2-28
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import pegar  # noqa: E402

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pasta, base, paginas = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    pasta.mkdir(parents=True, exist_ok=True)
    faltam = []
    for p in paginas:
        b = pegar(base.format(p=p), pasta / f"{p}.html", tentativas=2)
        if not b or b"404 Not Found" in b[:600] or b"<title>404" in b[:600]:
            (pasta / f"{p}.html").unlink(missing_ok=True)
            faltam.append(p)
        else:
            print(p, len(b), flush=True)
    print("não existem:", " ".join(faltam))
