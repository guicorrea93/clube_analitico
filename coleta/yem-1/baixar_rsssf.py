"""Baixa as páginas da RSSSF da liga do Iêmen para data/coleta/yem-1/rsssf/: a lista de campeões (yemenchamp.html) e
as páginas das temporadas que ela liga (pasta tablesy/ da RSSSF). A temporada de cada página sai do título dela
(índice rsssf/paginas.json: {arquivo: título}).

Escopo aprovado em 23/12/2026 (opção A): o pacote usa a lista e as páginas de 1990/91 a 2023/24 (ler_rsssf.ARQUIVO);
as páginas do Norte e do Sul, de Áden colonial e da 2025/26 ficam baixadas, mas fora do pacote.

Uso: python coleta/yem-1/baixar_rsssf.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "yem-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesy/"
EXTRA: list[str] = ["yementops.html"]   # páginas que a lista não liga (a lista de artilheiros, ligada só das temporadas; D-75)


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "yemenchamp.html", PASTA / "yemenchamp.html")
    # só as páginas do Iêmen na mesma pasta (os links "yem...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(yem[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I)) - {"yemenchamp.html"})
    nomes += [n for n in EXTRA if n not in nomes]
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
