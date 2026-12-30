"""Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira
um clube, com os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py, que já cobre o Ultimate NZ Soccer de 1965
em diante; o nome que nenhuma regra resolve vira um clube automático, limpo).

Decisões:
- times reserva: o clube que joga a 1ª divisão (nzl-1) na mesma temporada de inverno tem nas ligas regionais o time B,
  um clube à parte ("Dunedin City B", "Christchurch United B", "Wellington United B", "Miramar Rangers B"...): o Ultimate
  NZ Soccer escreve só o nome do clube; a RSSSF escreve o "B" ou "2nds" (conferido em todos os casos, nz80 a nz92, e de
  novo em 1993, 2000-2003 e 2023-2025). Vale nos anos em que a liga nacional e as regionais eram jogadas no mesmo
  inverno: 1970-1995, 1999-2003 e 2021-2026 (TOPO). Em 1996-1998 e 2004-2020 a liga nacional era de verão e os clubes
  dela jogavam as regionais com o time principal (a RSSSF de 1996-1998 dá os nomes sem "B"). Em 2021 (sem a nzl-1) e
  2026 (ainda não coletada na nzl-1) os clubes de cima saem das páginas do Ultimate NZ Soccer da Northern, da Central e
  da Southern League; a Southern League de 2021 não conta, porque os clubes dela jogaram antes, com o time principal, a
  Mainland e a Football South Premier League, que eram a fase de classificação para ela. O último da liga nacional que
  joga o playoff de acesso (1971, 1973-1975, 2002) é o time principal;
- a RSSSF escreve "X B", "X 2nds", "X C" (o 3º time: "Wellington Phoenix C", "Nelson Suburbs C"): o mesmo sufixo sobre o
  nome do clube;
- "Courier Rangers" (Northern League, 1970-1981) é o clube de Auckland (Otahuhu; "Courier Rangers [aka Otahuhu
  Courier]" na RSSSF de 1979), não o Christchurch Rangers, que jogava a Southern League nos mesmos anos;
- "Wellington D.U." da RSSSF = Wellington United (o Wellington Diamond United, como na nzl-1);
- o "Mt Albert-Ponsonby" do playoff de 1970 na RSSSF é o Mount Albert, campeão da Northern League de 1970 (a fusão com o
  Ponsonby é da NSL de 1971); de 1973 em diante o Mt Albert-Ponsonby é o clube da fusão;
- erros de digitação: "Manukau CIty" = Manukau City; "Gtants Braes" (tabela da Football South de 2006) = Grants Braes;
- abreviações e nomes curtos da RSSSF e do Ultimate NZ Soccer de 1993 em diante (FIXOS): "Glenfield Rov" = Glenfield
  Rovers; "Havelock North" = Havelock North Wanderers; "Universities" (Canterbury, RSSSF de 2023) = University of
  Canterbury, que sobe para a Southern League em 2024; "Univ.-Mt. Wellington" (2003-2005) = Mount Wellington, como na
  nzl-1 e na nzl-copa ("Uni - Mt Wellington"); "Southland Spirit" (2001-2011) = Southland United, que trocou de nome
  em 2001 e voltou a ele depois (RSSSF de 2000: "Renamed Southland Spirit before the start of the 2001 season");
- "FC Nelson" (Nelson Premiership, RSSSF de 2023-2025) é um clube à parte, não o Nelson Suburbs: a mesma tabela tem os
  dois ("FC Nelson", "FC Nelson B", "Nelson Suburbs B", "Nelson Suburbs C"), como na nzl-copa (corrigida em 23/12/2026);
  pela D-165 (23/12/2026) ele continua o Nelson United (fusão de 2011), com o nome da nzl-1; o New Plymouth Old Boys é o
  New Plymouth Rangers (D-160); Naenae Old Boys = Naenae, Gisborne City Marist = Gisborne City, Rangers AFC Blenheim =
  Blenheim Rangers, os nomes da nzl-copa (NZL2-009); "Papanui Working Mens Club" (1979) = Papanui Redwood e "Parklands"
  (1996) = Parklands United, pelas páginas de clube do Ultimate NZ Soccer (DBSouthern/id70: "FORMED 1974 as Papanui
  Suburbs Working Men's Club..."; id71: "FORMED 1967 as North Beach United. Changed name to North Beach Parklands in 1984.
  Changed name to Parklands United in 1996"), com o nome de hoje, como na nzl-copa (D-03; 30/12/2026);
- "Manawatu" da Central Federation League de 2004 = Manawatu AFC (o clube da liga nacional de 2000-2003, "Manawatu
  AFC (n)" na RSSSF), não a franquia YoungHeart Manawatu (liga de franquias de 2004/05);
- "Tauranga City United" (2000-2017) = Tauranga City, pela regra da nzl-1 (corrigido em 23/12/2026: antes 2000 ficava à
  parte); Woolston Working Mens Club / WMC = Woolston; Christchurch City de 2000-2001 = o da nzl-1 (no 2º nível, o B);
  Queenstown = Queenstown Rovers; Red Sox de 1998-2004 = Red Sox Riverside (as regras da nzl-1 e da nzl-copa);
- o 3º time do Wellington Phoenix (Capital Premier League, 2023-2024; o 2º, "Wellington Phoenix Reserves", joga a
  Central League na nzl-1) é "Wellington Phoenix C", como na RSSSF.

Uso: clube(nome, ano, fonte) -> nome de exibição; fonte "unzs" (ligas regionais), "rsssf" (playoff nacional e tabelas
da RSSSF) ou "honra" (quadro de honra, só para conferir: não entra em nomes_fonte).
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
ANOS = range(1970, 2027)
# anos em que a liga nacional e as ligas regionais eram do mesmo inverno (o time do clube de cima nelas é o B)
ANOS_B_NZL1 = [*range(1970, 1996), *range(1999, 2004), *range(2022, 2026)]
# 2021 e 2026: os clubes de cima saem das páginas do Ultimate NZ Soccer (arquivo, bloco)
TOPO_UNZS = {2021: [("Northern_2021", "Premier"), ("Central_2021", 0)],
             2026: [("Northern_2026", "Premier"), ("Central_2026", "Premier"), ("Southern_2026", 0)]}

_esp = importlib.util.spec_from_file_location("clubes_copa", AQUI.parent / "nzl-copa" / "clubes_copa.py")
cc = importlib.util.module_from_spec(_esp)
_esp.loader.exec_module(cc)
chave = cc.chave
sys.path.insert(0, str(AQUI))
import unzs  # noqa: E402

EXTRA_CLUBES = {"Courier Rangers": ("Auckland", "Auckland")}   # cidade e região dos clubes que a nzl-copa não tem
ERROS = {"manukau city": "Manukau City", "gtants braes": "Grants Braes",
         # o nome da nzl-copa para o mesmo clube (revisão de 23/12, NZL2-009)
         "naenae old boys": "Naenae", "gisborne city marist": "Gisborne City"}
FIXOS = {"glenfield rov": "Glenfield Rovers", "havelock north": "Havelock North Wanderers",
         "universities": "University of Canterbury", "univ mt wellington": "Mount Wellington",
         "southland spirit": "Southland United", "fc nelson": "Nelson United", "fc nelson karenni": "FC Nelson Karenni",
         "rangers afc blenheim": "Blenheim Rangers",
         # os 2 "prováveis" do NZL2-009, provados pelas páginas de clube do Ultimate NZ Soccer (DBSouthern/id70 e id71;
         # 30/12/2026): o nome de hoje, como na nzl-copa (D-03)
         "papanui working mens club": "Papanui Redwood", "parklands": "Parklands United"}   # D-165: o FC Nelson continua o Nelson United; NZL2-009
FIXOS_ANO = {("manawatu", 2004): "Manawatu AFC"}   # o clube da liga nacional de 2000-2003, não a franquia de 2004/05
EXTRA_CLUBES.update({"FC Nelson Karenni": ("Nelson", "Nelson"), "Blenheim Rangers": ("Blenheim", "Marlborough"), "Tahuna": ("Nelson", "Nelson"),
                     "Richmond": ("Richmond", "Nelson"), "Golden Bay": ("Takaka", "Nelson")})
NOMES: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))   # clube -> {fonte:nome: [anos]}
RESERVAS: dict[tuple[int, str], str] = {}   # (ano, clube B) -> nome da fonte


def _base(nome: str, ano: int) -> str:
    n = re.sub(r"CIty", "City", nome).strip()
    k = chave(n)
    if k in ERROS:
        return cc.clube(ERROS[k], ano, auto=True)
    if k in FIXOS and ano >= 1993:
        return FIXOS[k]
    if (k, ano) in FIXOS_ANO:
        return FIXOS_ANO[(k, ano)]
    if k == "courier rangers":
        return "Courier Rangers"
    return cc.clube(n, ano, auto=True)


def _bloco(arq: str, sel) -> list[str]:
    bs = [b for b in unzs.blocos_arq(arq) if b.linhas_matriz or b.tabela]
    b = bs[sel] if isinstance(sel, int) else next(b for b in bs if b.nome == sel)
    return [r["nome"] for r in b.tabela] or b.times


def _topo() -> dict[int, set[str]]:
    """Clubes da 1ª divisão por ano (o time deles nas ligas regionais é o reserva)."""
    out: dict[int, set[str]] = defaultdict(set)
    with open(RAIZ / "data" / "coleta" / "nzl-1" / "pacote" / "partidas.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["temporada"].isdigit() and int(r["temporada"]) in ANOS_B_NZL1:
                out[int(r["temporada"])].update((r["mandante"], r["visitante"]))
    for a in (1978, 1979):   # a nzl-1 chamava o Courier Rangers (Auckland) de "Christchurch Rangers" (já corrigido lá)
        if "Christchurch Rangers" in out[a]:
            out[a] = (out[a] - {"Christchurch Rangers"}) | {"Courier Rangers"}
    for a, fontes in TOPO_UNZS.items():
        for arq, sel in fontes:
            out[a].update(_base(n, a) for n in _bloco(arq, sel))
    return out


NSL = _topo()


def clube(nome: str, ano: int, fonte: str = "unzs") -> str:
    n = re.sub(r"CIty", "City", nome).strip()
    k = chave(n)
    suf = ""
    if fonte == "rsssf":
        n = re.sub(r"\s*\([^)]*\)\s*$", "", n)   # "CAVERSHAM (Dunedin)"
        if (m := re.fullmatch(r"(.+?)\s+(B|C|2nds|2NDS|\(2nds\))", n)):
            n, suf = m[1], " C" if m[2] == "C" else " B"
        k = chave(n)
    if fonte == "rsssf" and k in ("wellington d u", "wellington du"):
        ex = "Wellington United"
    elif fonte == "rsssf" and ano == 1970 and k == "mt albert ponsonby":
        ex = "Mount Albert"
    else:
        ex = _base(n, ano)
    if suf:
        ex += suf
        RESERVAS[(ano, ex)] = nome
    elif fonte in ("unzs", "honra") and ex in NSL[ano]:
        ex = "Wellington Phoenix C" if ex == "Wellington Phoenix Reserves" else ex + " B"
        RESERVAS[(ano, ex)] = nome
    if fonte != "honra":
        NOMES[ex][f"{fonte}:{nome}"].append(ano)
    return ex


def cidade_regiao(c: str) -> tuple[str, str]:
    base = "Wellington Phoenix Reserves" if c == "Wellington Phoenix C" else re.sub(r" [BC]$", "", c)
    return cc.CLUBES.get(base) or cc._nzl.CLUBES.get(base) or EXTRA_CLUBES.get(base) or ("", "")
