"""Baixa as páginas da RSSSF da liga do Kuwait para data/coleta/kuw-1/rsssf/: a lista de campeões (kuwchamp.html) e as
páginas das temporadas que ela liga (pasta tablesk/ da RSSSF; 1961/62 a 1978/79 em duas páginas por década,
kuw60s.html e kuw70s.html). A temporada de cada página sai do título dela (índice
rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/kuw-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "kuw-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesk/"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "kuwchamp.html", PASTA / "kuwchamp.html")
    # só as páginas da pasta tablesk/ com o nome "kuw..." (as de outras pastas, como a da Copa do Golfo, ficam de fora)
    # (os anos 60 e 70 ficam numa página por década, com a âncora do ano: "kuw60s.html#62")
    nomes = sorted(set(re.findall(r'href="(kuw[^"/#]*\.html)(?:#[^"]*)?"', lista.decode("latin-1"), flags=re.I))
                   - {"kuwchamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
