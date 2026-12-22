"""Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira
um clube, com os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py, que já cobre o Ultimate NZ Soccer de 1965
em diante; o nome que nenhuma regra resolve vira um clube automático, limpo).

Decisões:
- times reserva: o clube que joga a National Soccer League (nzl-1) no mesmo ano tem nas ligas regionais o time B, um
  clube à parte ("Dunedin City B", "Christchurch United B", "Wellington United B", "Miramar Rangers B"...): o Ultimate NZ
  Soccer escreve só o nome do clube; a RSSSF escreve o "B" (conferido em todos os casos, nz80 a nz92). O último da NSL
  que joga o playoff de acesso (1971, 1973-1975) é o time principal;
- "Courier Rangers" (Northern League, 1970-1981) é o clube de Auckland (Otahuhu; "Courier Rangers [aka Otahuhu
  Courier]" na RSSSF de 1979), não o Christchurch Rangers, que jogava a Southern League nos mesmos anos. A nzl-1 (NSL de
  1978-1979) e a nzl-copa juntam os dois: a corrigir lá quando o Guilherme mandar; aqui, o time da NSL de 1978-1979 conta
  como o Courier Rangers para a regra do time B;
- "Wellington D.U." da RSSSF = Wellington United (o Wellington Diamond United, como na nzl-1);
- o "Mt Albert-Ponsonby" do playoff de 1970 na RSSSF é o Mount Albert, campeão da Northern League de 1970 (a fusão com o
  Ponsonby é da NSL de 1971); de 1973 em diante o Mt Albert-Ponsonby é o clube da fusão;
- "Manukau CIty" (erro de digitação) = Manukau City.

Uso: clube(nome, ano, fonte) -> nome de exibição; fonte "unzs" (ligas regionais), "rsssf" (playoff nacional) ou "honra"
(quadro de honra, só para conferir: não entra em nomes_fonte).
"""
from __future__ import annotations

import csv
import importlib.util
import re
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
ANOS = range(1970, 1993)

_esp = importlib.util.spec_from_file_location("clubes_copa", AQUI.parent / "nzl-copa" / "clubes_copa.py")
cc = importlib.util.module_from_spec(_esp)
_esp.loader.exec_module(cc)
chave = cc.chave

EXTRA_CLUBES = {"Courier Rangers": ("Auckland", "Auckland")}   # cidade e região dos clubes que a nzl-copa não tem
NOMES: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))   # clube -> {fonte:nome: [anos]}
RESERVAS: dict[tuple[int, str], str] = {}   # (ano, clube B) -> nome da fonte


def _nsl() -> dict[int, set[str]]:
    """Clubes da National Soccer League (nzl-1) por ano: o time deles nas ligas regionais é o reserva."""
    out: dict[int, set[str]] = defaultdict(set)
    with open(RAIZ / "data" / "coleta" / "nzl-1" / "pacote" / "partidas.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["temporada"].isdigit() and int(r["temporada"]) in ANOS:
                out[int(r["temporada"])].update((r["mandante"], r["visitante"]))
    for a in (1978, 1979):   # a nzl-1 chama o Courier Rangers (Auckland) de "Christchurch Rangers"
        if "Christchurch Rangers" in out[a]:
            out[a] = (out[a] - {"Christchurch Rangers"}) | {"Courier Rangers"}
    return out


NSL = _nsl()


def clube(nome: str, ano: int, fonte: str = "unzs") -> str:
    n = re.sub(r"CIty", "City", nome).strip()
    k = chave(n)
    if k == "courier rangers":
        ex = "Courier Rangers"
    elif fonte == "rsssf" and k in ("wellington d u", "wellington du"):
        ex = "Wellington United"
    elif fonte == "rsssf" and ano == 1970 and k == "mt albert ponsonby":
        ex = "Mount Albert"
    else:
        ex = cc.clube(n, ano, auto=True)
    if fonte in ("unzs", "honra") and ex in NSL[ano]:
        ex += " B"
        RESERVAS[(ano, ex)] = nome
    if fonte != "honra":
        NOMES[ex][f"{fonte}:{nome}"].append(ano)
    return ex


def cidade_regiao(c: str) -> tuple[str, str]:
    base = c[:-2] if c.endswith(" B") else c
    return cc.CLUBES.get(base) or cc._nzl.CLUBES.get(base) or EXTRA_CLUBES.get(base) or ("", "")
