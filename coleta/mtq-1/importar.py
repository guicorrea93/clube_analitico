"""Junta as fontes da 1ª divisão de Martinica e grava o pacote em data/coleta/mtq-1/pacote/ e o relatório em
docs/coleta/mtq-1.md.

Fonte: RSSSF (lista de campeões martinchamp.html; martinpre61.html com os anos de 1919 a 1977/78; uma página por temporada,
martinAA.html, de 1978/79 a 2008/09; martinguad97.html, a liga das Antilhas de 1996/97; e as seções de Martinica das páginas
das Antilhas Francesas, frantAAAA.html, de 2009/10 em diante: jogos, autores dos gols e tabelas). Copiado de
coleta/aru-1/importar.py em 23/12/2026 (a ESPN não cobre a liga).

Uso: python coleta/mtq-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import outras_fontes  # noqa: E402
from clubes_mtq import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import (CORRIGE, EXPLICACOES, EXTRAS, MANDO_OGOL, NAO_REBAIXADOS, PLACAR_OGOL,  # noqa: E402
                         REBAIXADOS_OUTRAS_FONTES, TABELAS_FORA)
from ler_rsssf import VICES_PAGINA, campeoes  # noqa: E402
import classificacao_comum  # noqa: E402
import rsssf_concacaf  # noqa: E402
import nomes_ogol  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Segunda fase": 1, "Fase final": 3,
              "Quartas de final": 3, "Semifinal": 4, "Final": 6, "Desempate do título": 6, "Final dos grupos": 4, "Repescagem": 1,
              "Finalíssima": 7, "Triangulares": 4, "Disputa do 3º lugar": 4,
              "Disputa do 5º ao 8º lugar": 3,
              "Desempate do 2º lugar": 3}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
# edições com parte dos jogos em que a classificação vai pela fase alcançada (como na lca-1): as finais Ville x Commune (e
# o triangular de 1927), os playoffs dos campeões dos grupos (1942, 1943, 1946 a 1950/51, 1970/71) e as finais dos grupos
# (1976/77 a 1979/80), a fase final de 2020/21 e o mata-mata de 2021/22
ORDEM_POR_FASE: set[str] = set(EXTRAS) | {"1946", "1947", "1948", "1949", "1949/50", "1950/51", "1970/71", "1976/77",
                                          "1977/78", "1978/79", "1979/80", "2020/21", "2021/22"}
# playoffs de pontos corridos sem tabela na página (o triangular de 1927, os playoffs dos campeões dos grupos de 1946 a
# 1950/51): a ordem dentro da fase sai dos pontos dos jogos dela
PONTOS_DA_FASE = {"1927", "1946", "1947", "1948", "1949", "1949/50", "1950/51"}
# tabela da classificação escolhida à mão (página:linha), como na vin-1
TABELA_CLASSIFICACAO: dict[str, str] = {}
# ordem final pelas tabelas da página, uma depois da outra (página:linha), depois da D-02 (que acerta os números com todos
# os jogos): 2022/23, a Poule Haute (1º ao 6º) e a Poule Basse (7º ao 16º), que leva os pontos dos jogos entre eles da 1ª fase
ORDEM_TABELAS: dict[str, list[str]] = {"2022/23": ["frant2023:1316", "frant2023:1435"]}
# edições só com as tabelas (ou com parte dos jogos) em que a tabela da classificação tem só os de cima (a fase final): os
# outros clubes entram depois, pelos pontos das tabelas das fases anteriores (página:linha)
COMPLETA_COM: dict[str, list[str]] = {}
# artilheiro da página ("Topscorer:"; só o 1º, com os empatados), só com duas fontes que se conferem (D-75): a RSSSF e a
# Wikipédia fr (infobox "meilleur buteur" da página da temporada). O de 1991/92 (Eric Jean Luis, Aiglon, 16, martin92) é só
# da RSSSF (as páginas de temporada da Wikipédia começam em 2000/01) e saiu até uma 2ª fonte (revisão de 24/12, MTQ1-007)
TOPS: dict[str, list] = {
    "2005/06": [("Patrick Louis", "Samaritaine", 25)],
    "2007/08": [("Patrick Louis", "Samaritaine", 18)],
    "2008/09": [("Patrick Louis", "Samaritaine", 19), ("Léonel Palméro", "Club Franciscain", 19)],
    "2021/22": [("Kevin Parsemain", "Golden Lion", 19)],
}
_WFR = " + Wikipédia fr (Championnat de la Martinique de football {}, \"meilleur buteur\")"
TOPS_FONTE: dict[str, str] = {"2005/06": "RSSSF (martin06, \"Topscorer\")" + _WFR.format("2005-2006"),
                              "2007/08": "RSSSF (martin08, \"Topcorer\")" + _WFR.format("2007-2008"),
                              "2008/09": "RSSSF (martin09, \"Topscorers\")" + _WFR.format("2008-2009"),
                              "2021/22": "RSSSF (frant2022, \"Topscorers\")" + _WFR.format("2021-2022")}
# 1947: o play-off do título ("Championship play-off: Aigle Sportif champions; Other participants: Assaut, Club Franciscain")
# sem os jogos: os outros dois participantes ficam logo abaixo do campeão, sem ordem e sem ser vice (o vice não é conhecido;
# D-02 e D-31 b; revisão de 24/12, MTQ1-003); a fase do play-off entra sem jogos
PLAYOFF_SEM_JOGOS: dict[str, tuple[list[str], str]] = {
    "1947": (["Assaut", "Club Franciscain"],
             "jogou o play-off do título (\"Championship play-off\") com o Aigle Sportif, campeão, e o {outro}; a página não dá "
             "os resultados: 2º ou 3º, sem ordem conhecida (o vice não é conhecido)"),
}
FASES_SEM_JOGOS: dict[str, list[str]] = {"1947": ["Fase final"]}
# grupos da fase que a página tem e os jogos não mostram todos ((temporada, fase) -> número de grupos; MTQ1-008)
NUM_GRUPOS: dict[tuple[str, str], int] = {("1946", ""): 3}
# número de clubes que a página dá e os jogos e a classificação não mostram (1919: "3 clubs", só a final; MTQ1-010)
NUM_CLUBES: dict[str, int] = {"1919": 3}
# linha da tabela da página que não fecha (a soma de V, E e D não é o número de jogos): sem ajuste de pontos, com a nota
# (revisão de 24/12, MTQ1-010)
LINHA_NAO_FECHA: dict[tuple[str, str], str] = {
    ("1991/92", "RC Arlésien"): ("a linha da página (\"7.RC Arlesian 26 10 4 10 25-34 50\") soma 24 jogos em 26: os números "
                                 "não fecham com os pontos, sem ajuste"),
    ("1992/93", "Espoir de Sainte-Luce"): "a linha da página (\"6.Espoirs 25 11 4 11\") soma 26 jogos em 25",
}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p", "emp": "emp"}.get(esp, "")


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    # mando trocado pelo ogol (MTQ1-005): o mesmo placar, com os lados trocados
    for j in p["jogos"]:
        x = j["j"]
        if x is not None and (og_id := MANDO_OGOL.get((e.temporada, x.texto))):
            j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
            x.mandante, x.visitante, x.gm, x.gv = x.visitante, x.mandante, x.gv, x.gm
            x.gm_of, x.gv_of, x.pen_m, x.pen_v = x.gv_of, x.gm_of, x.pen_v, x.pen_m
            j["mando_ogol"] = og_id
            log.append(f"mando pelo ogol (jogo {og_id}) — {j['m']} x {j['v']} ({x.data}): a RSSSF dá o inverso")
    difs = conferir_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos} | set(FASES_SEM_JOGOS.get(e.temporada, []))
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    clubes = sorted({x for j in jogos for x in (j["m"], j["v"]) if x})
    if e.sem_jogos or e.incompleta:   # sem jogos (ou com parte deles): os clubes são também os da tabela final
        clubes = sorted(set(clubes) | {r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    calc = soma(jogos, set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (martinchamp.html)
    camp_txt = "" if e.sem_campeao else (e.campeao_rsssf or cps.get(e.temporada, "") or WIKI.get(e.temporada, ""))
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def _tabela_pagina(e: Edicao) -> dict | None:
    """Classificação pelas tabelas só com pontos ou só com a ordem das páginas (ler_rsssf.tabelas_ordem). A tabela de mais
    peso: a de título "Final" (a fase final, a tabela final), depois a sem título de meio de campeonato, depois a do meio do
    campeonato ("Halfway", "after 15 rounds", "at abandonment"); tabela de 1 ou 2 linhas ("Top of final standings") só vale
    quando não há outra. Grupos (tabelas de clubes diferentes, do mesmo peso) entram juntos, pelos pontos; a tabela da fase
    final fica na frente e os clubes que faltam vêm das outras tabelas (não as do meio do campeonato), pelos pontos."""
    from ler_rsssf import tabelas_ordem
    blocos = []
    for pg, ini, fim in list(e.trechos) + list(e.tabelas):
        for t in tabelas_ordem(pg, ini, fim):
            if (e.temporada, f"{pg}:{t['linha']}") in TABELAS_FORA:
                continue
            rows = [{**r, "clube": clube(r["nome"], e.ano_inicio)} for r in t["linhas"]]
            if not rows or not all(r["clube"] for r in rows):
                continue
            tit = t["titulo"]
            prio = (0 if re.search(r"half|after \d+|at abandonment|\(\w{3} \d+\)", tit, re.I) else
                    2 if re.search(r"\bfinal\b", tit, re.I) else 1)
            blocos.append((prio, len(rows), pg, t["linha"], rows))
    if any(b[1] >= 3 for b in blocos):
        blocos = [b for b in blocos if b[1] >= 3]
    if not blocos:
        return None
    blocos.sort(key=lambda b: (-b[0], -b[1], b[3]))
    topo = blocos[0]
    vistos = {r["clube"] for r in topo[4]}
    cruzam = [b for b in blocos[1:] if {r["clube"] for r in b[4]} & vistos]
    por_pts = lambda r: -(r["pts"] if r["pts"] is not None else -1)
    if cruzam:   # a fase final na frente, os outros das tabelas da fase anterior
        resto = []
        for b in blocos[1:]:
            if b[0] == 0:
                continue
            for r in b[4]:
                if r["clube"] not in vistos:
                    resto.append(r)
                    vistos.add(r["clube"])
        linhas = topo[4] + sorted(resto, key=por_pts)
        fontes = [topo[2]]
    else:   # grupos do mesmo peso, de clubes diferentes: juntos, pelos pontos
        juntos = [topo] + [b for b in blocos[1:] if b[0] == topo[0] and not ({r["clube"] for r in b[4]} & vistos)
                           and not vistos.update(r["clube"] for r in b[4])]
        linhas = [r for b in juntos for r in b[4]]
        if len(juntos) > 1:
            linhas = sorted(linhas, key=por_pts)
        fontes = [b[2] for b in juntos]
    return {"linhas": linhas, "fonte": " + ".join(dict.fromkeys(fontes))}


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv, pe, pd = e.pontos   # 3-2-1 ou 4-2-1 (edicoes._pts)
    pontos = lambda v, e_, d: pv * v + pe * e_ + pd * d
    # entre as tabelas que fecham com os jogos e trazem todos os clubes, a de mais jogos (a acumulada do ano, quando há)
    ts = [tb for tb in p["tabelas"] if not tb.get("acumulada") and tb.get("ok")]
    # tabela cortada em duas pela linha de rebaixamento ("- - - -"): as duas partes seguidas da mesma página viram uma
    ts += [{**a, "linhas": a["linhas"] + b["linhas"]} for a, b in zip(ts, ts[1:])
           if a["fonte"] == b["fonte"] and not {r["clube"] for r in a["linhas"]} & {r["clube"] for r in b["linhas"]} and
           b["linhas"][0]["pos"] == len(a["linhas"]) + 1]
    cands = [tb for tb in ts if {r["clube"] for r in tb["linhas"]} == set(clubes)]
    pub = max(cands, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"]), default=None)
    if e.sem_jogos or e.incompleta:   # sem jogos: as tabelas publicadas são a classificação
        ts = [tb for tb in p["tabelas"] if tb.get("sem_conferencia")]
        pub = None
    if pub is None and not {r["clube"] for tb in ts for r in tb["linhas"]} >= set(clubes):
        # as tabelas que fecham com os jogos não cobrem todos os clubes (uma conferência diverge, como em 2004): entram todas
        # as tabelas publicadas da fase regular
        ts = [tb for tb in p["tabelas"] if not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"))]
    if pub is None and ts:
        # conferências / divisões: junta as tabelas de clubes diferentes, a maior primeiro (no ano com dois turnos, fica o
        # turno de mais jogos), e ordena por pontos, saldo e gols pró
        juntas, vistos = [], set()
        for tb in sorted(ts, key=lambda tb: -sum(r["j"] or 0 for r in tb["linhas"])):
            cs = {r["clube"] for r in tb["linhas"]}
            if not cs & vistos and tb["t"].fase == "":
                juntas.append(tb)
                vistos |= cs
        ls_ = [r for tb in juntas for r in tb["linhas"]]
        ls_.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        if juntas:
            pub = {**juntas[0], "linhas": ls_, "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in juntas))}
    if e.temporada in TABELA_CLASSIFICACAO:
        pub = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == TABELA_CLASSIFICACAO[e.temporada])
    if (e.sem_jogos or e.incompleta) and e.temporada not in TABELA_CLASSIFICACAO:
        # tabelas só com pontos ou só com a ordem (martinpre61: "1.Golden Star  18  45", " .Club Colonial, Gauloise"; 1996/97:
        # "1.Club Franciscain - 72 -"): ler_rsssf.tabelas_ordem; valem quando têm tantos clubes quanto a tabela lida
        sp = _tabela_pagina(e)
        if sp and (pub is None or len(sp["linhas"]) >= len(pub["linhas"])):
            pub = sp
    # (os clubes que faltam, das tabelas de COMPLETA_COM, entram juntos, pelos pontos: os grupos da fase anterior)
    extras = []
    for chave_t in COMPLETA_COM.get(e.temporada, []) if pub else []:
        extra = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == chave_t)
        dentro = {r["clube"] for r in pub["linhas"]} | {r["clube"] for r in extras}
        extras += [r for r in extra["linhas"] if r["clube"] not in dentro]
    if extras and len(COMPLETA_COM[e.temporada]) > 1:   # (uma tabela só: a ordem dela)
        extras.sort(key=lambda r: (-(r["pts"] if r["pts"] is not None else -1), -((r["gp"] or 0) - (r["gc"] or 0))))
    if extras:
        pub = {**pub, "linhas": pub["linhas"] + extras}
    linhas = []
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            # 1974 (pontos_fora): o ajuste é o que os pênaltis dos empates deram além de 1 ponto por empate (HON1-005)
            ajuste = (None if None in (r["v"], r["e"], r["d"], r["pts"])
                      else r["pts"] - pontos(r["v"], r["e"], r["d"]))
            linhas.append({"clube": r["clube"], "pos_pagina": r.get("pos"), "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": ajuste, "obs": r.get("obs", ""),
                           "motivo_ajuste": e.pontos_fora and ("pontos dos pênaltis nos empates (o ajuste é a diferença para "
                                                               f"{pv} por vitória, {pe} por empate e {pd} por derrota)"),
                           "fonte": f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    elif e.sem_jogos or e.incompleta:   # sem tabela: só o campeão e o vice (anos sem página e era amadora)
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "",
                               "fonte": ("RSSSF (o vice da final, na página da temporada)"
                                         if c != campeao and e.temporada in VICES_PAGINA
                                         else "lista de campeões da RSSSF (martinchamp.html)")})
    else:
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pontos(x[1], x[2], x[3]),
                           "ajuste": 0, "obs": "", "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    # (nos anos sem jogos a classificação é a tabela do ano; campeão e vice da lista podem não estar nela: entram no topo,
    # sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (martinchamp.html)"}
    if campeao and linhas and not any(r["clube"] == campeao for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(0, sem_campanha(campeao))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista (da RSSSF; da Wikipédia onde ela não tem) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and vice != campeao and linhas and not any(r["clube"] == vice for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(1, sem_campanha(vice))
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    # clube da fase de liga fora da tabela escolhida (revisão de 03/12, SUR1-003)
    classificacao_comum.completar(linhas, clubes, calc, p["tabelas"], p["jogos"], pontos, bool(e.sem_jogos or e.incompleta))
    if not (e.sem_jogos or e.incompleta):   # D-02 (revisão de 03/12): fase alcançada; números de todos os jogos
        linhas = classificacao_comum.d02(linhas, nivel, calc, campeao, vice, p["tabelas"], pontos, p["jogos"])
    elif e.temporada in ORDEM_POR_FASE and linhas:
        # tabelas dos grupos completas e o mata-mata na página (faltam só os jogos dos grupos): a fase alcançada manda, a ordem
        # da tabela vale dentro de cada fase, e o vencedor da disputa do 3º lugar fica em 3º (como na D-02)
        teto = nivel.get(campeao, 0)
        for c in sorted(c for c in clubes if nivel.get(c, 0) > 0 and all(r["clube"] != c for r in linhas)):
            linhas.append({**sem_campanha(c), "fonte": "RSSSF (o mata-mata da página: a fase alcançada)"})
        terceiro = {classificacao_comum._vencedor(j) for j in p["jogos"] if j["fase"] == "Disputa do 3º lugar"} - {None}
        # (Martinica: no playoff de pontos corridos dos campeões dos grupos, 1946 a 1950/51, e na fase final de 2020/21, os
        # pontos da fase decidem a ordem dentro dela)
        pf = defaultdict(int)
        if e.temporada in PONTOS_DA_FASE:
            for c, x in soma([j for j in p["jogos"] if NIVEL_FASE.get(j["fase"], 0) > 0], set(clubes)).items():
                pf[c] = pontos(x[1], x[2], x[3]) * 1000 + (x[4] - x[5])
        linhas.sort(key=lambda r: (-min(nivel.get(r["clube"], 0), teto), r["clube"] not in terceiro,
                                   -pf[r["clube"]] if nivel.get(r["clube"], 0) > 0 else 0))
        if campeao and linhas[0]["clube"] != campeao:
            linhas.insert(0, linhas.pop(next(k for k, r in enumerate(linhas) if r["clube"] == campeao)))
    if e.temporada in PLAYOFF_SEM_JOGOS and linhas:   # play-off do título sem os jogos (1947, MTQ1-003)
        nomes, nota = PLAYOFF_SEM_JOGOS[e.temporada]
        cs = [clube(n, e.ano_inicio) for n in nomes]
        linhas = [r for r in linhas if r["clube"] not in cs]
        for k, c in enumerate(cs):
            outro = next(x for x in cs if x != c)
            linhas.insert(1 + k, {**sem_campanha(c), "fonte": "RSSSF (martinpre61: \"Other participants\" do play-off do título)",
                                  "nota": nota.format(outro=outro), "sem_vice": True})
    if e.temporada in ORDEM_TABELAS:
        ordem = [r["clube"] for ch in ORDEM_TABELAS[e.temporada] for tb in p["tabelas"]
                 if f'{tb["fonte"]}:{tb["t"].linha}' == ch for r in tb["linhas"]]
        assert set(ordem) == {r["clube"] for r in linhas}, (e.temporada, set(ordem) ^ {r["clube"] for r in linhas})
        linhas.sort(key=lambda r: ordem.index(r["clube"]))
        for r in linhas:
            r["fonte"] = f"RSSSF ({' e '.join(ORDEM_TABELAS[e.temporada])}: a ordem das tabelas da Poule Haute e da Poule Basse; os números são de todos os jogos)"
    classificacao_comum.rebaixados_do_ano(linhas, p["tabelas"], e, EDICOES, clube)
    # rebaixados e não rebaixados das listas da liga (um ou vários clubes por edição; quem não está na classificação
    # entra no fim, sem números: revisão de 24/12)
    classificacao_comum.listas_rebaixados(linhas, e, clube, REBAIXADOS_OUTRAS_FONTES, NAO_REBAIXADOS)
    for r in linhas:   # linha da página que não fecha: sem ajuste, com a nota (MTQ1-010)
        if (nota := LINHA_NAO_FECHA.get((e.temporada, r["clube"]))):
            if r.get("ajuste"):   # (o ajuste que vinha da conta V-E-D da linha que não fecha sai; um 0 fica)
                r["ajuste"], r["motivo_ajuste"] = None, None
            r["nota"] = "; ".join(x for x in (r.get("nota"), nota) if x)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.sem_jogos or e.incompleta:   # só a tabela da página: a posição publicada, com os buracos dela (SUR1-001)
        classificacao_comum.posicao_da_pagina(linhas)
    return linhas


def situacao(r: dict, campeao: str | None, k: int) -> str:
    if r["clube"] == campeao:
        return "campeao"
    # (edição sem campeão não tem vice: D-31; MEX1-001, CUW1-002; nem o 2º sem ordem conhecida do play-off de 1947, MTQ1-003)
    if k == 2 and campeao and not r.get("sem_posicao") and not r.get("sem_vice"):
        return "vice"
    if classificacao_comum.REBAIXADO.search(r.get("obs") or ""):   # não quem só foi à repescagem (item 7, revisão de 03/12)
        return "rebaixado"
    return ""


def _csv(arquivo: str, cab: list[str], linhas: list[list]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        for l in linhas:
            w.writerow(["" if x is None else x for x in l])


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Campeonato Martinicano", "nome_curto": "Martinicano", "tipo": "liga", "nivel": 1,
        "pais": "MTQ", "pais_nome": "Martinica", "regiao": None, "confederacao": "CONCACAF",
        "rotulo_painel": "Martinicano", "menu_painel": "Martinica · 1ª divisão", "do_painel": "do Campeonato Martinicano",
        "o_painel": "o Campeonato Martinicano",
        "observacao": "1ª divisão de Martinica (departamento francês de ultramar; Ligue de Football de la Martinique), de 1919 "
                      "à Régional 1 de 2025/26, uma edição por linha da lista de campeões da RSSSF (105 títulos; 1934 anulado; "
                      "1983 e 1986/87 com o campeão desconhecido). De 1923 a 1945 o título saía em geral da final entre o campeão "
                      "de Fort-de-France e o do resto da ilha; de 1946 a 1950/51, três grupos e um playoff; desde 1951/52 a "
                      "Division d'Honneur em liga única (Régional 1 desde 2017/18). 1996/97 é a liga das Antilhas, com 6 "
                      "clubes de Guadalupe. Pontos 3-2-1 (vitória, empate, derrota) até 2008/09, menos 1996/97 a 2001/02, e "
                      "4-2-1 desde 2009/10. Até 1998/99 quase tudo só com o campeão, só com a tabela (muitas só com os pontos) "
                      "ou com os resultados conhecidos; de 1999/00 em diante as rodadas das páginas da RSSSF. A Ligue des "
                      "Antilles e as copas ficam de fora."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    # Guadalupe: os 6 clubes de lá na liga das Antilhas de 1996/97
    _csv("paises.csv", ["codigo", "nome", "confederacao"], [["MTQ", "Martinica", "CONCACAF"], ["GLP", "Guadalupe", "CONCACAF"]])
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = eh_mata(f) or (f == "Liguilla" and not grupos)
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            # (1946: o Groupe Centre só com a ordem final, sem jogos: a fase tem os três grupos da página; MTQ1-008)
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo,
                               NUM_GRUPOS.get((e.temporada, f), len(grupos)) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = outras_fontes.ogol(e, p["jogos"])
        es = outras_fontes.espn(e, p["jogos"])
        d["ogol"], d["espn"] = og, es
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"ogol:{g[nm]}"].append(e.ano_inicio)
            x = j["j"]
            if (g["gols_mandante"], g["gols_visitante"]) != (x.gm, x.gv) and x.gm is not None and g["gols_mandante"] is not None:
                d["log"].append(f"placar diferente no ogol — {j['m']} x {j['v']} ({x.data}): RSSSF {x.gm}-{x.gv}, ogol "
                                f"{g['gols_mandante']}-{g['gols_visitante']}; fica o da RSSSF")
            dd = outras_fontes._dia(g["data"])
            dr = outras_fontes._dia(x.data)
            if dr and dd and abs(dr - dd) > 3:
                d["log"].append(f"data diferente no ogol — {j['m']} x {j['v']}: RSSSF {x.data}, ogol {g['data']}; fica a da RSSSF")
        for k, g in es["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"espn:{g[nm]}"].append(e.ano_inicio)
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                pref = "espn" if x.texto.startswith("espn:") else "wikipedia" if x.texto.startswith("wiki") else "rsssf"
                nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pref}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    esp = "awd"
                elif x and x.nota in ("bt", "lt"):   # "A bt B": a página diz só quem venceu (como no sur-1)
                    obs.append(rsssf_concacaf.so_vencedor_obs(venc, x))   # com a nota da página, se houver (RC5-227)
                    esp = "vit_m" if j["esp"] == "wo_m" else "vit_v"   # vitória sem placar, não W.O. (LCA1-007, VIN1-009; painel desde eec35fa2)
                    if x.intervalo:   # a data de um intervalo, que o leitor comum guarda à parte nos "bt"/"lt" (RC5-153, RC5-156)
                        obs.append(x.intervalo)
                else:
                    obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if j["esp"] == "emp":   # "A drw B": empate sem placar conhecido (leitor comum; revisão de 24/12, como ATG1-006)
                obs.append("empate sem placar conhecido (a página diz só drw)")
                gm = gv = None
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            if j["esp"] == "n/p" and gm is not None:   # não disputado (2025: a ESPN traz um placar, a RSSSF diz que não houve)
                obs.append(f"não disputado; a ESPN registra {gm}-{gv}")
                gm = gv = None
            if x and x.nota and x.nota not in ("bt", "lt"):
                obs.append(x.nota)
            if j.get("mando_ogol"):   # MTQ1-005
                obs.append("mando pelo ogol; a RSSSF dá o inverso")
            if x and (po := PLACAR_OGOL.get((e.temporada, x.texto))):   # MTQ1-006
                obs.append(f"o ogol dá {po[0]}; fica o placar da RSSSF, com que a tabela da página fecha")
            if j["grupo"] == "Interzonal":
                obs.append("jogo interzonal")
            texto_autores = x.gols_texto if x else ""
            publico = autores.publico(texto_autores) if texto_autores else None
            sep = None
            if x and gm is not None and esp == "" and autores.eh_autores(texto_autores):
                sep = autores.separar(texto_autores, gm, gv)
            if gm is not None:
                gols_ed += gm + gv
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, g["jogador"], g["minuto"], g["acrescimo"], g["tipo"], "RSSSF"])
                        autor_ed += 1
            if ex:
                for lado, jog, mi, tp in ex.get("gols", []):
                    L["gols"].append([pid, lado, jog, mi, None, tp, "RSSSF"])
                    autor_ed += 1
                if ex.get("obs"):
                    obs.append(ex["obs"])
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local)
            cidade = (ex or {}).get("cidade")
            rodada, data, hora = (x.rodada if x else None), (x.data if x else ex.get("data")), None
            base = ("espn" if x.texto.startswith("espn:") else "wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else "rsssf"
            fonte_id = ((x.texto if base == "espn" else f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else f"rsssf:{x.texto}")
                        if x else ex["fonte_id"])
            k = idx[id(j)]
            if j.get("mando_ogol") or (x and (e.temporada, x.texto) in PLACAR_OGOL):   # o jogo do ogol citado (MTQ1-005/006)
                fonte_id += f" ogol:{j.get('mando_ogol') or PLACAR_OGOL[(e.temporada, x.texto)][1]}"
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = rsssf_concacaf.dia_de_fonte(data, go["data"] if go["data"][:4] != "0000" else None, "ogol", obs)   # D-245
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                data = rsssf_concacaf.dia_de_fonte(data, loc.date().isoformat(), "ESPN", obs)   # D-245
                estadio = ge.get("estadio") or estadio
                cidade = ge.get("cidade") or cidade
                publico = publico or (ge.get("publico") or None)
                gl, ct = outras_fontes.lances_espn(ge)
                if gm is not None and esp == "" and sum(1 for g in gl if g["lado"] == "home") == gm and                         sum(1 for g in gl if g["lado"] == "away") == gv and all(g["jogador"] for g in gl):
                    if sep:   # a ESPN traz o minuto: troca os gols da RSSSF pelos dela
                        L["gols"] = [r for r in L["gols"] if r[0] != pid]
                        autor_ed -= gm + gv
                    for g in gl:
                        L["gols"].append([pid, j["m"] if g["lado"] == "home" else j["v"], g["jogador"], g["minuto"], g["acrescimo"],
                                          g["tipo"], "ESPN"])
                        autor_ed += 1
                    sep = sep or True
                for c in ct:
                    if c["jogador"]:
                        L["cartoes"].append([pid, j["m"] if c["lado"] == "home" else j["v"], c["jogador"], c["minuto"], c["acrescimo"],
                                             c["cor"], "ESPN"])
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, publico,
                                  {"espn": "ESPN", "wikipedia": "Wikipédia (es)"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, classificacao_comum.posicao_csv(r), r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"]), r["fonte"],
                                             classificacao_comum.nota_classificacao(r, situacao(r, d["campeao"], r["pos"]))])
            if r["clube"] in CLUBES and r["fonte"].startswith("lista de campeões"):   # clube só da lista de campeões (1912-1921)
                so_tabela[r["clube"]][f"wikipedia:{r['clube']}"].append(e.ano_inicio)
            elif r["clube"] in CLUBES:   # clube só da tabela só com pontos (Juventus, 1999) também entra no clubes.csv
                so_tabela[r["clube"]][f"rsssf:{r['clube']}"].append(e.ano_inicio)
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"] != "bolhist" else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: a lista da liga (TOPS). A contagem dos gols com autor sozinha é uma fonte só e não entra (D-75;
        # revisão de 24/12: NCA1-005, BLZ1-006, VIR1-001, BAH1-001, DMA1-003, BRB1-011)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng in tops:
                fonte = TOPS_FONTE[e.temporada]
                if "/" in ctxt:   # "Estudiantes/Carabobo FC": trocou de clube na temporada; fica o último, os dois na fonte
                    partes = [x.strip() for x in ctxt.split("/")]
                    ctxt = partes[-1] if clube(partes[-1], e.ano_inicio) else ctxt
                    fonte += f"; jogou por {' e '.join(partes)}"
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, fonte])
                if (ca := clube(ctxt, e.ano_inicio)) in CLUBES:   # clube só da lista de artilheiros também entra no clubes.csv
                    so_tabela[ca][f"rsssf:{ctxt}"].append(e.ano_inicio)
        # edição
        final = d["final"]
        vice = next((r["clube"] for r in final if r["pos"] == 2 and not r.get("sem_posicao") and not r.get("sem_vice")), "") \
            if d["campeao"] else ""   # edição sem campeão (2022 Clausura): sem vice
        # clubes: os dos jogos e os das tabelas da página (as só com pontos entram pela classificação)
        n_cl = NUM_CLUBES.get(e.temporada) or len(set(d["clubes"]) | {r["clube"] for r in final if r["fonte"].startswith("RSSSF")})
        # pontuação: vazia nas edições sem jogos e sem tabela (só o campeão; MTQ1-010, como na glp-1)
        pts_e = e.pontos if (e.trechos or e.tabelas or e.so_extras) else (None, None, None)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_cl, *pts_e,
                             (("sem jogos (só a tabela final)" if any(r.get("pts") is not None or r.get("j") is not None for r in final[1:]) else "só o campeão e o vice" if vice else "só o campeão" if d["campeao"] else "sem campeão (só a nota)") if e.sem_jogos else
                              ("jogos incompletos; " if e.incompleta else "") + formato(ordem_f, L["fases"], e.temporada)),
                             d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.hist or e.so_extras else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] or e.espn else [])),
                             "; ".join(x for x in (e.obs, e.incompleta and f"jogos incompletos: {e.incompleta}", e.sem_campeao,
                                                   e.pontos_fora and f"pontuação: {e.pontos_fora} (a classificação é a tabela publicada)")
                                       if x)])
        n_tab = 0 if e.sem_jogos or e.incompleta else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # nomes do ogol (escudos; revisão de 03/12, CL4-035 e HON1-007): só quando há calendários em data/cache/ogol-mtq-1/
    nomes_ogol.acrescentar(SLUG, clube, usados, nomes_fonte)
    for c in sorted(usados):
        cid, prov, pais_c = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov or None, cid or None, pais_c, "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice",
                         "fontes", "observacao"], L["edicoes"])
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], L["fases"])
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], L["partidas"])
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], L["gols"])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], L["cartoes"])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], L["classificacao_final"])
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates", "derrotas",
                                    "gols_pro", "gols_contra", "pontos", "fonte"], L["tabelas_publicadas"])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], L["artilheiros"])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], L["conferencia"])
    CONF[:] = L["conferencia"]


def esperados(d: dict) -> int:
    """Jogos esperados: pela tabela publicada completa (soma dos jogos / 2) mais os jogos das outras fases; sem ela, os lidos."""
    p = d["p"]
    if d["e"].sem_jogos:
        return 0
    fases_j = {j["fase"] for j in p["jogos"]}
    if {"Apertura", "Clausura"} <= fases_j:   # Apertura e Clausura como fases do ano: uma tabela de cada torneio
        tor = {}
        for tb in p["tabelas"]:
            f = tb["t"].fase
            if f in ("Apertura", "Clausura") and {r["clube"] for r in tb["linhas"]} >= {x for j in p["jogos"] if j["fase"] == f for x in (j["m"], j["v"])}:
                tor.setdefault(f, sum(r["j"] or 0 for r in tb["linhas"]) // 2)
        if len(tor) == 2:
            return sum(tor.values()) + sum(1 for j in p["jogos"] if j["fase"] not in ("Apertura", "Clausura"))
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            fase = tb["t"].fase if tb["fonte"] != "bolhist" else ""
            # tabela agregada do ano (Apertura + Clausura, fases do ano): os jogos dos dois torneios já estão nela
            dentro = {fase} | ({"Apertura", "Clausura"} if fase == "" else set())
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] not in dentro)
    return len(p["jogos"])


def formato(ordem_f: list[str], linhas_fases: list[list], temporada: str) -> str:
    desc = []
    for r in linhas_fases:
        if r[0] != temporada:
            continue
        t = {"liga": "pontos corridos", "grupos": f"{r[4]} grupos", "mata_mata": "mata-mata"}[r[3]]
        if r[2].startswith("Desempate"):
            t = "desempate"
        if not desc or desc[-1] != t:
            desc.append(t)
    if not desc:   # sem fases (só a tabela da página): all([]) dava "mata-mata" (BER1-019)
        return "pontos corridos (só a tabela)"
    return "mata-mata" if all(x == "mata-mata" for x in desc) else " + ".join(desc)


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o motivo quando as fontes deixam ver."""
    p = d["p"]
    saida = []
    ok_por_clube = defaultdict(list)   # tabelas que fecham, por clube
    for tb in p["tabelas"]:
        if tb.get("ok"):
            for r in tb["linhas"]:
                ok_por_clube[r["clube"]].append(tb["fonte"])
    og = d.get("ogol", {}).get("ligado", {})
    ligados = {id(p["jogos"][k]) for k in og}
    for fonte_l, clube_, pub, calc in d["difs"]:
        jogos_c = [j for j in p["jogos"] if clube_ in (j["m"], j["v"]) and j["j"]]
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        if ok_por_clube.get(clube_):
            txt += f" — a outra tabela publicada ({ok_por_clube[clube_][0]}) fecha com os jogos: o erro é desta tabela"
        elif jogos_c and all(id(j) in ligados and (og_g := next(g for k, g in og.items() if p["jogos"][k] is j)) and
                             (og_g["gols_mandante"], og_g["gols_visitante"]) == (j["j"].gm, j["j"].gv) for j in jogos_c):
            txt += " — o ogol traz os mesmos placares para todos os jogos do clube: o erro é da tabela publicada"
        elif (dec := [j for j in jogos_c if j["esp"] in ("awd", "wo_m", "wo_v", "abd", "anulado") and
                      ({j["m"], j["v"]} - {clube_}) & {x[1] for x in d["difs"] if x[0] == fonte_l}]):
            j = dec[0]
            txt += (f" — a diferença vem de {j['m']} x {j['v']} ({j['j'].data or 's/d'}), decidido fora de campo ou abandonado: a "
                    f"tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)")
        elif pub[0] != calc[0]:
            txt += f" — {'faltam' if calc[0] < pub[0] else 'sobram'} {abs(pub[0] - calc[0])} jogo(s) do clube na página"
        else:
            txt += " — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)"
        saida.append(txt)
    return saida


def relatorio(eds: list[dict]) -> None:
    n_ed, n_sem = len(eds), sum(1 for d in eds if d["e"].sem_jogos)
    n_inc = sum(1 for d in eds if d["e"].incompleta)
    n_final = sum(1 for d in eds if d["e"].so_extras)
    n_tab = sum(1 for d in eds if d["e"].sem_jogos and d["e"].tabelas)
    n_camp = sum(1 for d in eds if d["e"].sem_jogos and not d["e"].tabelas)
    n_par = n_inc - n_final
    n_comp = n_ed - n_sem - n_inc
    fecham = sum(1 for r in CONF if r[3] and not r[4] and not next(d for d in eds if d["e"].temporada == r[0])["e"].incompleta)
    linhas = ["# Campeonato Martinicano (1ª divisão de Martinica) — coleta de dados", "",
              "Gerado por `python coleta/mtq-1/importar.py`. Pacote em `data/coleta/mtq-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por linha da lista de campeões da RSSSF (`martinchamp.html`, de 1919 a 2025/26: 105 "
              "títulos, 1934 anulado e 1983 e 1986/87 com o campeão desconhecido). Escopo aprovado pelo Guilherme em "
              "23/12/2026 (opção A): a lista inteira, com as finais entre o campeão de Fort-de-France e o do resto da ilha "
              "(1923 a 1945), os grupos com playoff dos anos 1940, a Division d'Honneur (1951/52 em diante; Régional 1 desde "
              "2017/18) e 1996/97, a liga das Antilhas, com 6 clubes de Guadalupe como adversários. Ficam de fora a Ligue des "
              "Antilles (2004-2024), as copas (Coupe de la Martinique, Coupe de France, Coupe La Protectrice, Trophée du "
              "Conseil Général), as divisões de baixo e as repescagens com elas.", "",
              f"**Edições sem jogos ({n_sem}) e com parte dos jogos ({n_inc}):** {n_camp} só com o campeão (1919 a 1922, "
              "1936 a 1938, 1980/81 a 1986/87, 1989/90, 1990/91, 1993/94 a 1995/96, 1997/98 e 1998/99; 1934 anulado; 1983 e "
              f"1986/87 com o campeão desconhecido); {n_tab} só com a tabela final (1961/62 a 1975/76, menos 1970/71, quase "
              "todas só com os jogos e os pontos; 1987/88, 1988/89, 1992/93, 2019/20, 2024/25 e 2025/26); "
              f"{n_final} só com a final (ou o triangular de 1927) entre o campeão de Fort-de-France e o do resto da ilha; "
              f"{n_par} com parte dos jogos (os resultados conhecidos de 1935 a 1960/61, os playoffs e as finais de 1970/71 e "
              "1976/77 a 1979/80, 1991/92, 1996/97, 1999/00, 2000/01, 2020/21 e 2021/22). "
              f"Das {n_comp} edições com todos os jogos (2001/02 a 2018/19, 2022/23 e 2023/24), {fecham} fecham com as "
              "tabelas da página; 2005/06 e 2006/07 têm divergências da própria página (explicadas abaixo).", "",
              "**Fonte:** RSSSF (`data/coleta/mtq-1/rsssf/`): `martinpre61.html` (1919 a 1977/78), `martinAA.html` (1978/79 "
              "a 2008/09), `martinguad97.html` (1996/97) e a seção de Martinica de `frantAAAA.html` (2009/10 em diante). A "
              "ESPN não cobre a liga; o ogol fica só para os escudos.", "",
              "**Clubes:** nomes e identidades no começo de `coleta/mtq-1/clubes_mtq.py` (Aiglon du Lamentin = Aiglon = "
              "L'Aiglon; RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote; Rapid Club Lorrain = RC Lorrain; "
              "Golden Lion e RC Saint-Joseph separados; JA Trénelle e CO Trénelle separados; o Essor de Le Robert dos anos "
              "1920 e 1930 separado do Essor-Préchotain; os 6 clubes de Guadalupe de 1996/97 com os nomes da glp-1).", "",
              "**Pontos:** 3-2-1 (vitória, empate, derrota) até 1995/96 e de 2002/03 a 2008/09 (1941: \"3 points for win, 2 "
              "for draw, 1 for defeat\"; 2002/03: \"reverted to 3-2-1 points system\"); 4-2-1 de 1999/00 a 2001/02 e de "
              "2009/10 em diante (\"the point system in Martinique is 4/win, 2/draw, 1/loss\"); 1996/97, 1997/98 e 1998/99 "
              "presumidos 4-2-1; a tabela do playoff de 1970/71 conta 2-1-0.", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | {d['campeao']} | "
                      f"{d['final'][0]['fonte'] if d['final'] else '-'} |")
    linhas += ["", "## Conferência e correções, edição a edição", ""]
    for d in eds:
        e = d["e"]
        especiais = []
        for j in d["p"]["jogos"]:
            x = j["j"]
            if x and j["esp"] in ("wo_m", "wo_v", "awd", "abd", "anulado", "n/p", "emp"):
                rot = {"wo_m": "W.O./pontos para o mandante", "wo_v": "W.O./pontos para o visitante", "awd": "decidido fora de campo",
                       "abd": "abandonado/suspenso, sem valer", "anulado": "anulado", "n/p": "não jogado",
                       "emp": "empate sem placar conhecido"}[j["esp"]]
                if x.nota in ("bt", "lt"):   # "A bt B": a página diz só quem venceu
                    rot = f"vitória do {'mandante' if j['esp'] == 'wo_m' else 'visitante'} sem placar conhecido"
                placar = f" {x.gm}-{x.gv}" if x.gm is not None else ""
                nota = x.nota if x.nota not in ("bt", "lt") else x.nota_bt
                especiais.append(f"{rot} — {j['m']}{placar} {j['v']} ({x.data or 's/d'}){': ' + nota if nota else ''}")
        og = d.get("ogol") or {}
        fontes = [f"ogol: {len(og.get('ligado', {}))} jogos casados (edição {og['edicao']} do ogol, {og.get('n', 0)} jogos)"]             if og.get("ligado") else []
        es = d.get("espn") or {}
        if es.get("ligado"):
            fontes.append(f"ESPN: {len(es['ligado'])} jogos casados")
        itens = EXPLICACOES.get(e.temporada, []) + ([e.obs] if e.obs else []) + fontes + diagnostico(d) + d["log"] + especiais
        linhas.append(f"### {e.temporada}")
        linhas.append("")
        linhas += [f"- {x}" for x in itens] or ["- sem ocorrências"]
        linhas.append("")
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")


CONF: list = []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cps = campeoes()
    from ler_rsssf import vices, vices_texto
    VICES.update(vices())   # vice da lista de campeões da RSSSF
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
