"""Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam
em paralelo as ligas das três regiões (Northern, Central e Southern League). Grava o pacote em data/coleta/nzl-2/pacote/
e o relatório em docs/coleta/nzl-2.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por temporada, com as ligas
regionais como grupos da 1ª fase; campeão só onde houve decisão nacional (o playoff de acesso de 1970 a 1975), e nos
outros anos a edição fica sem campeão (D-31), com o campeão de cada liga no 1º lugar do grupo e na observação. Em
partes, um commit cada: parte 1 = 1970-1992 (as 3 ligas, enquanto houve a National Soccer League); parte 2 = 1993-2003;
parte 3 = 2004-2020; parte 4 = 2021-2026 (escopo das partes 2 a 4 aprovado em 22/12/2026: a recomendação mandada ao
Guilherme). Uma edição por ano civil em todas; os times B dos clubes da 1ª divisão do mesmo inverno à parte
(clubes_nzl2.py).

Parte 1 (1970-1992):
- a divisão de cima de cada liga regional: Northern League (Premier League em 1970, Div One de 1971 a 1983 e Premier de
  1984 em diante), Central League (Div One até 1991, Premier em 1992) e Southern League (Div One; zonas Norte e Sul em
  1974 e de 1980 a 1986, com final de ida e volta ou playoff de 4 entre elas);
- Northern League 1983: classificatória de 14 em turno único, depois os 6 primeiros em turno e returno (grupo A, que dá
  o título) e os outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B): a matriz do B
  repete o jogo da classificatória, e é por ela que se sabe o mando desses jogos;
- o playoff de acesso à National Soccer League (1970-1975): os campeões regionais e, de 1971 em diante, o último da NSL,
  pela RSSSF (nz70 a nz75); o vencedor é o campeão da edição. De 1976 em diante os campeões subiam direto ou por playoff
  sem os jogos na fonte (1983-1985, 1991): a edição fica sem campeão, com o que se sabe na observação;
- fontes: Ultimate NZ Soccer (ultimatenzsoccer.com, de Jeremy Ruane: matriz de resultados e tabela de cada liga e ano,
  as notas de rodapé, as finais da Southern League e o quadro de honra de cada liga) e RSSSF (os playoffs nacionais);
- clubes: os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py); o "Courier Rangers" da Northern League é o
  clube de Auckland (Otahuhu), não o Christchurch Rangers (que jogava a Southern League no mesmo ano); quando a matriz e
  a tabela dão nomes diferentes ao mesmo time, vale o da tabela ("Whangarei" x "Whangarei City", 1972-1973).

Parte 2 (1993-2003):
- 1993-1995: a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo
  abaixo: Northern e Central League Premier e Southern League Div One (zonas Norte e Sul, com o playoff de acesso de ida
  e volta entre elas, que dá o campeão da Southern League);
- 1996-1998: a liga nacional era de verão (Summer Soccer League); as mesmas ligas de inverno, à parte (a Southern League
  com a Premier em 1997-1998, e a Mainland Premier League, do mesmo nível, em 1998); 1999: abaixo da North e da South
  Island Soccer League, as mesmas ligas (a Southern League só com as zonas) e a Mainland;
- 2000-2003: as cinco ligas das federações (Northern Premier, Capital Premier = Federação 5, Central Federation League =
  Federação 4, Mainland Premier = Federação 6, Football South Premier = Federação 7); as finais de zona (Central: 2000-2002;
  Sul: 2000) e a série de acesso à liga nacional pela RSSSF (nz00 a nz02, com data e estádio): o vencedor da série, que
  vem das ligas regionais, é o campeão da edição (2000 Caversham, que depois perdeu o jogo de acesso com o Metro, último
  da liga nacional; 2001 North Shore United; 2002 Caversham); 2003 sem acesso (a liga nacional acabou).
Parte 3 (2004-2020): a liga nacional era a de franquias, de verão, sem acesso: Northern League (Premier), Central League
  (de novo em 2005; em 2004 a Capital e a Central Federation League), Mainland e Football South Premier League, sem
  campeão; a Northern de 2009 com o título no playoff dos 4 primeiros (Northern_playoffs); a Northern de 2010 em duas
  fases (classificação de 18 e os 8 primeiros, com os jogos somados: a página da 2ª fase repete os da 1ª); 2018-2019 com
  a 2ª metade no Sul (Southern League com os primeiros da Mainland e da Football South, e as ligas dos outros); 2020
  encurtado pela COVID-19 (a Northern sem título). Fora: o quadrangular de 2004 por vagas na Central League de 2005 e a
  South Island Football Championship (2008-2017).
Parte 4 (2021-2026), pela regra da nzl-1 (as ligas regionais são a 1ª fase da National League): a Div One da Northern
  (NRFL Championship), a Capital e a Central Federation League (2021-2024; de 2025 em diante a Central League 2 no lugar
  delas), a Mainland Premier League (2021, com a 2ª fase dos que não foram para a Southern League), a Canterbury Premier
  League e a Nelson Premiership (2023-2025, só a tabela da RSSSF) e a Football South Premier League. Acesso às ligas
  regionais só na observação. Fora: Canterbury e Nelson de 2022 e 2026 (sem tabela na fonte).

Uso: python coleta/nzl-2/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import clubes_nzl2 as cn  # noqa: E402
import datas_rsssf  # noqa: E402
import rsssf_oce  # noqa: E402
import unzs  # noqa: E402

cc = cn   # chave()
clube, NOMES, RESERVAS = cn.clube, cn.NOMES, cn.RESERVAS

SLUG = "nzl-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF_NZL1 = RAIZ / "data" / "coleta" / "nzl-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
ANOS = range(1970, 1993)          # parte 1
ANOS_NOVOS = range(1993, 2027)    # partes 2 (1993-2003), 3 (2004-2020) e 4 (2021-2026)
REGIOES = ("Northern", "Central", "Southern")
F1, F_N83, F_SUL, F_NAC = "Ligas regionais", "Northern League: 2ª fase", "Southern League: decisão", "Playoff de acesso"
# playoff de acesso à NSL na RSSSF: ano -> (linha inicial, linha final) em rsssf_oce.texto(nzAA.html)
PLAYOFF = {1970: (34, 44), 1971: (43, 60), 1972: (47, 53), 1973: (44, 61), 1974: (44, 61), 1975: (44, 61)}
# tabelas com os nomes trocados: (ano, grupo) -> {nome na tabela: nome certo}
TROCA_TABELA = {(1989, "Central League"): {"Wellington Olympic": "Wellington United", "Wellington United": "Wellington Olympic"}}
# (a RSSSF, nz89: "7.Wellington United B 22 9 4 9 39-43 31", "8.Wellington Olympic 22 7 8 7 42-36 29", como na matriz)
OBS = {
    1970: "o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do "
          "campeão; a RSSSF chama o Mount Albert de \"Mt Albert-Ponsonby\" (a fusão com o Ponsonby, feita para a NSL de "
          "1971)",
    1971: "o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159); o "
          "New Brighton subiu",
    1972: "a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate "
          "em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele",
    1973: "o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159)",
    1974: "o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington "
          "Diamond United) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159)",
    1975: "o último da NSL (Wellington City) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159)",
    # acessos à NSL que faltavam (revisão de 23/12, NZL2-010): a linha "Promoted -" da RSSSF do ano seguinte
    1977: "subiram para a NSL de 1978: Courier Rangers, Waterside e Woolston WMC (RSSSF nz78)",
    1978: "subiram para a NSL de 1979: Manurewa, Manawatu United e Dunedin City (RSSSF nz79)",
    1979: "subiram para a NSL de 1980: Hamilton, Gisborne City e Christchurch Rangers (RSSSF nz80)",
    1980: "subiram para a NSL de 1981: Takapuna City, Miramar Rangers e Woolston WMC (RSSSF nz81)",
    1981: "subiram para a NSL de 1982: East Coast Bays, Napier City Rovers e Invercargill Thistle (os novos da NSL de 1982)",
    1982: "subiram para a NSL de 1983: Papatoetoe, Nelson United e Dunedin Technical (os novos da NSL de 1983)",
    1987: "o Waikato United subiu para a NSL de 1988, no lugar do Dunedin City (RSSSF nz87 e nz88)",
    1988: "subiram para a NSL de 1989: Waitakere City e Waterside Karori (RSSSF nz88)",
    1989: "o New Plymouth Rangers (então New Plymouth Old Boys; o nome de hoje desde 1993, D-160), campeão da Central "
          "League, subiu para a NSL de 1990 (RSSSF nz89: \"Promoted - New Plymouth Old Boys\")",
    1990: "o Nelson United subiu para a NSL de 1991 (RSSSF nz90)",
    1976: "sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de "
          "1977, que passou a 12 clubes (RSSSF)",
    1983: "houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não "
          "(RSSSF)",
    1984: "houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF)",
    1985: "houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna "
          "e Christchurch Rangers não subiram (RSSSF)",
    1986: "o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, "
          "com o Hutt Valley United, time de vários clubes (RSSSF)",
    1991: "o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic "
          "(Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF)",
    1992: "a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1)",
}


def nome_regiao(r: str) -> str:
    return f"{r} League"


# ---------------------------------------------------------------- blocos do 2º nível
def grupos_do_ano(reg: str, ano: int) -> list[tuple[str, str, unzs.Bloco]]:
    """[(fase, grupo, bloco)] do 2º nível, juntando a matriz e a tabela que a página separa (Southern 1985)."""
    bs = unzs.blocos(reg, ano)
    junt: list[unzs.Bloco] = []
    for b in bs:
        if junt and b.nome == junt[-1].nome and not b.linhas_matriz and not junt[-1].tabela:
            junt[-1].tabela = b.tabela
        else:
            junt.append(b)
    out = []
    for b in junt:
        n = b.nome
        if reg == "Northern":
            ok = {1970: ("Premier League",), 1983: ("Div One Grading", "Div One A", "Div One B")}.get(
                ano, ("Div One",) if ano <= 1982 else ("Premier",))
            if n not in ok:
                continue
            if n in ("Div One A", "Div One B"):
                out.append((F_N83, f"Northern League {n[-1]}", b))
            else:
                out.append((F1, "Northern League", b))
        elif reg == "Central":
            if n == ("Div One" if ano <= 1991 else "Premier"):
                out.append((F1, "Central League", b))
        else:
            if n == "Div One":
                out.append((F1, "Southern League", b))
            elif n in ("Div One North", "Div One South"):
                out.append((F1, "Southern League " + ("Norte" if n.endswith("North") else "Sul"), b))
            elif n.lower() == "promotion play-offs" and ano in (1974, 1984):
                out.append((F_SUL, "Southern League (playoff)", b))
    return out


def honra() -> dict[tuple[str, int], str]:
    """Campeão da divisão de cima de cada liga pelo quadro de honra ("Woolston WMC (N) Caversham (S)")."""
    out = {}
    for reg in REGIOES:
        ls = unzs.linhas(f"{reg}_honra.htm")
        for c in ls:
            if not c or not re.fullmatch(r"\d{4}", c[0]) or int(c[0]) not in ANOS:
                continue
            a = int(c[0])
            if reg == "Northern":
                v = c[1] if a == 1970 or a >= 1984 else c[2]
            elif reg == "Central":
                v = c[2] if a <= 1991 else c[1]
            else:
                v = c[3]
            if v and (reg, a) not in out:   # a 1ª tabela da página (as de baixo são outras listas)
                out[(reg, a)] = v
    return out


# ---------------------------------------------------------------- notas
def nota_pt(letra: str, texto: str) -> str:
    return f"nota do Ultimate NZ Soccer ({letra}): \"{texto}\""


def vencedor_wo(texto: str, m: str, v: str) -> str | None:
    """Quem venceu sem placar: "X won by default (over Y)", "X defaulted ... who were awarded the points"."""
    t = cc.chave(texto)
    for lado, outro in ((m, v), (v, m)):
        if t.startswith(cc.chave(lado)) and "won by default" in t:
            return lado
        if t.startswith(cc.chave(lado)) and "defaulted" in t:
            return outro
    return None


# ---------------------------------------------------------------- RSSSF: playoff nacional
def playoff_nacional(ano: int) -> tuple[list[dict], list[dict]]:
    ls = rsssf_oce.texto(RSSSF_NZL1 / f"nz{ano % 100}.html")
    ini, fim = PLAYOFF[ano]
    jogos, tab = [], []
    neutro = ""
    for k in range(ini, fim + 1):
        l = ls[k - 1]
        if (m := re.match(r"^\[at (.+)\]\s*$", l.strip())):
            neutro = m[1]
            continue
        if (m := re.match(r"^(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*$", l)) and not re.search(r"\d\s+\d", m[1]):
            jogos.append({"m": m[1], "v": m[4], "gm": int(m[2]), "gv": int(m[3]), "esp": "", "linha": k, "neutro": neutro})
            continue
        if (m := re.match(r"^(\S.*?)\s+n/p\s+(\S.*?)\s*$", l)):
            jogos.append({"m": m[1], "v": m[2], "gm": None, "gv": None, "esp": "n/p", "linha": k, "neutro": ""})
            continue
        if (m := re.match(r"^(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)p?\s*$", l)):
            tab.append({"nome": m[1], "j": int(m[2]), "v": int(m[3]), "e": int(m[4]), "d": int(m[5]), "gp": int(m[6]),
                        "gc": int(m[7]), "pts": int(m[8]), "linha": k})
    return jogos, tab


# ---------------------------------------------------------------- conferência
def tabela_dos_jogos(jogos: list[dict], pv: int) -> dict[str, list[int]]:
    t: dict[str, list[int]] = defaultdict(lambda: [0] * 7)   # j v e d gp gc pts
    for j in jogos:
        if j["esp"] == "n/p":
            continue
        for c, gp, gc, venc in ((j["m"], j["gm"], j["gv"], j.get("venc")), (j["v"], j["gv"], j["gm"], j.get("venc"))):
            r = t[c]
            r[0] += 1
            if gp is None:   # W.O. sem placar
                if venc == c:
                    r[1] += 1
                    r[6] += pv
                else:
                    r[3] += 1
                continue
            r[4] += gp
            r[5] += gc
            if gp > gc:
                r[1] += 1
                r[6] += pv
            elif gp == gc:
                r[2] += 1
                r[6] += 1
            else:
                r[3] += 1
    return t


def pontos_por_vitoria(tab: list[dict]) -> int | None:
    c = Counter()
    for r in tab:
        if r["pts"] == 2 * r["v"] + r["e"]:
            c[2] += 1
        if r["pts"] == 3 * r["v"] + r["e"]:
            c[3] += 1
    return c.most_common(1)[0][0] if c else None


# observação por jogo (revisão de 23/12/2026): fonte_id -> texto
OBS_JOGO = {
    "rsssf:nz71:45": "a tabela da RSSSF conta este jogo como vitória do Western Suburbs por 3 gols de diferença (provável "
                     "placar dado); com o 0-0, o Takapuna seria o 1º no saldo (NZL2-001)",
    "rsssf:nz74:44": "a tabela da RSSSF conta este jogo como 1-0 para o Caversham (NZL2-002)",
    **{f"rsssf:nz01:{k}": "data do cabeçalho da RSSSF (\"[Aug 31]\"); a série foi de 31/08 ao início de setembro de 2001, no "
                          "Newtown Park (Wikipédia en, \"2002 New Zealand National Soccer League\") (NZL2-004)"
       for k in (349, 351, 353)},
}


def _autores_nzl1():
    """O leitor de autores da nzl-1 (as mesmas páginas da RSSSF)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("autores_nzl1", AQUI.parent / "nzl-1" / "autores.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


AUTORES = _autores_nzl1()
GOLS: list[list] = []   # linhas do gols.csv


def linha_partida(ano, n: int, d: dict) -> list:
    obs = d["obs"] + ([OBS_JOGO[d["fonte_id"]]] if d["fonte_id"] in OBS_JOGO else [])
    # os autores da RSSSF vão para o gols.csv quando a conta de cada lado fecha com o placar, como na nzl-1 (revisão de
    # 24/12/2026, NZL2-005); senão, ficam no gols_texto
    if d.get("gols_texto") and not d["esp"] and d["gm"] is not None and d["fonte_id"].startswith("rsssf:"):
        g = AUTORES.gols(d["gols_texto"], d["gm"], d["gv"], d["fonte_id"].split(":")[1])
        if g is not None and not any(x[0].strip().lower() in ("unknown", "?") for lado in g for x in lado):   # autor desconhecido: fica no texto
            for lado, c in zip(g, (d["m"], d["v"])):
                for jog, mi, ac, tipo in lado:
                    GOLS.append([f"{ano}-{n:04d}", c, jog, "" if mi is None else mi, "" if ac is None else ac, tipo, "RSSSF"])
            d = {**d, "gols_texto": ""}
    return [f"{ano}-{n:04d}", ano, d["fase"], d["grupo"], d.get("rodada") or "", d.get("data", ""), "", d["m"], d["v"],
            "" if d["gm"] is None else d["gm"], "" if d["gv"] is None else d["gv"], "", "", d["esp"],
            d.get("estadio", ""), d["cidade"], "", d["fonte"], d["fonte_id"], d.get("gols_texto", ""), "; ".join(obs)]


# D-159 (23/12/2026, pela recomendação): o último da 1ª divisão que joga o playoff de acesso fica fora da classificação
# da edição (os jogos contra ele continuam contando); ele vai na observação. Ano -> nome de exibição
ULTIMO_NSL = {1971: "Western Suburbs", 1973: "Caversham", 1974: "Wellington United", 1975: "Wellington City",
              2002: "Waitakere City"}


def sem_nsl(ano: int, cl: list[dict]) -> list[dict]:
    fora = ULTIMO_NSL.get(ano)
    if not fora:
        return cl
    assert any(r["clube"] == fora for r in cl), (ano, fora, [r["clube"] for r in cl])
    out = [dict(r) for r in cl if r["clube"] != fora]
    for k, r in enumerate(out, 1):
        r["pos"] = k
    return out


# NZL2-003: linhas da tabela publicada com erro de digitação no Ultimate NZ Soccer, onde a RSSSF e os jogos do pacote
# concordam (revisao/NZL2/tres_vias.txt): (ano, clube, campo, valor da fonte) -> valor certo
TABELA_FIX = {(1983, "Green Island", "gp", 40): 30, (1985, "East Coast Bays", "gc", 2): 26, (1991, "Western AFC", "gc", 27): 28,
              (1995, "Tararua United", "gp", 7): 73, (2003, "Mosgiel", "gc", 53): 54, (2001, "Roslyn-Wakari", "d", 11): 12,
              (2008, "Queenstown Rovers", "d", 6): 7, (2008, "Green Island", "d", 8): 9, (2017, "Dunedin Technical", "d", 5): 3,
              (2023, "Northern Rovers", "d", 13): 14, (2023, "Onehunga-Mangere United", "d", 13): 14, (2023, "Metro FC", "d", 15): 16}
SEM_TABELA_RSSSF = {2008, 2017}   # anos em que a RSSSF não tem a tabela: só os jogos conferem (revisão de 24/12/2026)
_COL_TP = {"j": 6, "v": 7, "e": 8, "d": 9, "gp": 10, "gc": 11, "pts": 12}


def corrige_tabela(tp_l: list[list]) -> None:
    usados = set()
    for r in tp_l:
        for (a, c, campo, errado), certo in TABELA_FIX.items():
            k = _COL_TP[campo]
            if r[0] == a and r[5] == c and r[k] == errado:
                r[k] = certo
                quem = "os jogos dão" if a in SEM_TABELA_RSSSF else "a RSSSF e os jogos dão"
                r[13] = f"{r[13]}; corrigido: {campo} {errado} -> {certo} (erro de digitação no Ultimate NZ Soccer; {quem} {certo})"
                usados.add((a, c, campo, errado))
    falta = set(TABELA_FIX) - usados
    assert not falta, falta


# ================================================================ partes 2 a 4 (1993-2026)
F2, F_N10, F_ZONA = "Ligas regionais: 2ª fase", "Northern League: 2ª fase", "Finais de zona"
F_NAC2 = "Playoff de acesso: jogo com o último da liga nacional"
F_N09 = "Northern League: playoff do título"
# Northern League 2009: o título no playoff dos 4 primeiros (Northern_playoffs.htm, colunas 6 a 8): linha -> rodada
PLAYOFF_N09 = {58: "semifinal maior (1º x 2º)", 57: "semifinal menor (3º x 4º)",
               60: "final preliminar (perdedor da maior x vencedor da menor)", 63: "final (Grand Final)"}


def grupos_spec(a: int) -> list[tuple]:
    """[(fase, grupo, fonte, bloco)] do 2º nível no ano: fonte = página do Ultimate NZ Soccer ("Capital_2000") e bloco =
    nome ou índice (entre os blocos da página); ou ("rsssf", arquivo, linha inicial, linha final) para uma tabela só da
    RSSSF."""
    out: list[tuple] = []
    # ---- Norte: a Northern League (Premier) até 2020; de 2021 em diante a Div One (NRFL Championship), porque a
    # Northern League passou a ser a fase regional da liga nacional
    if a == 2010:   # fase de classificação de 18 e os 8 primeiros na Premier, com os jogos da classificação somados
        out += [(F1, "Northern League", "Northern_2010_G", "Premier Grading"),
                (F_N10, "Northern League", "Northern_2010_P", "Premier")]
    elif a <= 2020:
        out.append((F1, "Northern League", f"Northern_{a}", "Premier"))
    else:
        out.append((F1, "NRFL Championship", f"Northern_{a}", "Div One"))
    # ---- Centro: Central League (Premier) até 1999; Capital (Federação 5) e Central Federation League (Federação 4)
    # de 2000 a 2004 (a Central League parou) e de 2021 a 2024 (a Central League virou a fase regional da liga nacional);
    # a Central League de novo de 2005 a 2020; a Central League 2 (Div One) em 2025
    if a <= 1999:
        out.append((F1, "Central League", f"Central_{a}", "Premier"))
    elif a <= 2004 or 2021 <= a <= 2024:
        out += [(F1, "Capital Premier League", f"Capital_{a}", "PREMIER"),
                (F1, "Central Federation League", f"CentralFootball_{a}", 0)]
    elif a <= 2020:
        out.append((F1, "Central League", f"Central_{a}", 0))
    elif a >= 2025:
        out.append((F1, "Central League 2", f"Central_{a}", "Div One"))
    # ---- Sul
    if a <= 1996 or a == 1999:
        out += [(F1, "Southern League Norte", f"Southern_{a}", "Div One North"),
                (F1, "Southern League Sul", f"Southern_{a}", "Div One South")]
    elif a <= 1998:
        out.append((F1, "Southern League", f"Southern_{a}", "Premier"))
    if 1998 <= a <= 2021:
        out.append((F1, "Mainland Premier League", f"Mainland_{a}", 0))
    if 2000 <= a <= 2026:
        out.append((F1, "Football South Premier League", f"FootballSouth_{a}", "PREMIER LEAGUE" if a in (2018, 2019) else 0))
    if a in (2018, 2019):   # a 2ª metade: a Southern League (os primeiros das duas) e as ligas dos outros
        out.append((F2, "Southern League", f"Southern_{a}", 0))
        if a == 2018:
            out.append((F2, "Mainland Premier League: qualificação", "Mainland_2018", 1))
        out.append((F2, "Football South Championship", f"FootballSouth_{a}", "CHAMPIONSHIP"))
    if a == 2021:   # os primeiros foram para a Southern League (fase regional da liga nacional): os outros, 2ª fase
        out += [(F2, "Mainland Premier League: 2ª fase", "Mainland_2021", 1),
                (F2, "Football South Championship", "FootballSouth_2021", "CHAMPIONSHIP")]
    if a in RSSSF_SUL:   # Canterbury (Federação 6) e Nelson (Federação 7) só com a tabela da RSSSF
        for grupo, (ini, fim) in RSSSF_SUL[a].items():
            out.append((F1, grupo, ("rsssf", f"nz{a}.html", ini, fim), None))
    return out


# tabelas só da RSSSF (Regional Leagues, Lower Levels): ano -> {grupo: (linha inicial, linha final)}
RSSSF_SUL = {2023: {"Canterbury Premier League": (491, 500), "Nelson Premiership": (523, 531)},
             2024: {"Canterbury Premier League": (395, 405), "Nelson Premiership": (430, 438)},
             2025: {"Canterbury Premier League": (434, 445), "Nelson Premiership": (466, 473)}}
ORDEM_SUL = ["Canterbury Premier League", "Football South Premier League", "Nelson Premiership"]
# RSSSF, 2000-2002: finais de zona e playoff de acesso: ano -> [(fase, arquivo, linha inicial, linha final, obs)]
RSSSF_PLAYOFF = {
    2000: [(F_ZONA, "Central", "nz00.html", 1045, 1053, "final da zona Central (ida e volta) entre o 2º da Central Federation "
            "League (o Manawatu B, 1º, não podia subir) e o 1º da Capital Premier League"),
           (F_ZONA, "Southern", "nz00.html", 1604, 1609, "final da zona Sul (jogo único) entre o 2º da Mainland Premier League "
            "(o Halswell United, 1º, desistiu por falta de dinheiro) e o 1º da Football South Premier League"),
           (F_NAC, "", "nz00.html", 348, 356, "série entre os campeões das três zonas, toda no Memorial Park, Palmerston North"),
           (F_NAC2, "", "nz00.html", 357, 360, "o vencedor da série contra o último da liga nacional (Metro), no North Harbour "
            "Stadium, Albany (Auckland), antes da final da liga nacional")],
    2001: [(F_ZONA, "Central", "nz01.html", 1047, 1054, "final da zona Central (ida e volta) entre o 2º da Central Federation "
            "League (o Napier City Rovers B, 1º, não podia subir) e o 1º da Capital Premier League"),
           (F_NAC, "", "nz01.html", 346, 354, "série entre os campeões das três zonas, toda no Newtown Park, Wellington; o "
            "último da liga nacional (Metro) desistiu antes")],
    2002: [(F_ZONA, "Central", "nz02.html", 1015, 1022, "final da zona Central (ida e volta) entre o 2º da Central Federation "
            "League (o Napier City Rovers B, 1º, não podia subir) e o 1º da Capital Premier League"),
           (F_NAC, "", "nz02.html", 349, 378, "série entre os campeões das três zonas e o último da liga nacional (Waitakere "
            "City), em Auckland")],
}
ESTADIO_RSSSF = {("nz00.html", 351): ("Memorial Park", "Palmerston North"), ("nz00.html", 353): ("Memorial Park", "Palmerston North"),
                 ("nz00.html", 355): ("Memorial Park", "Palmerston North"), ("nz00.html", 358): ("North Harbour Stadium", "Auckland"),
                 ("nz00.html", 1607): ("QEII Stadium", "Christchurch"), ("nz01.html", 349): ("Newtown Park", "Wellington"),
                 ("nz01.html", 351): ("Newtown Park", "Wellington"), ("nz01.html", 353): ("Newtown Park", "Wellington")}
DATA_RSSSF = {("nz00.html", 358): "2000-09-03"}   # "[North Harbour Stadium, Albany, Auckland, Sep 3]": o leitor não lê
# notas de rodapé com a letra errada na página: (arquivo, letra) -> texto
NOTAS_FIX = {("Mainland_2008", "c"): "Ferrymead won 3-0, but fielded an ineligible player - Nelson declared 3-0 winners"}
OBS_NOVOS = {
    1993: "a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo "
          "dela (Northern e Central League Premier, Southern League Div One Norte e Sul); o campeão de cada uma subia para a "
          "fase regional da Superclub; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari B, 1º do Sul, "
          "não podia subir)",
    1994: "a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo "
          "dela; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari, 1º do Sul, não jogou)",
    1995: "a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo "
          "dela; na Southern League, playoff de acesso entre os campeões das zonas",
    1996: "a liga nacional virou um torneio de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, jogadas "
          "à parte, com os clubes da liga nacional entre eles, ficam aqui como o 2º nível",
    1997: "a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; "
          "a Southern League ganhou a Premier acima das duas zonas da Div One",
    1998: "a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; "
          "os clubes de Christchurch de cima (Christchurch United, Rangers, Halswell) deixaram a Southern League pela "
          "Mainland Premier League, do mesmo nível que a Southern League Premier",
    1999: "a liga nacional voltou ao inverno, em duas ligas (North e South Island Soccer League, nzl-1); aqui, as ligas "
          "regionais logo abaixo delas (a Southern League sem a Premier, só as zonas da Div One, ao lado da Mainland)",
    2000: "abaixo da liga nacional, cinco ligas das federações (Northern, Capital e Central Federation Premier, Mainland e "
          "Football South, a \"South of the South League\" da RSSSF); finais de zona e série de acesso entre os três "
          "campeões de zona pela RSSSF: o Caversham venceu a série (campeão da edição), mas perdeu o jogo de acesso para o "
          "Metro, último da liga nacional, que ficou; o Tauranga City subiu no lugar do Nelson Suburbs, que desistiu (o "
          "Caversham recorreu à arbitragem)",
    2001: "abaixo da liga nacional, as cinco ligas das federações; finais de zona e série de acesso pela RSSSF; o Halswell "
          "United (Mainland) desistiu da final da zona Sul e o Caversham foi direto à série; o North Shore United venceu a "
          "série e subiu",
    2002: "abaixo da liga nacional, as cinco ligas das federações; na zona Sul o Caversham foi direto à série (os clubes de "
          "Christchurch já estavam na liga nacional pelo Canterbury United, entidade da cidade); o Caversham venceu a série "
          "com o último da liga nacional (Waitakere City, que caiu) e subiu",
    2003: "abaixo da liga nacional, as cinco ligas das federações; não houve acesso: a liga nacional acabou e os clubes "
          "dela voltaram às ligas regionais em 2004 (RSSSF)",
    2004: "não houve liga nacional no inverno: os clubes dela voltaram às ligas regionais, e a liga de franquias "
          "(NZFC, nzl-1) começou em outubro; a decisão entre os campeões regionais (New Zealand Club Championship) foi "
          "cancelada (RSSSF); os 5º e 6º da Capital e da Central Federation League jogaram um quadrangular por duas vagas na "
          "Central League de 2005 (Wellington United e Manawatu), que fica de fora",
    2009: "o título da Northern League foi decidido num playoff dos 4 primeiros, ganho pelo Melville United (2º da "
          "liga), como no quadro de honra; o Lynn-Avon United foi o 1º da liga",
    2010: "a Northern League em duas fases: classificação de 18 em turno único e os 8 primeiros na Premier, com os jogos da "
          "classificação somados (os outros 10 foram para a Div One A e B); a página da 2ª fase repete os jogos da "
          "classificação",
    2018: "Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South "
          "jogaram a Southern League (2ª fase), e os outros, a qualificação da Mainland e o Championship da Football South",
    2019: "Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South "
          "jogaram a Southern League (2ª fase), e os outros da Football South, o Championship",
    2020: "temporada encurtada pela COVID-19: a Northern League parou depois de 8 rodadas, sem título (\"Season "
          "discontinued due to Coronavirus. No titles awarded\", Ultimate NZ Soccer); as outras ligas terminaram, com "
          "menos rodadas",
    2021: "a liga nacional (National League) passou a ter as ligas regionais como 1ª fase: a Northern e a Central League "
          "ficam na nzl-1 e aqui entram a Div One da Northern (NRFL Championship) e as ligas das federações; no Sul, a "
          "Mainland e a Football South Premier League foram a classificação para a Southern League (os 5 primeiros da "
          "Mainland e os 3 da Football South), que fica de fora, e os outros jogaram uma 2ª fase; a fase nacional de 2021 "
          "foi cancelada (COVID-19)",
    2022: "as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as "
          "ligas logo abaixo delas; a Canterbury Premier League (Federação 6) fica de fora, sem tabela nem jogos na fonte (a "
          "Wikipédia, \"Mainland Premier League\", dá só o campeão: FC Twenty 11), e a Nelson Premiership também",
    2023: "as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as "
          "ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; os campeões da Capital e da Central "
          "Federation League e os da Canterbury, da Football South e da Nelson jogavam playoffs de acesso à Central e à "
          "Southern League (só na observação)",
    2024: "as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as "
          "ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso à Central e à "
          "Southern League só na observação",
    2025: "a Central League ganhou a 2ª divisão (Central League 2), que fica aqui no lugar da Capital e da Central "
          "Federation League (que caíram para o 3º nível); Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso "
          "só na observação",
    2026: "a Canterbury Premier League e a Nelson Premiership de 2026 ficam de fora (sem tabela nem jogos: o Ultimate NZ "
          "Soccer não tem as páginas e a RSSSF vai até 2025; a Wikipédia, \"Mainland Premier League\", dá só o campeão "
          "da Canterbury: Nomads United B)",
}
SEM_TITULO = {(2020, "Northern League")}   # temporada interrompida (COVID-19): "No titles awarded"
ACESSO = {   # playoffs de acesso às ligas regionais da liga nacional, 2023-2025 (RSSSF): só na observação
    2023: "acesso (RSSSF): Island Bay United (Capital) 4-0 e 3-0 Marist Palmerston North (Central Federation); na "
          "Southern League, FC Nelson 3-2 e 0-3 Universities e Roslyn-Wakari 2-2 e 0-0 Universities (pênaltis): subiu o "
          "Universities (Canterbury); o Mosgiel, 1º da Football South, recusou o playoff",
    2024: "acesso (RSSSF): Palmerston North United (Central Federation) 0-2 e 0-2 Upper Hutt City (Capital); na Southern "
          "League, Waimakariri United 2-3 e 4-3 FC Nelson (pênaltis) e Wanaka 5-1 e 4-3 Waimakariri United: subiu o "
          "Wanaka (Football South); o Mosgiel, 1º da Football South, recusou o playoff",
    2025: "acesso (RSSSF): o 1º da Central League 2 (FC Western) subiu direto; na Southern League, Halswell United 3-1 e "
          "2-3 FC Nelson e Halswell United 1-4 e 0-3 Northern: subiu o Northern (Football South)",
}
# conferência com o quadro de honra: grupo -> (arquivo, anos, coluna); coluna None = pares (ano, campeão) na linha
HONRA_NOVA = {"Northern League": ("Northern_honra.htm", range(1993, 2021), 1),
              "NRFL Championship": ("Northern_honra.htm", range(2021, 2027), 2),
              "Central League": ("Central_honra.htm", range(1993, 2021), 1),
              "Central League 2": ("Central_honra.htm", range(2025, 2027), 2),
              "Southern League Norte": ("Southern_honra.htm", range(1993, 2000), 3),
              "Southern League": ("Southern_honra.htm", range(1997, 2020), 2),
              "Capital Premier League": ("Capital_honra.htm", range(2000, 2025), 1),
              "Central Federation League": ("CentralFootball_honra.htm", range(2000, 2025), 1),
              "Mainland Premier League": ("Mainland_honra.htm", range(1998, 2022), None),
              "Football South Premier League": ("FootballSouth_honra.htm", range(2000, 2027), None)}


def honra_nova() -> dict[tuple[str, int], str]:
    out: dict[tuple[str, int], str] = {}
    for grupo, (arq, anos, col) in HONRA_NOVA.items():
        for c in unzs.linhas(arq):
            pares = [(c[0], c[col])] if col is not None and len(c) > col else \
                [(c[k], c[k + 1]) for k in range(len(c) - 1)] if col is None else []
            for x, v in pares:
                if re.fullmatch(r"\d{4}", x or "") and int(x) in anos and v and (grupo, int(x)) not in out:
                    out[(grupo, int(x))] = v
    return out


def _bloco(stem: str, sel) -> unzs.Bloco:
    bs = [b for b in unzs.blocos_arq(stem) if b.linhas_matriz or b.tabela]
    return bs[sel] if isinstance(sel, int) else next(b for b in bs if b.nome == sel)


def grupo_unzs(ano: int, fase: str, grupo: str, stem: str, sel, alinhados: list[str], extras: list[str] | None = None) \
        -> tuple[dict, list[dict]]:
    """Um grupo do Ultimate NZ Soccer: (grupo, jogos), com os nomes alinhados entre a matriz e a tabela e as notas."""
    b = _bloco(stem, sel)
    if extras:
        b.extras = extras
    notas = unzs.notas_arq(stem)
    notas.update({l: t for (s, l), t in NOTAS_FIX.items() if s == stem})
    tab_cl = [clube(r["nome"], ano) for r in b.tabela]
    mat_cl = {t: clube(t, ano) for t in b.todos()} if b.linhas_matriz else {}
    if mat_cl and b.tabela:
        sobra_m = [t for t, c in mat_cl.items() if c not in tab_cl and t in b.times]   # os sem linha (extras) não contam
        sobra_t = [c for c in tab_cl if c not in mat_cl.values()]
        if len(sobra_m) != len(sobra_t) or len(sobra_m) > 1:
            raise AssertionError((stem, grupo, sobra_m, sobra_t))
        for t, c in zip(sobra_m, sobra_t):
            alinhados.append(f"{ano}, {grupo}: \"{t}\" (matriz) = \"{c}\" (tabela)")
            NOMES[mat_cl[t]][f"unzs:{t}"].remove(ano)
            NOMES[c][f"unzs:{t}"].append(ano)
            mat_cl[t] = c
    g = {"tab": [{**r, "clube": c} for r, c in zip(b.tabela, tab_cl)], "jogos": [],
         "fonte": f"Ultimate NZ Soccer ({stem})", "linha": b.linha}
    js = []
    for j in b.jogos():
        d = {"fase": fase, "grupo": grupo, "m": mat_cl[j.mandante], "v": mat_cl[j.visitante], "gm": j.gm, "gv": j.gv,
             "esp": "", "obs": [], "fonte_id": f"unzs:{stem}:{j.linha}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
        if j.turno_unico:
            d["obs"].append("mando não informado (turno único, matriz em triângulo): o 1º time é o da linha")
        if j.texto.upper() == "DNP" or j.texto.lower() == "np":
            d["esp"] = "n/p"
            d["obs"].append("não jogado (\"DNP\" na matriz)")
        elif j.letra:
            txt = notas.get(j.letra)
            if txt is None:
                raise AssertionError(("nota sem texto", stem, j))
            if j.gm is None:
                venc = vencedor_wo(txt, j.mandante, j.visitante)
                if venc is None:
                    raise AssertionError(("W.O. sem vencedor", stem, j, txt))
                d["esp"] = "wo"
                d["venc"] = mat_cl[venc]
                d["obs"].append(f"vitória do {mat_cl[venc]} por W.O., sem placar")
            d["obs"].append(nota_pt(j.letra, txt))
        elif j.gm is None:
            raise AssertionError(("célula", stem, j))
        js.append(d)
    g["jogos"] = list(js)
    return g, js


AVISOS_RSSSF: list[str] = []


def grupo_rsssf(ano: int, arq: str, ini: int, fim: int) -> dict:
    ls = rsssf_oce.texto(RSSSF_NZL1 / arq)
    tab = []
    for k in range(ini, fim + 1):
        m = re.match(r"^\s*(\d+)\s*\.?\s*(\S.*\S)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\b", ls[k - 1])
        if m:
            r = {"pos": len(tab) + 1, "nome": m[2], "j": int(m[3]), "v": int(m[4]), "e": int(m[5]), "d": int(m[6]),
                 "gp": int(m[7]), "gc": int(m[8]), "pts": int(m[9]), "linha": k}
            if int(m[1]) != r["pos"]:
                raise AssertionError(("tabela da RSSSF", arq, k, ls[k - 1]))
            if r["v"] + r["e"] + r["d"] != r["j"]:
                AVISOS_RSSSF.append(f"{ano}: tabela da RSSSF ({arq}, linha {k}): {m[2]} com {r['j']} jogos e "
                                    f"{r['v']}/{r['e']}/{r['d']} V/E/D")
            tab.append({**r, "clube": clube(r["nome"], ano, "rsssf")})
    return {"tab": tab, "jogos": [], "fonte": f"RSSSF ({arq.replace('.html', '')})", "linha": ini}


def jogos_rsssf(ano: int, fase: str, grupo: str, arq: str, ini: int, fim: int) -> list[dict]:
    ls = rsssf_oce.texto(RSSSF_NZL1 / arq)
    js, _ = rsssf_oce.ler(ls[ini - 1:fim], ano, ignorar=[r"(?i)aggregate"])
    out = []
    for j in js:
        k = j.linha + ini
        v, est = j.visitante, ""
        if (m := re.fullmatch(r"(.+?)\s*\(([^)]+)\)", v)):
            v, est = m[1], m[2]
        d = {"fase": fase, "grupo": grupo, "m": clube(j.mandante, ano, "rsssf"), "v": clube(v, ano, "rsssf"),
             "gm": j.gm, "gv": j.gv, "esp": "", "obs": [], "fonte": "RSSSF", "fonte_id": f"rsssf:{arq.replace('.html', '')}:{k}",
             "cidade": "", "data": DATA_RSSSF.get((arq, k), j.data or ""), "gols_texto": j.gols_texto or ""}
        if (arq, k) in ESTADIO_RSSSF:
            d["estadio"], d["cidade"] = ESTADIO_RSSSF[(arq, k)]
        elif est:
            d["estadio"], d["cidade"] = est, "Auckland"
        out.append(d)
    return out


def _tabela_calc(jogos: list[dict], pv: int = 3) -> list[dict]:
    t = tabela_dos_jogos(jogos, pv)
    ordem = sorted(t, key=lambda c: (-t[c][6], -(t[c][4] - t[c][5]), -t[c][4]))
    return [{"pos": k + 1, "clube": c, "j": t[c][0], "v": t[c][1], "e": t[c][2], "d": t[c][3], "gp": t[c][4], "gc": t[c][5],
             "pts": t[c][6]} for k, c in enumerate(ordem)]


def curto(gr: str) -> str:
    return gr.replace(" Premier League", "").replace(" League", "").replace(" Premiership", "")


def nova(ano: int, L: dict, hon: dict, avisos: list[str], alinhados: list[str], resumo: list) -> None:
    """Uma edição de 1993 em diante: grava nas listas de L."""
    jogos: list[dict] = []
    grupos: dict[tuple[str, str], dict] = {}
    for fase, grupo, fonte, sel in grupos_spec(ano):
        if isinstance(fonte, tuple):
            grupos[(fase, grupo)] = grupo_rsssf(ano, *fonte[1:])
            continue
        extras = None
        if fase == F_N10:   # Northern 2010: as colunas sem linha são os outros 10 da classificação
            extras = _bloco("Northern_2010_G", "Premier Grading").times
        g, js = grupo_unzs(ano, fase, grupo, fonte, sel, alinhados, extras)
        if fase == F_N10:   # os jogos da classificação repetidos na 2ª fase contam na tabela dela, mas não de novo
            # entre os 8, a matriz é de mando (o jogo da classificação na casa de quem foi mandante, o novo na outra);
            # contra os outros 10 (colunas sem linha), o placar é do ponto de vista do time da linha
            prev = {(x["m"], x["v"], x["gm"], x["gv"]): x for x in grupos[(F1, grupo)]["jogos"]}
            oito = {r["clube"] for r in g["tab"]}
            novos, somados = [], []
            for d in js:
                k = (d["m"], d["v"], d["gm"], d["gv"])
                k2 = (d["v"], d["m"], d["gv"], d["gm"])
                if k in prev:
                    somados.append(prev.pop(k))
                elif d["v"] not in oito and k2 in prev:
                    somados.append(prev.pop(k2))
                elif d["v"] not in oito:
                    raise AssertionError(("2010: jogo com os de fora sem a classificação", d))
                else:
                    novos.append(d)
            n8 = len(g["tab"])
            if len(novos) != n8 * (n8 - 1) // 2:
                raise AssertionError(("2010: jogos novos da 2ª fase", len(novos)))
            g["jogos"] = somados + novos
            g["somados"] = len(somados)
            js = novos
        grupos[(fase, grupo)] = g
        jogos += js
    if ano == 2009:   # o título da Northern League no playoff dos 4 primeiros (o quadro de honra dá o Melville United)
        ls = unzs.linhas("Northern_playoffs.htm")
        g = grupos.setdefault((F_N09, ""), {"tab": [], "jogos": [], "fonte": "", "linha": 53})
        for lin, rod in PLAYOFF_N09.items():
            m, pl, v = ls[lin][6:9]
            gm, gv = (int(x) for x in pl.split("-"))
            d = {"fase": F_N09, "grupo": "", "m": clube(m, ano), "v": clube(v, ano), "gm": gm, "gv": gv, "esp": "",
                 "obs": [rod, "mando não informado: o 1º time é o da página"], "fonte_id": f"unzs:Northern_playoffs:{lin}",
                 "fonte": "Ultimate NZ Soccer", "cidade": ""}
            g["jogos"].append(d)
            jogos.append(d)
    # ---- campeões regionais: o 1º de cada grupo; Southern League 1993-1995: o playoff de acesso entre as zonas
    camp_reg: list[tuple[str, str]] = []
    for (fase, grupo), g in grupos.items():
        if g["tab"] and not (fase == F1 and (F_N10, grupo) in grupos):
            camp_reg.append((grupo, g["tab"][0]["clube"]))
    if (F_N09, "") in grupos:
        fj = grupos[(F_N09, "")]["jogos"][-1]
        camp_reg = [(gr, (fj["m"] if fj["gm"] > fj["gv"] else fj["v"]) if gr == "Northern League" else c) for gr, c in camp_reg]
    fin = [f for f in unzs.finais("Southern", ano) if "won" in f[4]] if 1993 <= ano <= 1999 else []
    if fin:
        (a, p1, p2, b, nota, lin), = fin
        ca, cb = clube(a, ano), clube(b, ano)
        g = grupos.setdefault((F_SUL, ""), {"tab": [], "jogos": [], "fonte": "", "linha": lin})
        g1 = [int(x) for x in p1.split("-")]
        g2 = [int(x) for x in p2.split("-")]
        for k, (m, v, gm, gv) in enumerate(((ca, cb, g1[0], g1[1]), (cb, ca, g2[1], g2[0])), 1):
            d = {"fase": F_SUL, "grupo": "", "m": m, "v": v, "gm": gm, "gv": gv, "esp": "",
                 "obs": [f"{k}º jogo do playoff de acesso entre as zonas Norte e Sul"] +
                        ([f"nota do Ultimate NZ Soccer: \"{nota}\""] if k == 2 and nota else []),
                 "fonte_id": f"unzs:Southern_{ano}:{lin}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
            g["jogos"].append(d)
            jogos.append(d)
        ag_a, ag_b = g1[0] + g2[0], g1[1] + g2[1]
        venc = ca if ag_a > ag_b else cb
        if ag_a == ag_b or not cc.chave(nota).startswith(cc.chave(a if venc == ca else b)):
            raise AssertionError(("playoff da Southern", ano, fin))
        camp_reg = [x for x in camp_reg if not x[0].startswith("Southern League ")] + [("Southern League", venc)]
    # ---- finais de zona e playoff de acesso (RSSSF, 2000-2002)
    camp = vice = ""
    cl_ed: list[dict] = []
    cl_fonte = ""
    for fase, zona, arq, ini, fim, _ in RSSSF_PLAYOFF.get(ano, []):
        js = jogos_rsssf(ano, fase, "", arq, ini, fim)
        for d in js:
            if zona:
                d["obs"].append(f"final da zona {'Sul' if zona == 'Southern' else zona}")
        g = grupos.setdefault((fase, ""), {"tab": [], "jogos": [], "fonte": f"RSSSF ({arq[:-5]})", "linha": ini})
        for d in js:
            g["jogos"].append(d)
            jogos.append(d)
        if fase == F_NAC:
            _, pt = rsssf_oce.ler(rsssf_oce.texto(RSSSF_NZL1 / arq)[ini - 1:fim], ano)
            if pt:
                g["tab"] = [{"pos": r["pos"], "nome": r["nome"], "clube": clube(r["nome"], ano, "rsssf"), "j": r["j"], "v": r["v"],
                             "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"], "pts": r["pts"]} for r in pt[0].linhas]
            cl_ed = sem_nsl(ano, g["tab"] or _tabela_calc(g["jogos"]))
            camp, vice = cl_ed[0]["clube"], cl_ed[1]["clube"]
            cl_fonte = f"RSSSF ({arq[:-5]})" + ("" if g["tab"] else ": tabela calculada dos jogos")
    # ---- conferência com o quadro de honra
    for grupo, c1 in camp_reg:
        gr_h = "Southern League Norte" if grupo == "Southern League" and ano <= 1999 and ano not in (1997, 1998) else grupo
        if (gr_h, ano) not in hon and grupo in HONRA_NOVA and ano in HONRA_NOVA[grupo][1]:
            avisos.append(f"{ano}: {grupo} sem quadro de honra")
            continue
        if (gr_h, ano) not in hon:
            continue
        h = hon[(gr_h, ano)]
        hc = [clube(p, ano, "honra") for p in re.split(r"\s*\((?:N|S|N & overall|S and overall)\)\s*", h) if p.strip()]
        quem = [c1]
        if grupo.startswith("Southern League ") or (grupo == "Southern League" and gr_h != grupo):
            quem = [g["tab"][0]["clube"] for (f, gr), g in grupos.items() if gr.startswith("Southern League ")]
        for q in quem:
            if not any(cc.chave(h2).startswith(cc.chave(q)) or cc.chave(q).startswith(cc.chave(h2)) for h2 in hc):
                avisos.append(f"{ano}: {grupo}: 1º da fonte {q} x quadro de honra \"{h}\"")
    # ---- conferência tabela x jogos
    pvs = Counter()
    for (fase, grupo), g in grupos.items():
        g["pv"] = pontos_por_vitoria(g["tab"]) if g["tab"] else None
        if g["pv"]:
            pvs[g["pv"]] += len(g["tab"])
    pv = pvs.most_common(1)[0][0]
    conf, diverg, detalhes = 0, 0, []
    for (fase, grupo), g in grupos.items():
        if not g["tab"] or not g["jogos"]:
            continue
        conf += 1
        calc = tabela_dos_jogos(g["jogos"], g["pv"] or pv)
        difs = []
        for r in g["tab"]:
            c = calc.get(r["clube"], [0] * 7)
            pub = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]]
            if c != pub:
                difs.append(f"{r['clube']} {'/'.join(map(str, pub))} x jogos {'/'.join(map(str, c))}")
        if difs:
            diverg += 1
            detalhes.append(f"{ano}, {grupo or fase}: " + "; ".join(difs))
    # ---- data e rodada da RSSSF nas ligas regionais de 2000-2005 (NZL2-006)
    n_datas = datas_rsssf.completar(ano, jogos, NOMES)
    if n_datas:
        avisos.append(f"{ano}: {n_datas} jogos das ligas regionais com a data da RSSSF")
    # ---- grava
    for n, d in enumerate(jogos, 1):
        L["pa"].append(linha_partida(ano, n, d))
    for (fase, grupo), g in grupos.items():
        for r in g["tab"]:
            L["tp"].append([ano, fase, grupo, r["pos"], r.get("nome", r["clube"]), r["clube"], r["j"], r["v"], r["e"], r["d"],
                            r["gp"], r["gc"], r["pts"], g["fonte"]])
    for r in cl_ed:
        L["cl"].append([ano, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], "",
                        "campeao" if r["pos"] == 1 else ("vice" if r["pos"] == 2 else ""), cl_fonte,
                        "campanha na série de acesso entre os campeões de zona"])
    fases_ed: list[str] = []
    for (fase, grupo) in grupos:
        if fase not in fases_ed:
            fases_ed.append(fase)
    for ordem, fase in enumerate(fases_ed, 1):
        ngr = sum(1 for f, gr in grupos if f == fase and gr)
        if fase == F1:
            acima = ("da fase regional da Superclub Competition" if ano <= 1995 else
                     "ao lado da liga nacional de verão (Summer Soccer League)" if ano <= 1998 else
                     "da North e da South Island Soccer League" if ano == 1999 else
                     "da National League" if ano <= 2003 else
                     "sem liga nacional no inverno" if ano == 2004 else
                     "ao lado da liga nacional de franquias, de verão" if ano <= 2020 else
                     "das ligas regionais da National League (Northern, Central e Southern League)")
            txt = (f"as ligas regionais em paralelo, {'abaixo ' if acima.startswith('da') else ''}{acima}; o 1º de cada uma é o "
                   "campeão regional")
            if any(gr.startswith("Southern League ") for f, gr in grupos):
                txt += " (a Southern League em duas zonas" + (", com playoff de acesso entre elas)" if fin else ")")
            if ano in (2018, 2019, 2021):
                txt += "; a Mainland e a Football South Premier League são a 1ª metade da temporada"
            L["fa"].append([ano, ordem, fase, "grupos", ngr, "pontos_corridos", txt])
        elif fase == F2:
            L["fa"].append([ano, ordem, fase, "grupos", ngr, "pontos_corridos",
                            "2ª metade no Sul: " + ("a Southern League com os primeiros da Mainland e da Football South, e "
                                                    "os outros em ligas à parte" if ano < 2021 else
                                                    "os que não foram para a Southern League (fase regional da liga "
                                                    "nacional, fora daqui)")])
        elif fase == F_N10:
            L["fa"].append([ano, ordem, fase, "grupos", 1, "pontos_corridos",
                            "os 8 primeiros da classificação em turno único, com os jogos da classificação somados; o 1º é "
                            "o campeão da Northern League"])
        elif fase == F_N09:
            L["fa"].append([ano, ordem, fase, "mata_mata", "", "jogo_unico",
                            "os 4 primeiros da Northern League: semifinal maior (1º x 2º, o vencedor vai à final) e menor "
                            "(3º x 4º), final preliminar e final; o vencedor é o campeão da Northern League"])
        elif fase == F_SUL:
            L["fa"].append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                            "playoff de acesso entre as zonas Norte e Sul da Southern League (ida e volta); o vencedor no "
                            "agregado sobe para a fase regional da Superclub e é o campeão da Southern League"])
        elif fase == F_ZONA:
            L["fa"].append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                            "a final da zona Central (Central Federation x Capital, ida e volta)" +
                            (" e a da zona Sul (Mainland x Football South, jogo único)" if ano == 2000 else "") +
                            "; o vencedor joga a série de acesso (o da zona Norte é o campeão da Northern League)"])
        elif fase == F_NAC:
            L["fa"].append([ano, ordem, fase, "liga", "", "pontos_corridos",
                            "os campeões das zonas Norte, Central e Sul" + (" e o último da liga nacional" if ano == 2002 else "")
                            + " em turno único, em sede única; o 1º sobe para a liga nacional e, se vem das ligas "
                            "regionais, é o campeão da edição"])
        elif fase == F_NAC2:
            L["fa"].append([ano, ordem, fase, "mata_mata", "", "jogo_unico",
                            "o vencedor da série contra o último da liga nacional, por uma vaga nela"])
    clubes_ed = {d["m"] for d in jogos} | {d["v"] for d in jogos} | {r["clube"] for g in grupos.values() for r in g["tab"]}
    tam = {gr: len(g["tab"]) for (f, gr), g in grupos.items() if f == F1}
    sem_jogos = [gr for (f, gr), g in grupos.items() if g["tab"] and not g["jogos"]]
    formato = ("jogos incompletos: " if sem_jogos else "") + \
        "ligas regionais (" + ", ".join(f"{curto(gr)} {k}" for gr, k in tam.items()) + " clubes)"
    if (F_N10, "Northern League") in grupos:
        formato += " + 2ª fase da Northern League (8 clubes)"
    if (F_N09, "") in grupos:
        formato += " + playoff do título da Northern League (4 clubes)"
    if any(f == F2 for f, _ in grupos):
        formato += " + 2ª fase no Sul (" + ", ".join(f"{curto(gr)} {len(g['tab'])}" for (f, gr), g in grupos.items()
                                                    if f == F2) + " clubes)"
    if fin:
        formato += " + playoff de acesso da Southern League (ida e volta)"
    if any(f == F_ZONA for f, _ in grupos):
        formato += " + finais de zona"
    if any(f == F_NAC for f, _ in grupos):
        n_serie = len({x for d in jogos if d["fase"] == F_NAC for x in (d["m"], d["v"])})   # com o último da NSL (2002)
        formato += f" + série de acesso ({n_serie} clubes)" + (" + jogo com o último da liga nacional"
                                                                  if any(f == F_NAC2 for f, _ in grupos) else "")
    obs = "campeões regionais: " + ", ".join(f"{gr} {c}" if (ano, gr) not in SEM_TITULO else
                                            f"{gr} sem título (1º: {c})" for gr, c in camp_reg)
    if OBS_NOVOS.get(ano):
        obs += "; " + OBS_NOVOS[ano]
    elif 2005 <= ano <= 2020:
        obs += ("; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, "
                "Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º "
                "nível")
    if ACESSO.get(ano):
        obs += "; " + ACESSO[ano]
    if sem_jogos:
        obs += "; só a tabela final: " + ", ".join(sem_jogos)
    outros_pv = sorted({gr for (f, gr), g in grupos.items() if g["pv"] and g["pv"] != pv and gr})
    if outros_pv:
        obs += f"; {pv} pontos por vitória, salvo {', '.join(outros_pv)} ({5 - pv})"
    if not camp:
        obs += "; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)"
    fontes = "Ultimate NZ Soccer" + (" + RSSSF" if ano in RSSSF_PLAYOFF or ano in RSSSF_SUL else "")
    L["ed"].append([ano, ano, ano, f"Ligas regionais {ano}", len(clubes_ed), pv, 1, 0, formato, camp, vice, "", fontes, obs, ""])
    gols = sum((d["gm"] or 0) + (d["gv"] or 0) for d in jogos)
    esperados = 0
    for (f, gr), g in grupos.items():
        if g.get("somados"):   # Northern 2010, 2ª fase: só os jogos novos (turno único entre os 8)
            esperados += len(g["tab"]) * (len(g["tab"]) - 1) // 2
        elif g["jogos"] and g["tab"]:
            esperados += sum(r["j"] for r in g["tab"]) // 2
        elif g["jogos"]:
            esperados += len(g["jogos"])
    L["co"].append([ano, len(jogos), "", conf, diverg, gols, sum(1 for g in GOLS if g[0].startswith(f"{ano}-")),
                    ("tabela sem os jogos: " + ", ".join(sem_jogos) if sem_jogos else "") +
                    (f"; esperados {esperados} pelas tabelas publicadas" if esperados else "")])
    resumo.append((ano, len(jogos), gols, camp or "-", vice or "-", formato, dict(camp_reg), sem_jogos))
    avisos += detalhes


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


# ---------------------------------------------------------------- principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    hon = honra()
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, avisos, alinhados = [], [], [], [], [], [], [], [], []
    for ano in ANOS:
        jogos: list[dict] = []          # todos os jogos da edição, na ordem
        grupos: dict[tuple[str, str], dict] = {}   # (fase, grupo) -> {"tab": [...], "jogos": [...], "pv": n, "fonte": ...}
        campeoes_reg: dict[str, str] = {}
        for reg in REGIOES:
            notas = unzs.notas(reg, ano)
            gs = grupos_do_ano(reg, ano)
            if not gs:
                raise AssertionError(("sem 2º nível", reg, ano))
            grading = {}   # Northern 1983: par -> jogo da classificatória
            for fase, grupo, b in gs:
                troca = TROCA_TABELA.get((ano, grupo), {})
                for r in b.tabela:
                    if r["nome"] in troca:
                        r["nome_fonte"], r["nome"] = r["nome"], troca[r["nome"]]
                # nomes: matriz e tabela; vale o da tabela quando os dois dão nomes diferentes ao mesmo time
                tab_cl = [clube(r["nome"], ano) for r in b.tabela]
                mat_cl = {t: clube(t, ano) for t in b.times}
                if b.times and b.tabela:
                    sobra_m = [t for t, c in mat_cl.items() if c not in tab_cl]
                    sobra_t = [c for c in tab_cl if c not in mat_cl.values()]
                    if len(sobra_m) != len(sobra_t) or len(sobra_m) > 1:
                        raise AssertionError((reg, ano, grupo, sobra_m, sobra_t))
                    for t, c in zip(sobra_m, sobra_t):
                        alinhados.append(f"{ano}, {grupo}: \"{t}\" (matriz) = \"{c}\" (tabela)")
                        NOMES[mat_cl[t]][f"unzs:{t}"].remove(ano)
                        NOMES[c][f"unzs:{t}"].append(ano)
                        mat_cl[t] = c
                g = grupos.setdefault((fase, grupo), {"tab": [], "jogos": [], "fonte": f"Ultimate NZ Soccer ({reg}_{ano})",
                                                      "linha": b.linha})
                for r, c in zip(b.tabela, tab_cl):
                    g["tab"].append({**r, "clube": c})
                bjs = b.jogos()
                if grupo == "Northern League B":
                    novos = []
                    pares = defaultdict(list)
                    for j in bjs:
                        pares[frozenset((j.mandante, j.visitante))].append(j)
                    for par, js in pares.items():
                        gj = grading.get(par)
                        if gj is None or len(js) != 2:
                            raise AssertionError(("1983 B", par, js))
                        def igual(j):
                            a = (gj["gm"], gj["gv"]) if mat_cl[j.mandante] == gj["m"] else (gj["gv"], gj["gm"])
                            return (j.gm, j.gv) == a
                        repete = next((j for j in js if igual(j)), None)
                        if repete is None:
                            raise AssertionError(("1983 B sem o jogo da classificatória", par))
                        # o jogo da classificatória ganha o mando da matriz do B
                        gj["m"], gj["v"] = mat_cl[repete.mandante], mat_cl[repete.visitante]
                        gj["gm"], gj["gv"] = repete.gm, repete.gv
                        gj["obs"] = [o for o in gj["obs"] if not o.startswith("mando")] + \
                            ["o mando vem da matriz do grupo B da 2ª fase, que repete este jogo"]
                        g["jogos"].append(gj)   # conta também na tabela do B
                        novos += [j for j in js if j is not repete]
                    bjs = novos
                for j in bjs:
                    m, v = mat_cl[j.mandante], mat_cl[j.visitante]
                    d = {"fase": fase, "grupo": grupo, "m": m, "v": v, "gm": j.gm, "gv": j.gv, "esp": "", "obs": [],
                         "fonte_id": f"unzs:{reg}_{ano}:{j.linha}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
                    if j.turno_unico:
                        d["obs"].append("mando não informado (turno único, matriz em triângulo): o 1º time é o da linha")
                    if j.texto.upper() == "DNP" or j.texto.lower() == "np":
                        d["esp"] = "n/p"
                        d["obs"].append("não jogado (\"DNP\" na matriz)")
                    elif j.letra:
                        txt = notas.get(j.letra)
                        if txt is None:
                            raise AssertionError(("nota sem texto", reg, ano, j))
                        if j.gm is None:
                            venc = vencedor_wo(txt, j.mandante, j.visitante)
                            if venc is None:
                                raise AssertionError(("W.O. sem vencedor", reg, ano, j, txt))
                            d["esp"] = "wo"
                            d["venc"] = mat_cl[venc]
                            d["obs"].append(f"vitória do {mat_cl[venc]} por W.O., sem placar")
                        d["obs"].append(nota_pt(j.letra, txt))
                    elif j.gm is None:
                        raise AssertionError(("célula", reg, ano, j))
                    g["jogos"].append(d)
                    jogos.append(d)
                    if grupo == "Northern League" and ano == 1983:
                        grading[frozenset((j.mandante, j.visitante))] = d
            # campeão regional
            if reg == "Southern" and any(gr != "Southern League" for _, gr, _ in gs):
                pass   # decidido na decisão da Southern League (abaixo)
            else:
                gr = "Northern League A" if (reg, ano) == ("Northern", 1983) else nome_regiao(reg)
                fs = F_N83 if gr.endswith(" A") else F1
                campeoes_reg[reg] = grupos[(fs, gr)]["tab"][0]["clube"]
        # Southern League: final de ida e volta (1980-1986) ou playoff de 4 (1974, 1984)
        dividida = any(gr.startswith("Southern League ") for _, gr in grupos)
        fin = [f for f in unzs.finais("Southern", ano) if not re.fullmatch(r"\d+-\d+", f[3]) and re.search(r"[a-z]", f[3])
               and "won" in f[4]] if dividida else []
        if (F_SUL, "Southern League (playoff)") in grupos:
            campeoes_reg["Southern"] = grupos[(F_SUL, "Southern League (playoff)")]["tab"][0]["clube"]
        elif fin:
            (a, p1, p2, b, nota, lin), = fin
            ca, cb = clube(a, ano), clube(b, ano)
            g = grupos.setdefault((F_SUL, ""), {"tab": [], "jogos": [], "fonte": "", "linha": lin})
            g1 = [int(x) for x in p1.split("-")]
            g2 = [int(x) for x in p2.split("-")]
            for k, (m, v, gm, gv) in enumerate(((ca, cb, g1[0], g1[1]), (cb, ca, g2[1], g2[0])), 1):
                d = {"fase": F_SUL, "grupo": "", "m": m, "v": v, "gm": gm, "gv": gv, "esp": "",
                     "obs": [f"{k}º jogo da final entre os campeões das zonas Norte e Sul"] +
                            ([f"nota do Ultimate NZ Soccer: \"{nota}\""] if k == 2 and nota else []),
                     "fonte_id": f"unzs:Southern_{ano}:{lin}", "fonte": "Ultimate NZ Soccer", "cidade": ""}
                g["jogos"].append(d)
                jogos.append(d)
            ag_a, ag_b = g1[0] + g2[0], g1[1] + g2[1]
            if ag_a == ag_b:
                raise AssertionError(("final empatada", ano))
            campeoes_reg["Southern"] = ca if ag_a > ag_b else cb
            if not nota or campeoes_reg["Southern"] != (ca if cc.chave(nota).startswith(cc.chave(a)) else cb):
                avisos.append(f"{ano}: final da Southern League: nota \"{nota}\" x agregado")
        elif any(gr.startswith("Southern League ") for _, gr in grupos):
            raise AssertionError(("Southern sem decisão", ano))
        # conferência com o quadro de honra
        for reg in REGIOES:
            h = hon.get((reg, ano), "")
            if not h:
                avisos.append(f"{ano}: {reg} sem quadro de honra")
                continue
            partes = re.split(r"\s*\((?:N|S)\)\s*", h)
            hc = {clube(p, ano, "honra") for p in partes if p.strip()}
            if reg == "Southern" and dividida:   # o quadro de honra dá o 1º de cada zona
                quem = {g["tab"][0]["clube"] for (f, gr), g in grupos.items() if f == F1 and gr.startswith("Southern League ")}
            else:
                quem = {campeoes_reg[reg]}
            if not all(any(cc.chave(h2).startswith(cc.chave(q)) or cc.chave(q).startswith(cc.chave(h2)) for h2 in hc)
                       for q in quem):
                avisos.append(f"{ano}: {reg}: 1º da fonte {', '.join(sorted(quem))} x quadro de honra \"{h}\"")
        # playoff nacional
        camp = vice = ""
        cl_ed = []
        if ano in PLAYOFF:
            pj, pt = playoff_nacional(ano)
            g = grupos.setdefault((F_NAC, ""), {"tab": [], "jogos": [], "fonte": f"RSSSF (nz{ano % 100})", "linha": 0})
            for k, x in enumerate(pj):
                d = {"fase": F_NAC, "grupo": "", "m": clube(x["m"], ano, "rsssf"), "v": clube(x["v"], ano, "rsssf"),
                     "gm": x["gm"], "gv": x["gv"], "esp": x["esp"], "obs": [], "fonte": "RSSSF",
                     "fonte_id": f"rsssf:nz{ano % 100}:{x['linha']}", "cidade": ""}
                if x["esp"] == "n/p":
                    d["obs"].append("não jogado (\"n/p\" na RSSSF)")
                if x["neutro"]:
                    d["obs"].append(f"jogo-desempate em campo neutro ({x['neutro']})")
                    d["cidade"] = "Wanganui"
                elif ano == 1972:
                    d["obs"].append(f"{k + 1}º jogo do playoff (ida e volta)")
                g["jogos"].append(d)
                jogos.append(d)
            for r in pt:
                g["tab"].append({**r, "clube": clube(r["nome"], ano, "rsssf"), "pos": len(g["tab"]) + 1})
            if pt:
                cl_ed = sem_nsl(ano, g["tab"])
                camp, vice = cl_ed[0]["clube"], cl_ed[1]["clube"]
            else:   # 1972: Wellington Diamond United x Hamilton, decidido no jogo-desempate
                dj = g["jogos"][-1]
                camp, vice = (dj["m"], dj["v"]) if dj["gm"] > dj["gv"] else (dj["v"], dj["m"])
                cl_ed = [{"clube": camp, "pos": 1}, {"clube": vice, "pos": 2}]
        # ---- grava a edição
        pvs = Counter()
        for (fase, grupo), g in grupos.items():
            g["pv"] = pontos_por_vitoria(g["tab"]) if g["tab"] else None
            if g["pv"]:
                pvs[g["pv"]] += len(g["tab"])
        pv = pvs.most_common(1)[0][0]
        outros_pv = sorted({gr for (f, gr), g in grupos.items() if g["pv"] and g["pv"] != pv and gr})
        conf, diverg, detalhes = 0, 0, []
        for (fase, grupo), g in grupos.items():
            if not g["tab"] or not g["jogos"]:
                continue
            conf += 1
            calc = tabela_dos_jogos(g["jogos"], g["pv"] or pv)
            difs = []
            for r in g["tab"]:
                c = calc.get(r["clube"], [0] * 7)
                pub = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]]
                if c[:6] != pub[:6] or c[6] != pub[6]:
                    difs.append(f"{r['clube']} {'/'.join(map(str, pub))} x jogos {'/'.join(map(str, c))}")
            if difs:
                diverg += 1
                detalhes.append(f"{ano}, {grupo or fase}: " + "; ".join(difs))
        n = 0
        for d in jogos:
            n += 1
            pa_l.append(linha_partida(ano, n, d))
        for (fase, grupo), g in grupos.items():
            for r in g["tab"]:
                tp_l.append([ano, fase, grupo, r["pos"], r.get("nome_fonte", r["nome"]), r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                             r["gc"], r["pts"], g["fonte"] if g["fonte"] else "Ultimate NZ Soccer"])
        for r in cl_ed:
            cl_l.append([ano, r["pos"], r["clube"], r.get("j", ""), r.get("v", ""), r.get("e", ""), r.get("d", ""),
                         r.get("gp", ""), r.get("gc", ""), r.get("pts", ""), "",
                         "campeao" if r["pos"] == 1 else ("vice" if r["pos"] == 2 else ""),
                         f"RSSSF (nz{ano % 100})", "campanha no playoff de acesso"])
        fases_ed = []
        for (fase, grupo) in grupos:
            if fase not in [f for f, *_ in fases_ed]:
                fases_ed.append((fase,))
        ordem = 0
        for (fase,) in fases_ed:
            ordem += 1
            ngr = sum(1 for f, gr in grupos if f == fase and gr)
            if fase == F1:
                fa_l.append([ano, ordem, fase, "grupos", ngr, "pontos_corridos",
                             "as ligas regionais em paralelo, abaixo da National Soccer League; o 1º de cada uma é o "
                             "campeão regional" + (" (a Southern League em duas zonas, com decisão entre elas)"
                                                   if any(gr.startswith("Southern League ") for f, gr in grupos) else "")])
            elif fase == F_N83:
                fa_l.append([ano, ordem, fase, "grupos", 2, "pontos_corridos",
                             "os 6 primeiros da classificatória em turno e returno (grupo A, que decide o título); os "
                             "outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B)"])
            elif fase == F_SUL:
                if (F_SUL, "Southern League (playoff)") in grupos:
                    fa_l.append([ano, ordem, fase, "grupos", 1, "pontos_corridos",
                                 "os dois primeiros de cada zona em turno e returno; o 1º é o campeão da Southern League"])
                else:
                    fa_l.append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                                 "os campeões das zonas Norte e Sul; o vencedor no agregado é o campeão da Southern League"])
            else:
                if ano == 1972:
                    fa_l.append([ano, ordem, fase, "mata_mata", "", "ida_volta",
                                 "os campeões regionais da Northern e da Central League; empatado o agregado, jogo-desempate"
                                 " em campo neutro; o vencedor sobe para a NSL e é o campeão da edição"])
                else:
                    fa_l.append([ano, ordem, fase, "liga", "", "pontos_corridos",
                                 "os três campeões regionais" + (" e o último da NSL" if ano >= 1971 else "") +
                                 " em turno e returno; o 1º joga a NSL no ano seguinte e, se vem das ligas regionais, é "
                                 "o campeão da edição"])
        clubes_ed = {d["m"] for d in jogos} | {d["v"] for d in jogos} | \
            {r["clube"] for g in grupos.values() for r in g["tab"]}
        tam = {gr: len(g["tab"]) for (f, gr), g in grupos.items() if f == F1}
        formato = "ligas regionais (" + ", ".join(f"{gr.replace(' League', '')} {k}" for gr, k in tam.items()) + " clubes)"
        if (F_N83, "Northern League A") in grupos:
            formato += " + 2ª fase da Northern League (grupos A e B)"
        if any(f == F_SUL for f, _ in grupos):
            formato += " + " + ("playoff da Southern League (4 clubes)" if (F_SUL, "Southern League (playoff)") in grupos
                                else "final da Southern League (ida e volta)")
        if ano in PLAYOFF:
            n_po = len({x for d in jogos if d["fase"] == F_NAC for x in (d["m"], d["v"])})   # com o último da NSL (1971-1975)
            formato += " + playoff de acesso à NSL" + (" (ida e volta e desempate)" if ano == 1972 else
                                                       f" ({n_po or len(cl_ed)} clubes)")
        if not campeoes_reg.get("Southern"):
            raise AssertionError(("sem campeão da Southern", ano))
        obs = "campeões regionais: " + ", ".join(f"{nome_regiao(r)} {campeoes_reg[r]}" for r in REGIOES)
        if OBS.get(ano):
            obs += "; " + OBS[ano]
        if outros_pv:
            obs += f"; {pv} pontos por vitória, salvo {', '.join(outros_pv)} ({5 - pv})"
        if not camp:
            obs += "; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)"
        ed_l.append([ano, ano, ano, f"Ligas regionais {ano}", len(clubes_ed), pv, 1, 0, formato, camp, vice, "",
                     "Ultimate NZ Soccer + RSSSF" if ano in PLAYOFF else "Ultimate NZ Soccer", obs, ""])
        gols = sum((d["gm"] or 0) + (d["gv"] or 0) for d in jogos)
        esperados = 0
        for (f, gr), g in grupos.items():
            k = len(g["tab"])
            if f == F1 and gr == "Northern League" and ano == 1983:
                esperados += k * (k - 1) // 2
            elif gr == "Northern League B":
                esperados += k * (k - 1) // 2   # os novos (os da classificatória já contam na 1ª fase)
            elif g["jogos"] and k:
                esperados += k * (k - 1)
            elif not k:
                esperados += len(g["jogos"])
        jogos_com_matriz = len(jogos)
        sem_matriz = [gr for (f, gr), g in grupos.items() if g["tab"] and not g["jogos"]]
        co_l.append([ano, jogos_com_matriz, "", conf, diverg, gols, 0,
                     ("tabela sem os jogos: " + ", ".join(sem_matriz) if sem_matriz else "") +
                     (f"; esperados {esperados} nos grupos com jogos" if esperados else "")])
        resumo.append((ano, len(jogos), gols, camp or "-", vice or "-", formato,
                       {nome_regiao(r): campeoes_reg[r] for r in REGIOES}, sem_matriz))
        avisos += detalhes
    L = {"ed": ed_l, "fa": fa_l, "pa": pa_l, "cl": cl_l, "tp": tp_l, "co": co_l}
    hon_n = honra_nova()
    for ano in ANOS_NOVOS:
        nova(ano, L, hon_n, avisos, alinhados, resumo)
    avisos += AVISOS_RSSSF
    # ---- arquivos
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], GOLS)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    corrige_tabela(tp_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(NOMES):
        anos = {k: a for k, a in NOMES[c].items() if a}
        if not anos:
            continue
        cid, reg = cn.cidade_regiao(c)
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(anos.items()))
        clubes_l.append([c, reg, cid, "NZL", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Ligas Regionais da Nova Zelândia", "nome_curto": "Neozelandês 2ª div.", "tipo": "liga",
            "nivel": 2, "pais": "NZL", "pais_nome": "Nova Zelândia", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Neozelandês 2ª divisão", "menu_painel": "Nova Zelândia · 2ª divisão",
            "do_painel": "das ligas regionais da Nova Zelândia", "o_painel": "as ligas regionais da Nova Zelândia",
            "observacao": "2º nível da Nova Zelândia, que nunca teve 2ª divisão nacional: as ligas regionais em paralelo, "
                          "que aqui são os grupos de uma edição por ano: abaixo da National Soccer League (1970-1992) e "
                          "da fase regional da Superclub (1993-1995), a Northern, a Central e a Southern League; ao lado da "
                          "liga nacional de verão (1996-1998, 2004-2020), as ligas regionais de inverno; abaixo da liga "
                          "nacional de inverno (1999-2003), as ligas das federações; de 2021 em diante, as ligas logo "
                          "abaixo das ligas regionais que são a 1ª fase da National League (NRFL Championship, Capital e "
                          "Central Federation League ou Central League 2, Canterbury, Football South e Nelson). O campeão "
                          "da edição é o vencedor do playoff de acesso entre os campeões regionais (1970-1975 e 2000-2002); "
                          "nos outros anos não houve decisão nacional e a edição fica sem campeão, com o campeão de cada "
                          "liga no 1º lugar do grupo. Jogos e tabelas do Ultimate NZ Soccer; os playoffs e as tabelas de "
                          "Canterbury e Nelson (2023-2025), da RSSSF."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    # ---- relatório
    partes = [("Parte 1", 1970, 1992), ("Parte 2", 1993, 2003), ("Parte 3", 2004, 2020), ("Parte 4", 2021, 2026)]

    def _n_clubes(a0: int, a1: int) -> int:
        s = set()
        for r in pa_l:
            if a0 <= int(r[1]) <= a1:
                s.update((r[7], r[8]))
        for r in tp_l:
            if a0 <= int(r[0]) <= a1:
                s.add(r[5])
        return len(s)
    out = ["# Coleta: Ligas Regionais da Nova Zelândia, o 2º nível (`nzl-2`)", "",
           "Gerado por `python coleta/nzl-2/importar.py`. Pacote em `data/coleta/nzl-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1970-2026), {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, "
           f"{len(clubes_l)} clubes.",
           *[f"- {nome} ({a0}-{a1}): {sum(1 for r in resumo if a0 <= r[0] <= a1)} edições, "
             f"{sum(r[1] for r in resumo if a0 <= r[0] <= a1)} jogos, {_n_clubes(a0, a1)} clubes; campeão em "
             f"{', '.join(str(r[0]) for r in resumo if a0 <= r[0] <= a1 and r[3] != '-') or 'nenhuma'}."
             for nome, a0, a1 in partes],
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/nzl-2/importar.py`): as 4 partes.", "",
           "## Fontes", "",
           "- **Ultimate NZ Soccer** (`data/coleta/nzl-2/unzs/`, de Jeremy Ruane): página de cada ano de cada liga regional "
           "(matriz de resultados, tabela e notas) e dos subsites das federações (Capital, Central Football, Mainland, "
           "Football South), as finais da Southern League, o playoff da Northern de 2009 e os quadros de honra.",
           "- **RSSSF** (`data/coleta/nzl-1/rsssf/`): os playoffs de acesso de 1970-1975 e de 2000-2002 (finais de zona e "
           "série de acesso, com data e estádio), as tabelas de Canterbury e Nelson de 2023-2025 e as notas sobre o acesso.",
           "- **Wikipédia** (\"Mainland Premier League\"): só os campeões da Canterbury de 2022 e 2026, na observação.", "",
           "## Edição a edição", "",
           "| Ano | Jogos | Gols | Campeão | Vice | Campeões regionais | Formato |", "|---|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {' / '.join(f'{curto(k)}: {x}' for k, x in cr.items())} | {fm} |"
            for a, n, g, c, v, fm, cr, _ in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            *[f"- {a}: {t}." for a, t in OBS_NOVOS.items()],
            "- 2005-2020: a liga nacional era a de franquias, de verão (nzl-1), sem acesso das ligas regionais; as ligas de "
            "inverno (Northern League, Central League, Mainland e Football South Premier League) ficam aqui como o 2º nível, "
            "sem campeão.",
            "- Jogos com nota de rodapé (jogador irregular: os pontos foram para o adversário; a matriz às vezes traz o "
            "placar de campo, às vezes o dado): o placar da matriz, com a nota na observação; a tabela publicada tem os "
            "pontos da decisão.",
            "- Times reserva: o clube da 1ª divisão no mesmo inverno tem o time B à parte (1970-1995, 1999-2003, "
            "2021-2026); em 1996-1998 e 2004-2020 a liga nacional era de verão e não há time B (ver "
            "`coleta/nzl-2/clubes_nzl2.py`).",
            "- Times com nomes diferentes na matriz e na tabela (vale o da tabela):",
            *[f"  - {x}" for x in alinhados or ["nenhum"]],
            "- \"Courier Rangers\" (Northern League, Auckland) fica separado do Christchurch Rangers (Southern League).",
            "- \"FC Nelson\" (Nelson Premiership) fica separado do Nelson Suburbs (a nzl-copa junta os dois).", "",
            "## Tabelas sem os jogos (só a tabela publicada)", "",
            *[f"- {a}: {', '.join(sm)}" for a, *_, sm in resumo if sm], "",
            "## Conferência (tabela publicada x tabela dos jogos; quadro de honra)", "",
            *([f"- {x}" for x in avisos] or ["- tudo confere"]), "",
            "## O que não deu para coletar", "",
            "- Datas, rodadas, autores dos gols e público (a matriz só tem o placar; os autores só nos playoffs de 2000-2002, da "
            "RSSSF, 13 jogos no gols.csv e 3 só no texto); os jogos das tabelas sem matriz; o "
            "playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte); o playoff da Southern League de 1972 (que é "
            "da Div Two).",
            "- Partes 2 a 4: a Canterbury Premier League e a Nelson Premiership de 2022 e 2026 (sem tabela nem jogos na "
            "fonte); os jogos de Canterbury e Nelson de 2023-2025 (só a tabela da RSSSF); a South Island Football "
            "Championship (2008-2017, decisão entre os campeões da Mainland e da Football South: página não baixada); os "
            "playoffs de acesso e rebaixamento entre as divisões (só na observação, de 2023 a 2025); o quadrangular de 2004 "
            "por vagas na Central League de 2005; a Southern League de 2021 (fase regional da liga nacional).", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r[:5], r[6])
    print("avisos:", len(avisos))
    for x in avisos:
        print(" ", x)
    print("alinhados:", alinhados)


if __name__ == "__main__":
    main()
