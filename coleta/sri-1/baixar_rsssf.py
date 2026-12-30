"""Baixa as páginas da RSSSF da liga do Sri Lanka para data/coleta/sri-1/rsssf/: a lista de campeões
(srilankachamp.html) e as páginas das temporadas que ela liga (pasta tabless/ da RSSSF). A temporada de cada página
sai do título dela (índice rsssf/paginas.json: {arquivo: título}). Baixa também a lista de datas de fundação dos clubes
(srilankafound.html, EXTRA), para a identidade (clubes_sri.py), e a página de 1997 (srilanka97.html, EXTRA), que a
lista não liga.

Uso: python coleta/sri-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "sri-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
# srilanka97.html: a página de 1997, que a lista de campeões não liga (achada em 30/12/2026)
EXTRA = ["srilankafound.html", "srilanka97.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "srilankachamp.html", PASTA / "srilankachamp.html")
    # só as páginas do Sri Lanka na mesma pasta (os links "srilanka...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(srilanka[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
                   - {"srilankachamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    for nome in EXTRA:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        print(nome, "404" if not b else f"{len(b)} bytes", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
