"""Monta o pacote do Campeonato Maldívio (mdv-1) em data/coleta/mdv-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga, a Dhivehi League de 2000 a 2014 e a
  Dhivehi Premier League de 2015 a 2025/26, as 24 edições da lista de campeões da RSSSF e da Wikipédia; 2024 e 2025 sem
  campeonato, a briga entre a FAM e os clubes; fora o National Championship / President's Cup, a Malé League, os
  torneios dos atóis, a 2ª divisão, a repescagem e a 2026/27, em andamento). Campeão: a lista da RSSSF (campeoes.py).
  De 2000 a 2008 a liga era a fase classificatória do playoff nacional: o campeão da edição é o da liga, e o vencedor do
  playoff nacional vai na observação (decisão do Guilherme de 23/12/2026; o playoff entra com a President's Cup).
- Fases (edicoes.FASES): tabela única, ou a primeira fase e a segunda fase entre os primeiros com os pontos levados
  (2002 a 2008, a "Second Stage"; 2011 a 2014 e 2019/20, o "Championship Playoff"; decisão do Guilherme: entram como
  fases da edição). 2000 com os 22 jogos conhecidos da RSSSF e a tabela dela, montada com eles (decisão do Guilherme:
  a nota de dados incompletos).
- Jogos: da RSSSF (as rodadas, com a data); 2025/26 (a RSSSF só tem a tabela de confrontos) pelo ogol, com a data e a
  hora, conferidos com a tabela de confrontos da RSSSF. Autores: da RSSSF (2001 a 2004, 2007 a 2009) e das caixas de
  jogo da Wikipédia (2015, 2017, 2023 e 2025/26; as caixas de 2016, 2018 e 2019/20 não têm os autores), com os cartões
  das caixas. 2015: as datas das rodadas 3 a 6 pelas caixas (explicacoes.DATA_CAIXA).
- Classificação: a tabela final da RSSSF; nas de duas fases, a tabela da segunda fase (que soma as duas) e, depois, os
  outros clubes pela tabela da primeira.
- Conferência: a tabela calculada dos jogos contra a da RSSSF (de cada fase); a tabela da RSSSF contra a da Wikipédia;
  RSSSF x ogol nos placares; os placares que ficam contra a matriz de resultados e as caixas de jogo da Wikipédia.
- Rebaixamento (conferência de 30/12/2026): além do "Relegated" da tabela, os que caíram na repescagem ou por nota da
  página (explicacoes.REBAIXADO).
- Artilheiros (D-75 e D-253, 30/12/2026): a soma dos gols com autor (com 95% ou mais dos gols) só fica onde outra fonte
  confirma o nome (explicacoes.ARTILHEIRO_CONFERE); as outras saem, com a nota (ARTILHEIRO_FORA).
- Revisão de 02/01/2027: o TC Sports Club x Club Eagles de 30/11/2018 em 4-4 (D-315; explicacoes.PLACAR_CORRIGE), com
  a tabela da RSSSF corrigida na classificação (TABELA_CORRIGE: vice Maziya, Club Eagles 3º; a tabela publicada fica
  como a RSSSF dá; MDV1-001); o artilheiro de 2025/26 com o transfermarkt (ARTILHEIRO_SO, MDV1-002); o mando de 9 jogos
  de 2023 pelo ogol e pelo Soccerway (MANDO_TROCA, MDV1-003); as grafias do mesmo jogador (GRAFIA_AUTOR) e a cidade de
  época do Thoddoo FC (CIDADE_EPOCA), regras comuns (d) e (g).

Uso: python coleta/mdv-1/importar.py [temporada ...]   (ex.: 2003 2019/20)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
from campeoes import lista, nacional  # noqa: E402
from clubes_mdv import CLUBES, PAISES  # noqa: E402
from explicacoes import (ARTILHEIRO_CONFERE, ARTILHEIRO_FORA, ARTILHEIRO_SO, CIDADE_EPOCA, DATA_CAIXA, GRAFIA_AUTOR, JOGO_CORRIGE, MANDO_TROCA,  # noqa: E402
                         PLACAR_CORRIGE, PUNICAO, REBAIXADO, TABELA_CORRIGE, TABELA_RSSSF, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mdv-1"
PACOTE = DADOS / "pacote"
# as edições em que a base dos jogos é o ogol (a RSSSF só tem a tabela de confrontos, sem a data)
JOGOS_OGOL = {"2025/26"}
# edições com os jogos conhecidos só em parte (a tabela da RSSSF montada com eles)
PARCIAIS = {"2000"}
TEXTO_TEMPORADA = {
    "2000": "dados incompletos: a RSSSF só tem os 22 jogos conhecidos da \"First Division\" (de 06/08 a 12/11/2000; um 23º, "
            "Victory x Hurriyya de 18/08, sem o placar) e a tabela montada com eles (\"Table (based on known results)\"), "
            "com o Victory como campeão do \"50th National Football Tournament\" (a tabela fecha com os 22 jogos); a "
            "primeira edição da Dhivehi League na lista de campeões da RSSSF e da Wikipédia",
    "2001": "a Dhivehi League em turno único entre os 4 primeiros da Malé League e os 2 finalistas do torneio dos atóis "
            "(Haspress Club e Veymandoo ZJ), como \"playoff for national championship\": os 2 primeiros foram à final "
            "nacional",
    "2005": "a primeira fase com os 6 primeiros da Malé League e os 2 finalistas do torneio dos atóis; a segunda fase com "
            "os 6 primeiros, com os números da primeira (\"teams keep records of first stage; winners are Dhivehi League "
            "Champion\")",
    "2009": "a liga passou a valer como o campeonato nacional (RSSSF: \"since 2009 apparently considered the national "
            "championship\"); a Malé League deixou de ser a classificatória",
    "2015": "a primeira Dhivehi Premier League (a Dhivehi League com outro nome, no mesmo formato); sem o playoff do título "
            "(\"this year no championship playoff between the top-6 is held\")",
    "2017": "entre os 4 primeiros da Malé League e os 4 semifinalistas da Minivan Championship (os times das ilhas de "
            "fora de Malé, com o código do atol: \"GDH. Thinadhoo\")",
    "2018": "entre os 6 primeiros da Malé League e os 4 da Minivan Championship; depois do turno (9 rodadas), só os 8 "
            "primeiros seguiram (\"only top-8 entered second stage\"), e o B. Fehendhoo e o TH. Thimarafushi, sem posição "
            "na tabela da RSSSF, ficam nos dois últimos lugares, com os 9 jogos; a tabela da RSSSF soma as duas partes",
    "2019/20": "o New Radiant, suspenso pela FAM (salários e multas atrasados), não jogou; o Victory Sports Club foi excluído "
               "depois de vários W.O. e os jogos que faltavam foram dados 2-0 aos adversários (\"all remaining matches "
               "were awarded 0-2 losses against them\"), e ele fica em último, sem posição na tabela da RSSSF; a primeira "
               "fase de junho a dezembro de 2019 (dois jogos adiados para janeiro de 2020) e o playoff do título de "
               "janeiro a março de 2020",
    "2020/21": "o terceiro turno foi cancelado pela FAM em 30/05/2021 (a covid-19) e a tabela depois da 14ª rodada ficou "
               "como a final (\"declaring the standings after round 14 final\")",
    "2023": "o Club Valencia desistiu depois da 9ª rodada e o Club Green Streets depois da 10ª: os jogos que faltavam foram "
            "dados 2-0 aos adversários (os 8 sem data, \"not played\"); depois de 2023 a liga parou dois anos (2024 e 2025, "
            "a briga entre a FAM e os clubes)",
    "2025/26": "a primeira desde 2023, de 18/09/2025 a 06/02/2026; o New Radiant voltou no lugar do Super United Sports, "
               "que faliu (RSSSF: \"New Radiant SC replaced Super United Sports, who went bankrupt\")",
}


def tabela(jogos: list[dict], pv: int = 3) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0,
                             "pontos": 0})
    for j in jogos:
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def _pub(x: dict) -> dict:
    return {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"]}


def _confere(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int) -> None:
    calc = tabela(js, pv)
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = _pub(x)
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def _por_par(js: list[dict]) -> float:
    """Jogos por par de clubes (1 = turno único, 2 = turno e returno)."""
    n = len({c for j in js for c in (j["mandante"], j["visitante"])})
    return len(js) / (n * (n - 1) / 2) if n > 1 else 0


def _turnos(x: float) -> str:
    return {1: "turno único", 2: "turno e returno", 3: "três turnos"}.get(round(x), f"{x:.1f} jogos por par")


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": 0, "n_conf": 0, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    if tp in ARTILHEIRO_FORA:
        r["obs"].append(ARTILHEIRO_FORA[tp])
    if tp in ARTILHEIRO_SO:
        r["obs"].append("artilheiro: " + ARTILHEIRO_CONFERE[tp])
    fid = F.ler_rsssf.ARQUIVO[tp][:-5]
    lidas = [(f, F.rsssf_fase(tp, f, tr)) for f, tr in F.trechos(tp)]
    finais = [(f, x["tabelas"][-1]) for f, x in lidas]
    pv = pontos_vitoria(finais[0][1])
    r["pv"] = pv
    # a tabela publicada fica como a RSSSF dá; a classificação e a conferência com os números do placar corrigido
    # (explicacoes.TABELA_CORRIGE), na ordem de novo pelos pontos, saldo e gols pró
    finais_pub = finais
    if tp in TABELA_CORRIGE:
        novas = []
        for f, tab in finais:
            t2 = [dict(x, **TABELA_CORRIGE[tp].get(x["clube"], {})) for x in tab]
            com = sorted((x for x in t2 if x["pos"] is not None),
                         key=lambda x: (-x["pontos"], -(x["gp"] - x["gc"]), -x["gp"]))
            t2 = [dict(x, pos=i) for i, x in enumerate(com, 1)] + [x for x in t2 if x["pos"] is None]
            novas.append((f, t2))
        finais = novas
    for f, x in lidas:
        r["jogos"] += x["jogos"]
    for j in r["jogos"]:   # placar e mando da lista da RSSSF corrigidos com a prova (explicacoes.py)
        c = PLACAR_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            j["obs"].append(f"placar corrigido ({j['gm']}-{j['gv']} na lista da RSSSF): " + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): {c['gm']}-{c['gv']}; " + c["motivo"])
            j.update(gm=c["gm"], gv=c["gv"])
        m = MANDO_TROCA.get((tp, j["data"], j["mandante"], j["visitante"]))
        if m:
            j["obs"].append(f"{m} (RSSSF: {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']})")
            j.update(mandante=j["visitante"], visitante=j["mandante"], gm=j["gv"], gv=j["gm"])
    if any(k[0] == tp for k in MANDO_TROCA):
        r["obs"].append(f"{sum(k[0] == tp for k in MANDO_TROCA)} jogos com o mando do ogol e do Soccerway (a RSSSF dá o "
                        "outro clube como mandante; todos os jogos no Estádio Nacional de Malé)")
    og = F.ogol(tp)
    for j in og:   # correções com prova (explicacoes.JOGO_CORRIGE)
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            j["obs"].append("corrigido: " + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}) no ogol: corrigido ({c['motivo']})")
            j.update({k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data", "awd")})
    if tp in JOGOS_OGOL:   # a RSSSF só tem a tabela de confrontos: os jogos do ogol, conferidos com ela
        # todos os jogos no Estádio Nacional, e o mandante de cada jogo é só uma designação: há pares com o mesmo
        # mandante nos dois jogos (no ogol e nas caixas da Wikipédia), e a tabela de confrontos põe o 2º jogo na casa
        # trocada; a conferência é pelo par sem o mando (os dois placares do par, do ponto de vista do mesmo clube)
        cruz = lidas[0][1]["cruzada"]
        base = [dict(j, fase=lidas[0][0]["fase"]) for j in og]

        def sem_mando(js: list[dict]) -> dict:
            d = defaultdict(list)
            for j in js:
                a, b = sorted((j["mandante"], j["visitante"]))
                d[(a, b)].append((j["gm"], j["gv"]) if j["mandante"] == a else (j["gv"], j["gm"]))
            return {k: sorted(v) for k, v in d.items()}
        so, sc = sem_mando(base), sem_mando(cruz)
        ok = dif = 0
        for k in sorted(set(so) | set(sc)):
            a, b = so.get(k, []), sc.get(k, [])
            iguais = sum(min(a.count(x), b.count(x)) for x in set(a))
            ok += iguais
            if iguais < max(len(a), len(b)):
                dif += max(len(a), len(b)) - iguais
                r["difs"].append(f"{k[0]} x {k[1]}: ogol {a}, RSSSF {b} (os placares do ponto de vista do {k[0]})")
        r["conf"]["tabela de confrontos da RSSSF (pelo par)"] = (ok, dif)
        r["jogos"], r["fonte_jogos"] = base, "ogol"
        r["obs"].append("jogos pelo ogol, com a data e a hora (a RSSSF só tem a tabela de confrontos, sem as datas), "
                        "conferidos com a tabela de confrontos da RSSSF pelo par de clubes (todos os jogos no Estádio "
                        "Nacional: o mandante é só a designação, e há pares com o mesmo mandante nos dois jogos)")
    elif og:   # o ogol confere os placares
        outro = casar(r["jogos"], og)
        ok = dif = 0
        for j in r["jogos"]:
            x = outro.get(id(j))
            if x and not j["awd"]:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    # conferência de cada fase: a tabela calculada dos jogos contra a da RSSSF
    primeira = finais[0][1]
    jogos_1 = {x["clube"]: x["jogos"] for x in primeira}
    for k, (f, tab) in enumerate(finais):
        js_fase = [j for j in r["jogos"] if j["fase"] == f["fase"]]
        if f["tipo"] == "acumulada":
            esp = sum(x["jogos"] - jogos_1.get(x["clube"], 0) for x in tab) // 2
            clubes_t = {x["clube"] for x in tab}
            js = [j for j in r["jogos"] if j["fase"] == finais[0][0]["fase"] and {j["mandante"], j["visitante"]} & clubes_t] + js_fase
            calc_js = js
        else:
            esp = sum(x["jogos"] for x in tab) // 2
            calc_js = js_fase
        r["esperados"] += esp
        r["n_conf"] += min(len(js_fase), esp)
        if len(js_fase) != esp:
            r["difs"].append(f"{f['fase']}: {len(js_fase)} jogos para {esp} esperados")
        if f["tipo"] == "acumulada":   # só os clubes da tabela (os da primeira fase que não passaram ficam de fora)
            calc = tabela(calc_js, pv)
            for x in tab:
                cc = calc.get(x["clube"], {})
                pub = _pub(x)
                if any(cc.get(kk) != v for kk, v in pub.items()):
                    r["difs"].append(f"tabela, {f['fase']}, {x['clube']}: RSSSF {pub}, jogos { {kk: cc.get(kk) for kk in pub} }")
        else:
            _confere(r, f["fase"], tab, calc_js, pv)
        for x in finais_pub[k][1]:
            r["pub"].append({"fase": f["fase"], "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                             "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['fase']})"})
    conferir_wiki(tp, finais, r)
    # placares x a matriz de resultados da Wikipédia, pelo par de clubes: nas Maldivas a matriz é por turno ("Round 1 ╲
    # Round 2": em cima o 1º turno, embaixo o 2º) e não por mando (todos os jogos no Estádio Nacional, e o mandante é só
    # a designação); cada casa da matriz casa com um jogo do par com o mesmo placar do ponto de vista do clube da linha
    wr = F.wiki_resultados(tp)
    if wr:
        ok = dif = 0
        livres = defaultdict(list)
        for j in r["jogos"]:
            if j["gm"] is not None:
                livres[frozenset((j["mandante"], j["visitante"]))].append(j)
        for a, b, *w in wr:
            w = tuple(w)
            js = livres.get(frozenset((a, b)), [])
            par = next((j for j in js if (j["gm"], j["gv"]) == (w if j["mandante"] == a else w[::-1])), None)
            if par is not None:
                ok += 1
                js.remove(par)
            elif js:
                dif += 1
                r["difs"].append(f"{a} x {b}: matriz da Wikipédia {w[0]}-{w[1]}, sem jogo do par com esse placar (jogos: "
                                 + ", ".join(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" for j in js) + ")")
        r["conf"]["matriz da Wikipédia (pelo par)"] = (ok, dif)
    # autores (RSSSF) e as caixas de jogo da Wikipédia
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    caixas_wiki(tp, r["jogos"], r)
    n_graf = 0
    for j in r["jogos"]:   # duas grafias do mesmo jogador (explicacoes.GRAFIA_AUTOR; regra comum (d))
        for g in j["gols"]:
            x = GRAFIA_AUTOR.get((tp, g["clube"], g["jogador"]))
            if x:
                g["jogador"] = x[0]
                n_graf += 1
    if n_graf:
        r["obs"].append(f"{n_graf} gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube "
                        "(letra trocada, espaço ou apóstrofo)")
    r["clf"] = classificacao(tp, of, finais, pv, r)
    r["n"] = len(r["clf"])
    r["fases"] = [(f["fase"], "liga", "pontos_corridos", "") for f, _ in finais]
    r["formato"] = formato(tp, finais, r)
    if tp in PARCIAIS:
        r["esperados"] = None   # a tabela foi montada com os jogos conhecidos: não há o número de jogos da liga
    return r


def conferir_wiki(tp: str, finais: list[tuple[dict, list[dict]]], r: dict) -> None:
    """Tabelas da RSSSF x tabelas da Wikipédia. O artigo da temporada tem várias tabelas (a do 1º turno, a do 2º, a
    final, a do playoff do título); cada tabela da RSSSF (a final de cada fase e, nas de duas fases, a classificação que
    junta as duas) é conferida com a tabela da Wikipédia dos mesmos clubes e do mesmo número de jogos de cada um; a que
    não tem par fica sem conferir."""
    wts = F.wiki_tabelas(tp)
    if not wts:
        return
    cands = [(f["fase"], tab) for f, tab in finais]
    if len(finais) == 2:   # a classificação: a segunda fase e os outros da primeira
        no2 = {x["clube"] for x in finais[1][1]}
        cands.append(("classificação", finais[1][1] + [x for x in finais[0][1] if x["clube"] not in no2]))
    iguais = difs_w = 0
    for rot, tab in cands:
        jogos_t = {x["clube"]: x["jogos"] for x in tab}
        wt = next((w for w in wts if {x["clube"]: x["jogos"] for x in w} == jogos_t), None)
        if not wt:
            continue
        wd = {x["clube"]: x for x in wt}
        for x in tab:
            w = wd[x["clube"]]
            if (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                difs_w += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia, {rot}, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} "
                                 f"{x['gp']}-{x['gc']} x {w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
            else:
                iguais += 1
    if iguais or difs_w:
        r["conf"]["tabela da Wikipédia"] = (iguais, difs_w)


def caixas_wiki(tp: str, jogos: list[dict], r: dict) -> None:
    """Os autores dos gols, os cartões, o público e o estádio das caixas de jogo da Wikipédia nos jogos que ficam: o jogo
    casado pelo par de clubes e pela data mais perto (até 3 dias; o jogo sem data, pelo par), com o mesmo placar. Os gols
    só entram quando a caixa tem o autor de todos os gols do jogo e a RSSSF não tem os autores."""
    cx = F.wiki_caixas(tp)
    if not cx:
        return
    alvo = [j for j in jogos if j["gm"] is not None and not j["awd"]]
    # o mandante é só a designação (todos os jogos no Estádio Nacional): a caixa com o mando trocado vale, com os lados
    # trocados (os gols e os cartões de cada clube)
    trocar = lambda x: dict(x, mandante=x["visitante"], visitante=x["mandante"], gm=x["gv"], gv=x["gm"], gols1=x["gols2"],
                            gols2=x["gols1"], cartoes1=x["cartoes2"], cartoes2=x["cartoes1"], trocada=True)
    if tp in DATA_CAIXA:   # as rodadas com a data da RSSSF errada: a data da caixa do mesmo par e do mesmo placar
        de, ate, motivo = DATA_CAIXA[tp]
        for j in alvo:
            if j["rodada"] is None or not de <= j["rodada"] <= ate:
                continue
            cands = [x for x in cx if x["data"] and {x["mandante"], x["visitante"]} == {j["mandante"], j["visitante"]}
                     and (x["gm"], x["gv"]) == ((j["gm"], j["gv"]) if x["mandante"] == j["mandante"] else (j["gv"], j["gm"]))]
            if cands and j["data"]:
                x = min(cands, key=lambda x: abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days))
                if x["data"] != j["data"]:
                    j["obs"].append(f"data da caixa de jogo da Wikipédia (a RSSSF dá {j['data']}; {motivo})")
                    j["data"] = x["data"]
        r["obs"].append(f"rodadas {de} a {ate}: a data das caixas de jogo da Wikipédia ({motivo})")
    pares = {(j["mandante"], j["visitante"]) for j in alvo}
    cx = [x if (x["mandante"], x["visitante"]) in pares or (x["visitante"], x["mandante"]) not in pares else trocar(x)
          for x in cx]
    idx = casar(alvo, cx)
    sobra = [x for x in cx if id(x) not in {id(v) for v in idx.values()}]
    for j in alvo:   # o par que joga duas vezes com o mesmo mandante numa fonte e não na outra
        if id(j) not in idx and j["data"]:
            x = next((x for x in sobra if {x["mandante"], x["visitante"]} == {j["mandante"], j["visitante"]} and x["data"]
                      and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= 3), None)
            if x is not None:
                sobra.remove(x)
                idx[id(j)] = x if x["mandante"] == j["mandante"] else trocar(x)
    n_gols = n_jogos = n_cart = dif = iguais = 0
    for j in alvo:
        x = idx.get(id(j))
        if not x:
            continue
        if j["data"] and (not x["data"] or abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3):
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (caixa da Wikipédia "
                             f"{x['gm']}-{x['gv']})")
            continue
        iguais += 1
        j["publico"] = j.get("publico") or x["publico"]
        if not j["data"] and x["data"]:
            j["data"] = x["data"]
            j["obs"].append("data da caixa de jogo da Wikipédia")
        if not j["gols"] and x["gols1"] is not None and x["gols2"] is not None and \
                (len(x["gols1"]), len(x["gols2"])) == (j["gm"], j["gv"]) and (j["gm"] or j["gv"]):
            j["gols"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia"}
                         for c, lado in ((j["mandante"], x["gols1"]), (j["visitante"], x["gols2"]))
                         for nome, mi, ac, tipo in lado]
            for g in j["gols"]:   # "93" vira 90 + 3
                if g["acrescimo"] is None and g["minuto"] is not None and g["minuto"] > 90:
                    g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
            j.pop("gols_texto", None)
            n_gols += len(j["gols"])
            n_jogos += 1
        if x["cartoes1"] or x["cartoes2"]:
            j["cartoes"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "cor": cor, "fonte": "Wikipédia"}
                            for c, lado in ((j["mandante"], x["cartoes1"]), (j["visitante"], x["cartoes2"]))
                            for nome, mi, ac, cor in lado]
            n_cart += len(j["cartoes"])
    r["conf"]["caixas da Wikipédia"] = (iguais, dif)
    if n_gols:
        r["obs"].append(f"autores dos gols de {n_jogos} jogo(s) pelas caixas de jogo da Wikipédia ({n_gols} gols)")
    if n_cart:
        r["obs"].append(f"{n_cart} cartões pelas caixas de jogo da Wikipédia")


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem o pênalti perdido ou outra nota
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90 and not j["prorrogacao"]:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, finais: list[tuple[dict, list[dict]]], pv: int | None, r: dict) -> list[dict]:
    """A tabela final da RSSSF; nas de duas fases, a da segunda fase e, depois, os outros pela da primeira."""
    camp = of["campeao"]
    linhas: list[tuple[str, dict]] = []
    if len(finais) == 2:
        f2, t2 = finais[1]
        no2 = {x["clube"] for x in t2}
        linhas = [(f2["fase"], x) for x in t2] + [(finais[0][0]["fase"], x) for x in finais[0][1] if x["clube"] not in no2]
    else:
        linhas = [(finais[0][0]["fase"], x) for x in finais[0][1]]
    clf = []
    for i, (fase, x) in enumerate(linhas, 1):
        ajuste = ""
        obs = ""
        if pv and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]), "punição ou bônus")
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF ({motivo})")
            obs = f"{ajuste:+d} ponto(s): {motivo}"
        if x["pos"] is None:
            obs = "; ".join(o for o in (obs, "sem posição na tabela da RSSSF (excluído ou fora da segunda parte)") if o)
        if len(finais) == 2 and fase == finais[0][0]["fase"]:
            obs = "; ".join(o for o in (obs, "não passou da primeira fase (os números da primeira fase)") if o)
        nota = x.get("obs_bruta") or ""
        caiu = re.search(r"(?i)\brelegated\b", nota)
        if (tp, x["clube"]) in REBAIXADO:   # a queda na repescagem ou numa nota (conferência de 30/12/2026)
            caiu = True
            obs = "; ".join(o for o in (obs, REBAIXADO[(tp, x["clube"])]) if o)
        for de, ate, cid, prova in CIDADE_EPOCA.get(x["clube"], []):   # D-29 a
            if de <= int(tp[:4]) <= ate:
                obs = "; ".join(o for o in (obs, f"cidade do clube nesta temporada: {cid} ({prova})") if o)
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF" + (f" ({fase}; a tabela da segunda fase soma as duas)" if len(finais) == 2 and fase != finais[0][0]["fase"] else
                                        f" ({fase})" if len(finais) == 2 else ""),
                    "observacao": obs})
    if camp and clf and clf[0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela ({clf[0]['clube']})")
    return clf


def formato(tp: str, finais: list[tuple[dict, list[dict]]], r: dict) -> str:
    f1, t1 = finais[0]
    js1 = [j for j in r["jogos"] if j["fase"] == f1["fase"]]
    if len(finais) == 1:
        s = f"pontos corridos, {len(t1)} clubes"
        if tp in PARCIAIS:
            return s + f" (só os {len(js1)} jogos conhecidos)"
        if tp == "2018":
            return s + " (turno único de 10 clubes e, depois, os 8 primeiros em mais um turno, com os números do primeiro)"
        return s + f", {_turnos(_por_par(js1))}"
    f2, t2 = finais[1]
    js2 = [j for j in r["jogos"] if j["fase"] == f2["fase"]]
    return (f"primeira fase em {_turnos(_por_par(js1))} ({len(t1)} clubes) e {f2['fase'].lower()} em "
            f"{_turnos(_por_par(js2))} entre os {len(t2)} primeiros, com os pontos e os números da primeira")


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # Dhivehi League (2000 a 2014; com patrocinador: Dhiraagu, Wataniya) e Dhivehi Premier League (2015 em diante)
    return f"{'Dhivehi Premier League' if int(tp[:4]) >= 2015 else 'Dhivehi League'} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        tp = r["tp"]
        nac = nacional(tp) if int(tp[:4]) <= 2008 else None
        if nac:
            venc, placar, vice_n = nac
            r["obs"].append(f"campeão nacional do ano (o playoff nacional, fora do pacote): {venc}"
                            + (f", {placar.strip()} na final contra o {vice_n}" if vice_n else "")
                            + (" (o mesmo campeão da liga)" if venc == r["of"]["campeao"] else ""))
    ed_l, fa_l, pa_l, go_l, ca_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        vice = VICE.get(tp, (None,))[0] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else "")
        fontes_ = ["lista de campeões (RSSSF)", f"jogos: {r['fonte_jogos']}", "tabela: RSSSF"]
        if any(g["fonte"] == "Wikipédia" for j in r["jogos"] for g in j["gols"]):
            fontes_.append("autores: " + ("RSSSF e " if any(g["fonte"] == "RSSSF" for j in r["jogos"] for g in j["gols"]) else "")
                           + "caixas de jogo da Wikipédia")
        elif any(j["gols"] for j in r["jogos"]):
            fontes_.append("autores: RSSSF")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"], "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"], "vice": vice, "co_campeao": "", "fontes": "; ".join(fontes_),
                     "observacao": "; ".join(r["obs"])})
        usados |= {c for c in (of["campeao"], vice) if c}
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" + (" (com os pontos da primeira fase)" if o > 1 else "")})
        ordem_fase = {f: k for k, (f, *_) in enumerate(r["fases"])}
        gols_ed = autores_ed = 0
        # a ordem do dia pela hora crua do ogol (hora_ogol): a hora que sai (fontes._hora) não muda a ordem nem os ids
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["data"] or "9999", j.get("rodada") or 0,
                                                   j.get("hora_ogol") or j.get("hora") or ""))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            esp = ""
            if j["awd"]:
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo quando foi "
                                                                    "abandonado" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data"], "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": esp, "estadio": None, "cidade": "",
                         "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0) if not j["awd"] else 0
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for c in j["cartoes"]:
                ca_l.append(dict(c, partida_id=pid))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        if gols_ed and autores_ed >= 0.95 * gols_ed and tp in ARTILHEIRO_CONFERE:   # D-75 e D-253
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo and (tp not in ARTILHEIRO_SO or p_ in ARTILHEIRO_SO[tp]):
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); " + ARTILHEIRO_CONFERE[tp]})
        esp_tot = r["esperados"]
        conferida = bool(r["pub"]) and bool(esp_tot) and r["n_conf"] >= esp_tot
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": esp_tot or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    temporadas = {r["tp"] for r in res}
    for e in F.edicoes_ogol():
        if e["temporada"] not in temporadas or not e.get("jogos"):
            continue
        tp = e["temporada"]
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c = F.clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm, int(tp[:4])))
    for r in res:   # os nomes da lista de campeões
        of = r["of"]
        nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s+", " ", of["nome_lista"]), int(r["tp"][:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "mdv-1", "nome": "Campeonato Maldívio", "nome_curto": "Maldívio", "tipo": "liga", "nivel": 1,
        "pais": "MDV", "pais_nome": "Maldivas", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Maldívio",
        "menu_painel": "Maldivas · 1ª divisão", "do_painel": "do Campeonato Maldívio", "o_painel": "o Campeonato Maldívio",
        "observacao": "liga nacional desde 2000: Dhivehi League (2000-2014; até 2008 a fase classificatória do playoff "
                      "nacional, o National Championship / President's Cup) e Dhivehi Premier League (desde 2015); 2024 e "
                      "2025 sem campeonato; o National Championship (1946-2005) e a President's Cup não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    paises_usados = sorted({CLUBES[c][2] for c in usados})
    escrever("paises", ["codigo", "nome", "confederacao"],
             [{"codigo": p, "nome": PAISES[p][0], "confederacao": PAISES[p][1]} for p in paises_usados])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(ca_l)} cartões, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:3])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
