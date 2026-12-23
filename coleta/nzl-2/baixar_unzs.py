"""Baixa as páginas das ligas regionais (o 2º nível) do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy
Ruane) para data/coleta/nzl-2/unzs/:
- <Região>_index.htm e a página da liga (Northern/id25.htm, Central/id15.htm, Southern/id69.htm): o índice, com o link
  da página de cada ano (os nomes dos arquivos não seguem um padrão);
- o quadro de honra de cada liga e os playoffs de acesso (Northern/id65.htm);
- uma página por ano e região (<Região>_<ano>.htm), pelos links do índice, entre ANO_INI e ANO_FIM.
Não baixa de novo o que já tem.

Uso: python coleta/nzl-2/baixar_unzs.py [ano_ini ano_fim]   (padrão: 1970 1992); subsites (Capital, Central Football, Mainland,
Football South) de 1998/2000 em diante, como <Sub>_<ano>.htm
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
# subsites das federações (2000 em diante): nome do arquivo local -> (pasta do site, índice)
SUB = {"Capital": ("Central", "id72.htm"), "CentralFootball": ("Central", "id98.htm"),
       "Mainland": ("Southern", "id46.htm"), "FootballSouth": ("Southern", "id18.htm")}
FORA_DO_INDICE = {"Central_2026": "Central/2026.htm"}   # o índice da Central League (id15) vai até 2025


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
            m = re.fullmatch(r"(\d{4})( [GP])?", tit)   # "2010 G" e "2010 P" (Northern 2010: duas páginas)
            if m and ini <= int(m[1]) <= fim:
                nome = tit.replace(" ", "_")
                b = pegar(BASE + f"{reg}/{href}", DEST / f"{reg}_{nome}.htm", espera=2.0)
                print(reg, tit, href, "-" if b is None else len(b), flush=True)
    for sub, (pasta, idx) in SUB.items():
        lk = links(pegar(BASE + f"{pasta}/{idx}", DEST / f"{sub}_index.htm", espera=2.0))
        for tit, href in sorted(lk.items()):
            if re.fullmatch(r"\d{4}", tit) and ini <= int(tit) <= fim:
                b = pegar(BASE + f"{pasta}/{href}", DEST / f"{sub}_{tit}.htm", espera=2.0)
                print(sub, tit, href, "-" if b is None else len(b), flush=True)
            elif "Honours" in tit:
                pegar(BASE + f"{pasta}/{href}", DEST / f"{sub}_honra.htm", espera=2.0)
    # páginas que o índice da liga ainda não lista (só o link da página do ano anterior)
    for nome, url in FORA_DO_INDICE.items():
        if ini <= int(nome[-4:]) <= fim:
            b = pegar(BASE + url, DEST / f"{nome}.htm", espera=2.0)
            print(nome, url, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
