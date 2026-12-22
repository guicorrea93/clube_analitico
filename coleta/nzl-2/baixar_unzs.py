"""Baixa as páginas das ligas regionais (o 2º nível) do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy
Ruane) para data/coleta/nzl-2/unzs/:
- <Região>_index.htm e a página da liga (Northern/id25.htm, Central/id15.htm, Southern/id69.htm): o índice, com o link
  da página de cada ano (os nomes dos arquivos não seguem um padrão);
- o quadro de honra de cada liga e os playoffs de acesso (Northern/id65.htm);
- uma página por ano e região (<Região>_<ano>.htm), pelos links do índice, entre ANO_INI e ANO_FIM.
Não baixa de novo o que já tem.

Uso: python coleta/nzl-2/baixar_unzs.py [ano_ini ano_fim]   (padrão: 1970 1992)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "nzl-2" / "unzs"
BASE = "https://www.ultimatenzsoccer.com/"
LIGA = {"Northern": "id25.htm", "Central": "id15.htm", "Southern": "id69.htm"}


def links(pagina: bytes) -> dict[str, str]:
    """Título do link -> arquivo ("<A HREF="id58.htm" TARGET="_top" TITLE="1970">")."""
    t = pagina.decode("latin-1")
    return {tit.strip(): href for href, tit in re.findall(r'HREF="([^"]+)"[^>]*TITLE="([^"]*)"', t, re.I)
            if not href.startswith(("http", "#", "mailto"))}


def main() -> None:
    ini, fim = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1970, 1992)
    DEST.mkdir(parents=True, exist_ok=True)
    for reg, liga in LIGA.items():
        pegar(BASE + f"{reg}/index.htm", DEST / f"{reg}_index.htm", espera=2.0)
        lk = links(pegar(BASE + f"{reg}/{liga}", DEST / f"{reg}_{liga}", espera=2.0))
        extras = {"Honours Board": "honra"} | ({"Premier League Playoffs": "playoffs"} if reg == "Northern" else {})
        for tit, nome in extras.items():
            b = pegar(BASE + f"{reg}/{lk[tit]}", DEST / f"{reg}_{nome}.htm", espera=2.0)
            print(reg, nome, "-" if b is None else len(b), flush=True)
        for tit, href in sorted(lk.items()):
            if re.fullmatch(r"\d{4}", tit) and ini <= int(tit) <= fim:
                b = pegar(BASE + f"{reg}/{href}", DEST / f"{reg}_{tit}.htm", espera=2.0)
                print(reg, tit, href, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
