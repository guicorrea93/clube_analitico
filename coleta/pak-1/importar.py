"""Monta o pacote do Campeonato Paquistanês (pak-1) em data/coleta/pak-1/pacote/. Cópia adaptada do
coleta/mng-1/importar.py.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: as 62 edições da lista de campeões da RSSSF,
  pakichamp.html), em duas partes no mesmo pacote. Campeão e vice: a lista (campeoes.py).
  - Parte 1, a liga (National A Division Football League em 2004, Pakistan Premier League depois), de 2004 a 2021/22: 13
    edições em pontos corridos (edicao): tabela e jogos da RSSSF; 2011 com a tabela da RSSSF e os jogos do Soccerway
    (soccerway.py); 2021/22 abandonada, sem campeão, com a tabela e os jogos do abandono; 2018/19 sem os jogos anulados do
    Ashraf Sugar.
  - Parte 2, o National Football Championship, de 1948 a 2003: 49 edições (parte2.py). Em fases (grupos e mata-mata) com
    as fichas da Wikipédia em 1957, 1960, 1961/62, 1981, 1983 a 1985, 1991 e 1999 a 2003; com a página da RSSSF em 1975-2,
    1994, 1997-1 e 1997-2; em liga, só com a tabela, em 1992/93 e 1993/94 (edicao); as outras só com o campeão e o vice
    (edicao_podio), com a final quando a lista dá o placar (1975-1, 1982 e 1995).
- Jogos: da RSSSF (as rodadas, com a data); o ogol confere 2018/19 e 2021/22 (as únicas edições com o calendário).
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, o mata-mata e depois cada fase.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol e
  RSSSF x a matriz da Wikipédia nos placares.

Uso: python coleta/pak-1/importar.py [temporada ...]   (ex.: 2008 1999)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2  # noqa: E402
import soccerway as SW  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_pak import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_FORA, ARTILHEIROS, AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, CORRIGE_RSSSF, EXTRAS, JOGO_CORRIGE,  # noqa: E402
                         TABELA_RSSSF, VICE)
from explicacoes import NOME_LINK  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "pak-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
PONTOS_VITORIA: dict[str, int] = {}
# a tabela final pela Wikipédia (nenhuma: a RSSSF tem todas)
TABELA_WIKI: set = set()
SEM_WIKI: set = set()
SO_PONTOS: dict = {}
PARTICIPANTES: dict = {}
# trechos da RSSSF sem jogos da liga (só a tabela)
SEM_JOGOS_RSSSF: set = {"2011", "1992/93", "1993/94"}
# as temporadas com os jogos que faltam na RSSSF completados pela matriz de resultados da Wikipédia
COMPLETA_WIKI: set = {"2004"}
# jogos que entraram depois da 1ª carga (30/12/2026), postos no fim da temporada na ordem dos ids: (temporada, mandante,
# visitante, data)
NO_FIM: set = {("2005", "WAPDA", "PTCL", "2005-10-13")}
# o dia de jogos da matriz da Wikipédia (sem data) pelo jornal, com o mesmo placar: (temporada, mandante, visitante, gm,
# gv) -> (data, nota). Pesquisa de 30/12/2026: o Dawn de 8/9/2004 ("Thumping victory for Army", dawn.com/news/369895;
# lido pelo resumo da busca: a página recusa a leitura direta) dá o Pakistan Army 6-0 no Afghan Club, Chaman, "while
# Naka Muhammadan, Karachi, beat Mardan Club 5-2 in matches of the National Football League on Tuesday" (7/9/2004), os
# placares que a matriz dá aos dois jogos que a RSSSF não tem (a lista da RSSSF não tem jogo de 29/8 a 8/9)
_DAWN = ("o dia pelo Dawn de 8/9/2004 (\"Thumping victory for Army\", dawn.com/news/369895: o jogo \"on Tuesday\", "
         "7/9/2004, com o mesmo placar da matriz da Wikipédia)")
DATA_JORNAL: dict = {
    ("2004", "Pakistan Army", "Afghan Chaman", 6, 0): ("2004-09-07", _DAWN),
    ("2004", "Mardan FC", "Naka Muhammadan", 2, 5): ("2004-09-07", _DAWN),
}
# rebaixados que a tabela não marca ("Relegated" na linha): temporada -> {clube: motivo}. Conferidos em 30/12/2026 em
# todas as edições da liga (2004 a 2021/22) contra a página da RSSSF, a Wikipédia (status R) e a temporada seguinte:
# 2005, 2007/08, 2008 (2008/09), 2010 (2010/11), 2012/13, 2013/14, 2014/15 e 2018/19 já vêm marcados na linha da RSSSF
REBAIXADOS: dict = {
    "2004": {c: "rebaixado: a liga caiu para 12 clubes em 2005 (RSSSF: \"6 teams to be relegated and 2 promoted as league "
                "reduced to 12 teams for 2005; Panther Club escaped relegation thanks to the withdrawal of ABL\"; abaixo da "
                "linha de corte da tabela; a Wikipédia também o dá como rebaixado); não está na liga de 2005"
             for c in ("Young Eleven", "Mauripur Baloch", "Baloch Quetta", "Naka Muhammadan", "Mardan FC")} | {
        # D-319 (02/01/2027, regra comum): quem caiu em campo e ficou pela desistência de outro fica com a marca e a nota
        "Panther Club": "rebaixado em campo (o 11º; 6 rebaixados, RSSSF: \"6 teams to be relegated\"), mas ficou na liga "
                        "de 2005 com a vaga do Allied Bank, que desistiu (RSSSF: \"Panther Club escaped relegation thanks "
                        "to the withdrawal of ABL\"; Wikipédia); a marca fica pela D-319"},
    "2011": {c: "rebaixado: abaixo da linha de corte da tabela da RSSSF; a Wikipédia (\"Both Pakistan Police F.C. and PEL "
                "F.C. were relegated\", status R) e a temporada seguinte (Wohaib e ZTBL no lugar dele em 2012/13) confirmam"
             for c in ("Pakistan Police", "Pak Elektron")},
}
# rebaixados fora da tabela (desistiram ou tiveram os resultados anulados; a RSSSF os dá "Relegated", com "-." sem
# posição): a linha entra no fim, sem posição e sem números, com a marca e a nota (código comum (e), 02/01/2027; RC5-676):
# temporada -> {clube: nota}
REBAIXADOS_FORA: dict = {
    "2018/19": {
        "Ashraf Sugar Mills": "desistiu depois de 10 jogos e teve todos os resultados anulados (fora da tabela e dos "
                              "jogos); rebaixado (RSSSF: \"withdrew; all results annulled; record at withdrawal 10 1 0 9 "
                              "4-23 3 ... Relegated\"); não joga a liga de 2021/22; linha sem posição e sem números",
        "PIA": "desistiu antes do começo (RSSSF: \"withdrew before start season ... Relegated\"); os jogos dele não "
               "entram (\"n/p\"); não joga a liga de 2021/22; linha sem posição e sem números"},
}
# nota na linha de quem não fica rebaixado embora uma fonte o dê (temporada -> {clube: nota})
NAO_REBAIXADOS: dict = {
    "2004": {"Allied Bank": "não rebaixado: a Wikipédia o põe entre os rebaixados, mas o Allied Bank terminou no meio da "
                            "tabela e saiu da liga de 2005 por desistência (RSSSF: \"Panther Club escaped relegation thanks "
                            "to the withdrawal of ABL from the 2005 league\")",
},
    "2006/07": {"Habib Bank": "não rebaixado: abaixo da linha de corte da RSSSF e rebaixado na Wikipédia (status R), mas "
                              "readmitido para 2007/08, quando a liga passou a 14 clubes (RSSSF 2007/08: \"NB: HBL and PIA "
                              "readmitted\"; Wikipédia 2007-08: \"had been granted permission to field its team\")"},
    "2009": {c: "não rebaixado: o rebaixamento do PMC Athletico e do Baloch Nushki foi revogado com a liga de 2010 em 16 "
                "clubes (RSSSF: \"relegations of PMC and Baloch later revoked as top level was extended to 16 clubs for "
                "2010 season\"; a Wikipédia: \"the league was expanded at the end of the season and the bottom two teams "
                "survived relegation\")" for c in ("PMC Athletico", "Baloch Nushki")},
}
TEXTO_TEMPORADA = {
    "1992/93": "a 40ª edição em formato de liga (\"Final Table\"), em Rawalpindi, Karachi e Lahore, de 20/10/1992 a "
               "14/2/1993; a RSSSF e a Wikipédia só têm a tabela final",
    "1993/94": "a 41ª edição em formato de liga, em três turnos (21 jogos por clube), em Quetta, Lahore, Faisalabad, "
               "Rawalpindi, Peshawar e Karachi, de 17/8/1993 a 9/2/1994; a RSSSF e a Wikipédia só têm a tabela final",
    "2004": "a primeira liga nacional (National A Division Football League), com 16 clubes em turno e returno; o Allied "
            "Bank dissolveu o time em junho e voltou depois (RSSSF: \"[*1] ABL disbanded their team in June ...; they "
            "meanwhile restored their team and returned playing\"); o Naka Muhammadan desistiu antes do jogo de 14/7 e "
            "voltou depois",
    "2011": "a RSSSF só tem a tabela final; os 240 jogos são do Soccerway (pendência de fonte, 30/12/2026), com a data, e "
            "fecham a tabela da RSSSF clube a clube; os 25 jogos do KRL de 6/7 a 29/11 batem no dia, no mando e no placar "
            "com a página da RSSSF da série invicta do KRL (\"KRL's series of 32 matches unbeaten in the Pakistani League\", "
            "miscellaneous/unb-krl-32.html)",
    "2018/19": "o Ashraf Sugar Mills desistiu depois de 10 jogos e todos os resultados dele foram anulados (RSSSF: "
               "\"withdrew; all results annulled\"): fica fora da tabela e dos jogos; o PIA desistiu antes do começo (os "
               "jogos dele, \"n/p\", não entram); título no saldo de gols (KRL 51 pontos e +28, PAF 51 e +27)",
    "2021/22": "o KESC (K-Electric), o NBP e o Afghan FC desistiram antes do começo; a liga parou em novembro de 2021 e foi "
               "anulada; o Pakistan Army x Pakistan Navy de 30/8 (o \"abd\" da RSSSF) foi abandonado com 1 a 1 por falta "
               "de luz e não entra (a tabela do abandono não o conta)",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; o jogo só com o vencedor (sem placar) conta o resultado sem os gols."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("vencedor"):
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if c == j["vencedor"] else "derrotas"] += 1
                x["pontos"] += pv if c == j["vencedor"] else 0
            continue
        if j["gm"] is None:
            continue
        zera = sem_gols_awd and j.get("awd")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += 0 if zera else gp
            x["gols_contra"] += 0 if zera else gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def vencedor(j: dict) -> str | None:
    if j["gm"] is None:
        return j.get("vencedor")
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


def casar(a: list[dict], b: list[dict], virado: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes (com o mesmo mando; com virado, também o mando trocado) com a
    data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
        if virado:
            por_par[(x["visitante"], x["mandante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a)
                    for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))), key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def edicao(of: dict) -> dict:
    """As edições em pontos corridos: a liga de 2004 a 2021/22 e as de 1992/93 e 1993/94 (só a tabela)."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF else []
    og = F.ogol(tp)
    for j in og:   # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    if tab and all(x["jogos"] is not None for x in tab):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    liga = list(rj)
    if rj:
        r["fonte_jogos"] = "RSSSF"
    elif SW.jogos(tp):   # 2011: a RSSSF só tem a tabela; os jogos do Soccerway (soccerway.py)
        liga = [F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], x["data"], "Soccerway", f"soccerway:{x['id']}")
                for x in SW.jogos(tp)]
        r["fonte_jogos"] = "Soccerway"
        if og:
            r["obs"].append("jogos pela RSSSF; o ogol confere os placares")
    for j in liga:   # placares da lista corrigidos com prova (explicacoes.CORRIGE_RSSSF)
        c = CORRIGE_RSSSF.get((tp, j["mandante"], j["visitante"], j["data"]))
        if c:
            j["obs"].append(f"corrigido: {c[2]}")
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): {c[2]}")
            j.update(gm=c[0], gv=c[1], corrigido=True)
    # jogo que entrou depois da 1ª carga: vai para o fim da temporada na ordem dos ids (os ids dos outros não mudam)
    for j in liga:
        if (tp, j["mandante"], j["visitante"], j["data"]) in NO_FIM:
            j["data_ordem"] = "9999-12-31"
    # jogo dado fora de campo que a RSSSF não marca (explicacoes.AWD)
    for j in liga:
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    if r["fonte_jogos"] == "RSSSF":
        mando_repetido(liga, og, wr, r)
    if tp in COMPLETA_WIKI and wr and esperados and len(liga) < esperados:
        novos = completar_pela_matriz(liga, wr, tp)
        if novos:
            liga += novos
            r["fonte_jogos"] = "RSSSF e Wikipédia"
            r["obs"].append(f"{len(novos)} jogo(s) que a RSSSF não tem, pela matriz de resultados da Wikipédia (sem a data)")
            for j in novos:   # o dia pelo jornal, quando ele dá o jogo com o placar da matriz (a ordem dos ids fica)
                d = DATA_JORNAL.get((tp, j["mandante"], j["visitante"], j["gm"], j["gv"]))
                if d:
                    j["data"], j["data_ordem"] = d[0], ""
                    j["obs"] = [o.replace(" (sem a data)", "") for o in j["obs"]] + [d[1]]
    # placares RSSSF x ogol
    if rj and og:
        outro = casar(liga, og)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd") and j["gm"] is not None:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            if x and x["data"] and j["data"] and x["data"] != j["data"]:
                r.setdefault("datas_ogol", []).append((j, x["data"]))
        sem_par = [x for x in og if id(x) not in {id(v) for v in outro.values()}]
        r["conf"]["ogol"] = (ok, dif)
        if sem_par:
            r["difs"].append(f"{len(sem_par)} jogo(s) do ogol sem par na RSSSF: " +
                             "; ".join(f"{x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" for x in sem_par[:5]))
    # placares x a matriz de resultados da Wikipédia
    if wr and liga:
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd") or j["gm"] is None:
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    for j in liga:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    n_liga = len(liga)
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    elif liga and esperados and n_liga < esperados:
        r["obs"].append(f"{n_liga} dos {esperados} jogos na RSSSF")
    # tabela da RSSSF x tabela da Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    n_wiki = 0
    for c, x in tab0.items():
        w = wt.get(c)
        if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            n_wiki += 1
            r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                             f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if wt and tab0:
        r["conf"]["tabela da Wikipédia"] = (len(tab0) - n_wiki, n_wiki)
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"])
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")] if (tab or liga) else []
    r["formato"] = formato(tp, r)
    return r


def completar_pela_matriz(liga: list[dict], wr: dict, tp: str) -> list[dict]:
    """Os jogos que faltam na lista da RSSSF, pela matriz de resultados da Wikipédia (2004: 189 dos 240 na RSSSF; a matriz
    tem os 240). Em cada par, as casas da matriz que já têm jogo na RSSSF (o mesmo mando e o mesmo placar; senão o placar
    invertido no outro mando; senão o mesmo mando) ficam de fora; as que sobram entram, sem a data."""
    por_par = defaultdict(list)
    for j in liga:
        if j["gm"] is not None:
            por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
    usadas = set()
    for js in por_par.values():
        for j in js:
            cas = [((j["mandante"], j["visitante"]), (j["gm"], j["gv"])), ((j["visitante"], j["mandante"]), (j["gv"], j["gm"]))]
            alvo = next((c for c, p in cas if c not in usadas and wr.get(c) == p), None) or \
                next((c for c, _ in cas if c not in usadas and c in wr), None)
            if alvo:
                usadas.add(alvo)
    novos = []
    for (m, v), (gm, gv) in sorted(wr.items()):
        if (m, v) in usadas:
            continue
        if len(por_par.get(frozenset((m, v)), [])) >= 2:
            continue
        j = F._novo(m, v, gm, gv, None, "Wikipédia", f"wikipedia:{tp}")
        j["obs"].append("a RSSSF não tem o jogo: da matriz de resultados da Wikipédia (sem a data)")
        novos.append(j)
    return novos


def mando_repetido(jogos: list[dict], og: list[dict], wr: dict, r: dict) -> None:
    """O par de clubes com os dois jogos com o mesmo mando na lista da RSSSF (o returno teria o mando trocado): o jogo que o
    ogol traz no mesmo dia (ou no dia seguinte) com o mando e o placar invertidos fica com o mando do ogol; sem ele, o jogo
    cujo placar invertido é o da matriz de resultados da Wikipédia para o outro mando. Sem segunda fonte, fica como na
    lista (a varredura avisa)."""
    por = defaultdict(list)
    for j in jogos:
        if not j.get("awd") and j["gm"] is not None:
            por[(j["fase"], j["grupo"])].append(j)
    for js in por.values():
        pares = Counter((j["mandante"], j["visitante"]) for j in js)
        for (m, v), n in pares.items():
            if n != 2 or pares.get((v, m)):
                continue
            dois = [j for j in js if (j["mandante"], j["visitante"]) == (m, v)]
            alvo, prova = None, ""
            # o ogol com os dois jogos no mesmo mando, nos mesmos dias e com os mesmos placares, confirma a lista (2018/19)
            mesmo = [x for x in og if (x["mandante"], x["visitante"]) == (m, v)]
            if len(mesmo) == 2 and sorted((x["data"], x["gm"], x["gv"]) for x in mesmo) == \
                    sorted((j["data"], j["gm"], j["gv"]) for j in dois):
                for j in dois:
                    j["obs"].append(f"o par tem os dois jogos com o {m} como mandante na RSSSF e no ogol; fica assim")
                continue
            for j in dois:
                x = next((x for x in og if (x["mandante"], x["visitante"]) == (v, m) and (x["gm"], x["gv"]) == (j["gv"], j["gm"])
                          and x["data"] and j["data"]
                          and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1), None)
                if x:
                    alvo, prova = j, f"o ogol dá {v} {x['gm']}-{x['gv']} {m} em {x['data']}"
                    break
            if alvo is None and wr.get((v, m)) is not None:
                for j, outro in ((dois[0], dois[1]), (dois[1], dois[0])):
                    if wr[(v, m)] == (j["gv"], j["gm"]) and wr.get((m, v)) == (outro["gm"], outro["gv"]):
                        alvo, prova = j, f"a matriz de resultados da Wikipédia dá {v} {j['gv']}-{j['gm']} {m}"
                        break
            if alvo is None:
                continue
            antes = f"{m} {alvo['gm']}-{alvo['gv']} {v}"
            alvo.update(mandante=v, visitante=m, gm=alvo["gv"], gv=alvo["gm"], lados_trocados=not alvo.get("lados_trocados"))
            alvo["obs"].append(f"mando trocado: a lista da RSSSF dá {antes}, com o mesmo mando do outro jogo do par; {prova}")
            r["obs"].append(f"{v} x {m} ({alvo['data'] or 'sem data'}): mando trocado ({prova}; na lista da RSSSF os "
                            f"dois jogos têm o {m} na frente)")


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:
        return [], ""
    troca = j.get("lados_trocados")
    a = F.ler_rsssf.autores(j["autores"], j["gv"] if troca else j["gm"], j["gm"] if troca else j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    if troca:
        a = (a[1], a[0])
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})"
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for x in tab]
    obs_linha = {}
    ordem = list(tab)
    topo = [c for c in (camp, vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if x["clube"] in REBAIXADOS.get(tp, {}):
            caiu = True
            obs_linha[x["clube"]] = REBAIXADOS[tp][x["clube"]]
        if x["clube"] in NAO_REBAIXADOS.get(tp, {}):
            caiu = False
            obs_linha[x["clube"]] = NAO_REBAIXADOS[tp][x["clube"]]
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": sit,
                    "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    for c, nota_f in REBAIXADOS_FORA.get(tp, {}).items():
        clf.append({"posicao": None, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                    "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "", "situacao": "rebaixado",
                    "fonte": "RSSSF (fora da tabela: desistiu)", "observacao": nota_f})
    if camp and clf and tab and tab[0]["clube"] != camp:
        r["obs"].append(f"o 1º da tabela da RSSSF é o {tab[0]['clube']}; a lista dá o título ao {camp}, que fica em cima")
    return clf, pub


def edicao_podio(of: dict) -> dict:
    """As edições só com o campeão e o vice da lista; com a final, quando a lista dá o placar."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {"Final": 0}}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    nomes = [c for c in (of["campeao"], of["vice"]) if c]
    if of.get("final"):
        f = of["final"]
        j = F._novo(of["campeao"], of["vice"], f["gm"], f["gv"], None, "RSSSF", "pakichamp", fase="Final",
                    pm=f["pm"], pv=f["pv"], prorrogacao=f["pm"] is not None)
        j["obs"].append(f"a final, da lista de campeões da RSSSF (\"{of['nomes'][0]}  {f['gm']}-{f['gv']} {of['nomes'][1]}\"), "
                        "sem a data; o mando não é conhecido (sede única)")
        r["jogos"].append(j)
        r["fonte_jogos"] = "RSSSF"
        r["fases"] = [("Final", "mata_mata", "jogo_unico", "")]
    for e in EXTRAS.get(tp, []):
        j = F._novo(e["mandante"], e["visitante"], e["gm"], e["gv"], e["data"], "RSSSF", "pakichamp", fase=e["fase"])
        j["obs"].append(e["motivo"])
        r["jogos"].append(j)
    r["clf"] = [{"posicao": k, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                 "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                 "situacao": "campeao" if c == of["campeao"] else "", "fonte": "RSSSF (lista de campeões)",
                 "observacao": "campeão" if k == 1 else "vice"} for k, c in enumerate(nomes, 1)]
    r["formato"] = "só o campeão e o vice" + (" e a final" if r["jogos"] else "") + " (a RSSSF não tem os jogos nem a tabela)"
    return r


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    pv = r["pv"]
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = len(r["jogos"])
    if r["esperados"] and r["n"] > 1:
        turnos = round(2 * r["esperados"] / (r["n"] * (r["n"] - 1)), 1)
        s += {1: ", turno único", 2: ", turno e returno", 3: ", três turnos"}.get(turnos, "")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada)"
    elif r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    if pv == 2:
        s += "; 2 pontos por vitória"
    return s


def d246(r: dict) -> None:
    """D-246 (regra comum, 30/12/2026): o dia marcado com "?" na página ("[Jul 12?]", 2004) fica, com "data incerta (a
    página: 12/07?)"; sem data se o clube jogaria duas vezes no mesmo dia (o dia fica por dentro, em data_ordem: a ordem
    dos jogos e os ids não mudam). Nenhuma outra fonte dá o dia desses jogos (a Wikipédia de 2004 só tem a matriz)."""
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] for c in (j["mandante"], j["visitante"]))
    n = 0
    for j in r["jogos"]:
        d = j.pop("incerto", None)
        if not d or j["data"] != d:
            continue
        n += 1
        if any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
            j["data_ordem"], j["data"] = d, None
            j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
        else:
            j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
    if n:
        r["obs"].append(f"{n} jogo(s) com o dia marcado como incerto na RSSSF (\"?\"): fica o dia, com a nota (D-246)")


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    if tp < "2004":
        return f"National Football Championship {tp}"
    if tp == "2004":
        return "National A Division Football League 2004"
    return f"Pakistan Premier League {tp}"


MESES_EN = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def sede(of: dict) -> str:
    """"Karachi, May 28-Jun 5" -> "em Karachi, de 28/5 a 5/6" (a sede e as datas da lista da RSSSF)."""
    m = re.match(r"^(.+?),\s*([A-Z][a-z]{2})\s+(\d+)-(?:([A-Z][a-z]{2})\s+)?(\d+)$", of.get("sede") or "")
    if not m:
        return ""
    m1, d1, m2, d2 = MESES_EN[m.group(2).lower()], int(m.group(3)), MESES_EN[(m.group(4) or m.group(2)).lower()], int(m.group(5))
    return f"em {m.group(1)}, de {d1}/{m1} a {d2}/{m2} (lista de campeões da RSSSF)"


# código comum (d), 02/01/2027 (D-313): pares de grafias de uma letra que NÃO se juntam (nomes diferentes)
GRAFIA_SEPARADA: set = {frozenset(("abdulkhalid", "abdulkhaliq")), frozenset(("adeelahmed", "aqeelahmed")),
                        frozenset(("jamalawlaki", "jamilawlaki"))}


def _chave_grafia(nome: str) -> str:
    """A chave da grafia: sem acento, apóstrofo, hífen, espaço, ponto e o artigo "al-"/"el-", em minúsculas."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"(^|[\s\-])(al|el)[\s\-]", r"\1", s)
    return re.sub(r"[\s'`´\-.]", "", s)


def _uma_letra(a: str, b: str) -> bool:
    """As chaves diferem numa letra (trocada, a mais ou a menos), com 8 letras ou mais (nome curto fica separado)."""
    if min(len(a), len(b)) < 8 or abs(len(a) - len(b)) > 1 or frozenset((a, b)) in GRAFIA_SEPARADA:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    return any(b[:i] + b[i + 1:] == a for i in range(len(b)))


def juntar_grafias(res: list[dict]) -> None:
    """Código comum (d) (02/01/2027; D-313): as grafias do mesmo jogador no mesmo clube viram uma só no gols.csv: a mesma
    chave (acento, apóstrofo, hífen, "al-", espaço, maiúscula) na mesma temporada e nas temporadas seguidas da lista em
    que ele marcou pelo clube; a letra trocada (uma letra, 8 ou mais, fora de GRAFIA_SEPARADA) só na mesma temporada. A
    que fica é a mais usada (no clube; no empate, a ordem alfabética). Temporadas não seguidas e nomes curtos ficam
    separados (na dúvida, separados)."""
    for r in res:   # o nome curto da ficha com o link do jogador (explicacoes.NOME_LINK; D-324, RC5-677)
        n = 0
        for j in r["jogos"]:
            for g in j.get("gols", []):
                novo = NOME_LINK.get((r["tp"], g["clube"], g.get("jogador")))
                if novo:
                    g["jogador"] = novo
                    n += 1
        if n:
            ex = sorted({f"{a} -> {b}" for (t, _, a), b in NOME_LINK.items() if t == r["tp"]})
            r["obs"].append(f"{n} gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: "
                            f"{'; '.join(ex)})")
    pos = {r["tp"]: i for i, r in enumerate(res)}
    uso = defaultdict(lambda: defaultdict(Counter))   # clube -> temporada -> grafia -> gols
    for r in res:
        for j in r["jogos"]:
            for g in j.get("gols", []):
                if g.get("jogador"):
                    uso[g["clube"]][r["tp"]][g["jogador"]] += 1
    troca_: dict = {}
    for cl, por in uso.items():
        no_clube = sum(por.values(), Counter())
        # grupos: a mesma chave em temporadas seguidas; a letra trocada na mesma temporada
        pai: dict = {}

        def raiz(x):
            while pai.get(x, x) != x:
                x = pai[x]
            return x

        def une(a, b):
            ra, rb = raiz(a), raiz(b)
            if ra != rb:
                pai[rb] = ra
        nos = [(t, n) for t, c in por.items() for n in c]
        for t, n in nos:
            pai.setdefault((t, n), (t, n))
        por_chave = defaultdict(list)
        for t, n in nos:
            por_chave[_chave_grafia(n)].append((t, n))
        for k, lst in por_chave.items():
            for (t1, n1) in lst:
                for (t2, n2) in lst:
                    if (t1, n1) < (t2, n2) and abs(pos[t1] - pos[t2]) <= 1:
                        une((t1, n1), (t2, n2))
        for t, c in por.items():
            ns = sorted(c)
            for i, a in enumerate(ns):
                for b in ns[i + 1:]:
                    if _uma_letra(_chave_grafia(a), _chave_grafia(b)):
                        une((t, a), (t, b))
        grupos = defaultdict(list)
        for x in nos:
            grupos[raiz(x)].append(x)
        for g in grupos.values():
            nomes = {n for _, n in g}
            if len(nomes) < 2:
                continue
            fica = min(nomes, key=lambda n: (-no_clube[n], n))
            for t, n in g:
                if n != fica:
                    troca_[(t, cl, n)] = fica
    for r in res:
        n = 0
        for j in r["jogos"]:
            for g in j.get("gols", []):
                novo = troca_.get((r["tp"], g["clube"], g.get("jogador")))
                if novo:
                    g["jogador"] = novo
                    n += 1
        if n:
            ex = sorted({f"{a} -> {b}" for (t, _, a), b in troca_.items() if t == r["tp"]})
            r["obs"].append(f"{n} gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): "
                            f"{'; '.join(ex)})")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    for o in oficiais:
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = []
    for o in oficiais:
        tp = o["temporada"]
        if so and tp not in so:
            continue
        if tp in parte2.WIKI or tp in parte2.FASES:
            res.append(parte2.edicao(o, sys.modules[__name__]))
        elif tp in F.ler_rsssf.TRECHO:
            res.append(edicao(o))
        else:
            res.append(edicao_podio(o))
    for r in res:
        of = r["of"]
        if of.get("vice_motivo"):
            r["obs"].append("vice: " + of["vice_motivo"])
        if of.get("nota"):
            r["obs"].insert(0, of["nota"])
        if sede(of):
            r["obs"].insert(0, f"{of['edicao']}ª edição, " + sede(of))
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in ARTILHEIRO_FORA:
            r["obs"].append("sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): "
                            + ARTILHEIRO_FORA[r["tp"]])
    juntar_grafias(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of["vice"]) if c}
        for n_lista, c in zip(of.get("nomes", ()), (of["campeao"], of["vice"])):
            nomes_fonte[c]["rsssf"].add((n_lista, ini))
        d246(r)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": of["vice"] or "", "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(dict.fromkeys(r["obs"])), "oficial": "sim"})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "jogo de desempate (replay) no empate" if tp in parte2.REPLAY else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase.get(j["fase"], 99), j["grupo"],
                                                   (j["data_ordem"] if "data_ordem" in j else j["data"]) or "",
                                                   j.get("rodada") or 0, j.get("_ordem", 0)))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd") and j["gm"] is None and j.get("vencedor"):
                # vitória dada sem o placar dado (PAK1-002, 02/01/2027): "wo_m"/"wo_v" com o vencedor, como a nmi-1
                # 2011-0001 ("awd" com os gols vazios é a derrota dos dois, no plano de coleta)
                esp = "wo_m" if j["vencedor"] == j["mandante"] else "wo_v"
                obs.append(f"vitória dada ao {j['vencedor']} sem placar (RSSSF: \"{j['obs_fonte']}\")")
            elif j.get("vencedor") and j["gm"] is None:
                # resultado sem placar ("bt"/"lt": só o vencedor; PAK1-001, código comum (a), 02/01/2027)
                esp = "vit_m" if j["vencedor"] == j["mandante"] else "vit_v"
            elif j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem placar (RSSSF: \"{j['obs_fonte']}\")")
                else:
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(dict.fromkeys(obs))})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for lado, nm in (("mandante", j.get("nome_m")), ("visitante", j.get("nome_v"))):
                if nm:
                    nomes_fonte[j[lado]]["wikipedia" if j["fonte"] == "Wikipédia" else "rsssf"].add((nm, ini))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["wikipedia" if p["fonte"].startswith("Wikipédia") else "rsssf"].add((p["nome_fonte"], ini))
        for nm, c in r.get("nomes_rsssf", []):
            nomes_fonte[c]["rsssf"].add((nm, ini))
        for nome_a, clube_a, gols_a, fonte_a in ARTILHEIROS.get(tp, []):
            ar_l.append({"temporada": tp, "jogador": nome_a, "clube": clube_a, "gols": gols_a, "fonte": fonte_a})
        # a soma dos autores (95% dos gols com autor) não dá o artilheiro: é uma fonte só (D-75, revisto em 30/12/2026;
        # o artilheiro só pela lista de duas fontes que se conferem, explicacoes.ARTILHEIROS)
        if False and gols_ed and autores_ed >= 0.95 * gols_ed and tp not in ARTILHEIROS and tp not in parte2.WIKI:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra" and g["jogador"]:
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})"})
        n_liga = r.get("n_conf", len(jogos))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r.get("esperados_total") or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for tp in F.OGOL_ID:
        for o in F._ogol_bruto(tp):
            for nm in (o["mandante"], o["visitante"]):
                c = clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm, int(tp[:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, provincia, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "pak-1", "nome": "Campeonato Paquistanês", "nome_curto": "Paquistanês", "tipo": "liga", "nivel": 1,
        "pais": "PAK", "pais_nome": "Paquistão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Paquistanês",
        "menu_painel": "Paquistão · 1ª divisão", "do_painel": "do Campeonato Paquistanês", "o_painel": "o Campeonato Paquistanês",
        "observacao": "o National Football Championship de 1948 a 2003 (torneio anual em sede única, de seleções de "
                      "província e de divisão e times de departamento; edições 1 a 49, com duas em 1975, 1989 e 1997) e a "
                      "liga nacional de 2004 a 2021/22 (National A Division Football League em 2004, Pakistan Premier League "
                      "depois; edições 50 a 62): as 62 edições da lista da RSSSF; 2021/22 abandonada, sem campeão; de 1948 a "
                      "1991 quase só o campeão e o vice"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "PAK", "nome": "Paquistão", "confederacao": "AFC"},
                                                            {"codigo": "BAN", "nome": "Bangladesh", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r.get("esperados_total"), "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": list(dict.fromkeys(r["obs"])), "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
