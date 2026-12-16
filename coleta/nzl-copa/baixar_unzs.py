"""Baixa as páginas da Chatham Cup do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy Ruane) para
data/coleta/nzl-copa/unzs/:
- NZClubSoccer/id19.htm: o índice, com o link da página de cada ano (os nomes dos arquivos não seguem um padrão);
- NZRepSoccer/id152.htm: todas as finais (1923 em diante), com a cidade, os autores e os jogos repetidos;
- NZClubSoccer/semi_finals.htm: as finais das ilhas Norte e Sul (as semifinais, 1923-1969);
- uma página por ano de 1965 em diante (todas as fases, só os times e o placar), pelos links do índice.
Não baixa de novo o que já tem.

Uso: python coleta/nzl-copa/baixar_unzs.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "nzl-copa" / "unzs"
BASE = "https://www.ultimatenzsoccer.com/"
FIXAS = {"indice.htm": "NZClubSoccer/id19.htm", "finais.htm": "NZRepSoccer/id152.htm",
         "finais_ilhas.htm": "NZClubSoccer/semi_finals.htm"}


def anos(indice: bytes) -> dict[int, str]:
    """Ano -> caminho da página do ano, pelos links do índice ("<a href="id50.htm">1965</a>")."""
    t = indice.decode("latin-1")
    out = {}
    for href, texto in re.findall(r"<a[^>]+href=\"([^\"]+)\"[^>]*>(.*?)</a>", t, re.I | re.S):
        m = re.search(r"\b(19[6-9]\d|20[0-2]\d)\b", re.sub(r"<[^>]+>", "", texto))
        if m and not href.startswith(("http", "#", "mailto")):
            out.setdefault(int(m.group(1)), "NZClubSoccer/" + href.split("/")[-1])
    return out


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for arq, caminho in FIXAS.items():
        b = pegar(BASE + caminho, DEST / arq, espera=2.0)
        print(arq, "-" if b is None else len(b), flush=True)
    for a, caminho in sorted(anos((DEST / "indice.htm").read_bytes()).items()):
        b = pegar(BASE + caminho, DEST / f"{a}.htm", espera=2.0)
        print(a, caminho, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
