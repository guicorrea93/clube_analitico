"""Campeão e vice de cada temporada da liga de Hong Kong pela lista da RSSSF (data/coleta/hkg-1/rsssf/hkchamp.html, de
18/05/2026: "1908/09 The Buffs (East Kent Regiment)     Royal Garrison Artillery"), de 1908/09 a 2025/26 (escopo de
23/12/2026, opção A: as 115 edições da First Division de 1908/09 a 2013/14 e da Premier League de 2014/15 em diante,
as mesmas da lista de campeões da Wikipédia). A lista tem duas partes, "Data prior to World War II" e "Data since World
War II"; de 1942 a 1945 não houve campeonato ("1942-45 no competition", sem edição).

Sem campeão: 1941/42 ("unfinished", a guerra) e 2021/22 ("abandoned", a covid-19). Vice: o da lista (1915/16 "[*]": o
vice não é conhecido; em 1910/11, 1911/12, 1916/17 a 1919/20, 1927/28, 1931/32 e 1938/39 a lista não dá o vice). Em
1921/22 o vice é o Hong Kong FC, que perdeu o desempate ("HMS 'Curlew'  1-0 Hong Kong FC").

Antes da guerra (1908/09 a 1941/42) a RSSSF avisa: "the Hongkong FA only recognises trophy winners since its own
reconstruction in 1945". A Wikipédia e o South China contam esses anos (decisão do Guilherme de 23/12/2026: entram com
oficial = "sim", com a nota na observação; NOTA_ANTES_DA_GUERRA).

Uso como biblioteca: lista() -> [{"temporada": "1908/09", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": ""}]; para conferir: python coleta/hkg-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_hkg import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "hkg-1"
NOTA_ANTES_DA_GUERRA = ("antes da guerra: a RSSSF avisa que \"the Hongkong FA only recognises trophy winners since its own "
                        "reconstruction in 1945\"; a Wikipédia e o South China contam o título (decisão do Guilherme de "
                        "23/12/2026: edição oficial)")
SEM_CAMPEAO = {"1941/42": "a temporada não terminou (a ocupação japonesa, em dezembro de 1941; RSSSF: \"unfinished\")",
               "2021/22": "abandonada em 25/02/2022 pela covid-19 depois de 4 rodadas (RSSSF: \"abandoned\")"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_hkg.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "hkchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    saida = []
    for parte in re.split(r"Data since World War II", t):
        parte = parte[:parte.find("Number of Titles")]
        for linha in parte.split("\n"):
            m = re.match(r"^(\d{4})/(\d{2})\s+(.+?)\s*$", linha)
            if not m:
                continue
            tp = f"{m.group(1)}/{m.group(2)}"
            resto = m.group(3)
            if tp in SEM_CAMPEAO:
                saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                              "sem_campeao": SEM_CAMPEAO[tp]})
                continue
            # campeão e vice em colunas (o vice começa na coluna 43 da linha: dois espaços ou mais antes dele)
            resto = re.sub(r"\s+\d+-\d+\s+", "   ", resto)   # "HMS 'Curlew'   1-0 Hong Kong FC" (1921/22)
            partes = re.split(r"\s{2,}", resto.strip())
            camp = partes[0]
            vice = partes[1] if len(partes) > 1 and partes[1] != "[*]" else None
            saida.append({"temporada": tp, "campeao": _c(camp, tp), "co_campeao": None,
                          "vice": _c(vice, tp) if vice else None, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["sem_campeao"][:30])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
