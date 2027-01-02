"""Monta o pacote do Campeonato Jordaniano (jor-1) em data/coleta/jor-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1944 a 2025/26, as 74 da lista de campeões da
  RSSSF; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF (campeoes.py); vice: o 2º da tabela. De 1944 a
  1966 e em 1992/93 e 1994/95 só o campeão (nenhuma fonte confiável tem a tabela; as tabelas da Wikipédia de 1992/93 a
  1994/95 estão sem fonte e a de 1993/94 contradiz a RSSSF); 1993/94 com os dois primeiros da RSSSF (só jogos e pontos);
  1944 com os quatro participantes. Sem campeão: 1998 (abandonado). Em fases: 2003/04 (parte2.py). A temporada é a da
  lista ("1980", "1991/92", "2020/21").
- Jogos: da RSSSF (as rodadas, com a data, de 1998 em diante; a tabela de confrontos, sem a data, de 1980 a 1990;
  fontes.rsssf_jogos); o ogol confere e dá os de 2025/26; sem jogos na RSSSF nem no ogol (2011/12), a matriz de
  resultados da Wikipédia. O desempate do título (1972, 1977, 1996/97, 2011/12) é a fase "Desempate do título".
- Soccerway (pendências de fonte, 25/12/2026; com_soccerway): a página de resultados mostra os ~103 últimos jogos de
  cada temporada. 2010/11: os jogos (a RSSSF só tem a tabela; faltam os primeiros); 2011/12: a data e a rodada dos jogos
  da matriz da Wikipédia, os 2 jogos que ela não tem e um placar (a tabela da RSSSF fecha com eles); 2012/13: a data das
  rodadas 14 e 15 (a RSSSF repete o 20/01) e um mando.
- D-228 (25/12/2026): o jogo com intervalo de datas na RSSSF ("Round 1 [Apr 20-22]", 1998 e 1999) fica sem data, com
  "data entre ..." na observação; o 1º dia só ordena os jogos (os ids não mudam).
- D-246 (30/12/2026): o dia marcado com "?" na RSSSF fica, com "data incerta (a página: DD/MM?)"
  (explicacoes.DATA_INCERTA: 1999, rodada 13).
- Classificação: a tabela final da RSSSF (a da Wikipédia quando a RSSSF não tem a tabela inteira: 1996/97), com o campeão
  em cima. Rebaixado: a marca "Relegated" da tabela, o perdedor da "Relegation Playoff" da página (repescagem(): 1976,
  1988, 2010/11, 2013/14; a repescagem fica fora do pacote) e explicacoes.REBAIXADO (2º parecer da revisão, 30/12/2026).
- Artilheiro (D-75; 2º parecer da revisão, 30/12/2026): só quando duas fontes dão o mesmo jogador com os mesmos gols
  (artilheiro()): a soma dos gols com autor (95% dos gols e a temporada com todos os jogos), a lista "Topscorers" da RSSSF
  e o top_goalscorer da Wikipédia en. Antes, só a soma (o de 1996/97 saía do único jogo da temporada, o desempate).
- 2002/03 (JOR1-003): as rodadas 1 a 4 em julho de 2002 (ler_rsssf.JANELA); a data de antes fica em data_ordem (os ids
  não mudam).
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Grafias (D-313, RC5-593; reconferência de 02/01/2027): o mesmo jogador escrito com outro apóstrofo, hífen, espaço, ponto,
  acento ou maiúscula no mesmo clube fica com uma grafia só no gols.csv (juntar_grafias), na mesma temporada e nas
  temporadas seguidas do clube; na dúvida (temporadas não seguidas, outra transliteração), ficam separados.
- D-324 (02/01/2027, RC5-647): a soma dos autores da RSSSF e a lista de artilheiros da mesma página não se conferem
  (uma fonte só); o mesmo jogador com outro número numa lista de outra página: fica a soma (D-253; 2000).

Uso: python coleta/jor-1/importar.py [temporada ...]   (ex.: 1980 2011/12)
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
from campeoes import lista  # noqa: E402
from clubes_jor import CLUBES, clube  # noqa: E402
from explicacoes import (AWD, AWD_SEM_GOLS, DATA_INCERTA, DATA_SOCCERWAY, JOGO_CORRIGE, NOME_JOGADOR, NOTA_LINHA,  # noqa: E402
                         REBAIXADO, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "jor-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases (parte2.py)
PARTE_2 = {"2003/04"}
# tabelas da Wikipédia que não servem (sem fonte; a de 1993/94 contradiz a RSSSF)
SEM_WIKI = {"1992/93", "1993/94", "1994/95"}
# a classificação que a RSSSF dá só com os jogos e os pontos (1993/94: " 1. Al Faysali   18   31 pts.")
SO_PONTOS = {"1993/94": [("Al Faysali", 18, 31), ("Al Ramtha", 18, 26)]}
# os participantes sem números (1944: a RSSSF só tem a lista; "Koban Club [later called Al-Ahli]")
PARTICIPANTES = {"1944": ["Al-Faysali", "Al-Urdun", "Homentmen", "Koban Club"]}
TEXTO_TEMPORADA = {
    "1944": "primeira temporada da liga (RSSSF: só os quatro participantes e o campeão)",
    "1993/94": "a RSSSF só tem os dois primeiros, com os jogos e os pontos (a tabela da Wikipédia, sem fonte, dá outra "
               "ordem: não entra)",
    "1996/97": "o título decidido no desempate (Al-Wehdat 1-1 Al-Faisaly, 4-2 nos pênaltis); a tabela da RSSSF só tem os "
               "pontos: os números são os da tabela da Wikipédia, que bate com os pontos da RSSSF",
    "1998": "campeonato abandonado (RSSSF: \"apparently abandoned\"); a tabela no momento do abandono",
    "2001": "a página da RSSSF começa pelo \"League Shield\" de pré-temporada (fica fora); a liga é a \"League "
            "Championship 2001\"",
    "2010/11": "o Al-Ahli de Amman desistiu no meio da temporada e os jogos dele foram anulados (RSSSF: \"withdrew, all "
               "matches annulled\"; o Soccerway não os tem); o Kfarsoum e o Al-Hussein de Irbid empataram em 10º e foram à "
               "repescagem (Kfarsoum 3-1, fora do pacote, como as outras repescagens)",
    "1986": "título decidido num desempate entre o Al-Faisaly e o Al-Wehdat (os dois com 25 pontos), abandonado com 2-0 para o "
            "Al-Faisaly no 1º tempo (RSSSF: \"abandoned after serious crowd disturbances\"); o jogo fica fora (sem placar "
            "final); o Al-Wehdat, com saldo melhor, fica em 2º",
    "2002/03": "rodadas 1 a 4 (20 jogos) em julho de 2002: a página abre com a \"Round 1 [Jul 12]\", antes das rodadas de "
               "agosto de 2002 (antes, julho de 2003)",
    "2003/04": "fase preliminar em turno único (10 clubes), depois o grupo do título (os 4 primeiros) e o do rebaixamento "
               "(os 4 últimos; a RSSSF não tem os resultados: \"relegated: Al-Jazeera and Al-Yarmouk\")",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols: só o resultado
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
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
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


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997, quando a RSSSF não tem a página)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"], "obs": "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": "", "secao": "Final Table"} for k, (n, jg, pt) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    for j in rj:   # a data de antes do conserto da janela do ano (2002/03): só a ordem dos ids
        if F.ler_rsssf.data_ordem(j["data"], tp):
            j["data_ordem"] = F.ler_rsssf.data_ordem(j["data"], tp)
    for j in rj:   # D-246: o dia com "?" na página fica, com a nota (explicacoes.DATA_INCERTA)
        if (tp, j["data"], j["mandante"], j["visitante"]) in DATA_INCERTA:
            j["obs"].append(f"data incerta (a página: {j['data'][8:]}/{j['data'][5:7]}?)")
    n_entre = sum(1 for j in rj if j.get("entre"))
    if n_entre:
        r["obs"].append(f"{n_entre} jogos sem data: a rodada da RSSSF dá só o intervalo de dias (\"Round 1 [Apr 20-22]\"; "
                        "regra D-228, 25/12/2026: \"data entre ...\" na observação do jogo)")
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data", "hora")}
            if "data" in muda:   # a data de antes ordena os ids (não mudam)
                j["data_ordem"] = j["data"]
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    if tab_liga and all(x["jogos"] for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (de 2018/19 a 2024/25 ela fecha a tabela final sem erro e o ogol não); o ogol
    # fica para conferir e para 2025/26 (a RSSSF ainda sem os jogos)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # 2025/26: o que falta no ogol, pela matriz da Wikipédia
        tem = {(j["mandante"], j["visitante"]) for j in og}
        faltam = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp,
                          obs=["o ogol não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"])
                  for (m, v), (gm, gv) in F.wiki_resultados(tp).items() if (m, v) not in tem]
        if len(og) + len(faltam) <= esperados:
            og = og + faltam
            if faltam:
                r["obs"].append(f"{len(faltam)} jogo(s) que o ogol não tem, pela matriz da Wikipédia (sem a data)")
    if og:
        liga, r["fonte_jogos"] = og, "ogol"
        if esperados and len(og) < esperados and rj:   # o jogo que falta (ou está sem placar) no ogol vem da RSSSF
            tem = {id(x) for x in casar(og, rj).values()}
            falta = [j for j in rj if id(j) not in tem]
            if len(og) + len(falta) <= esperados:
                liga = og + falta
                for j in falta:
                    j["obs"].append("o ogol não tem o placar deste jogo: entra pela RSSSF")
                if falta:
                    r["obs"].append(f"{len(falta)} jogo(s) sem placar no ogol entraram pela RSSSF")
    elif rj:   # o desempate do título (extra) entra depois, com a liga de qualquer fonte
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
        if any(j.get("cruzada") for j in rj):
            r["obs"].append(f"{sum(1 for j in rj if j.get('cruzada'))} jogo(s) só na tabela de confrontos da RSSSF (sem a data)")
    elif F.wiki_resultados(tp):   # 1979/80, 1989/90, 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    for o in F.ogol_sem_placar(tp):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((tp, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA" and not any((j["mandante"], j["visitante"]) == (o["mandante"], o["visitante"])
                                                    and j["fonte"] == "RSSSF" for j in liga):
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # jogo do ogol com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] != "ogol":
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None}
    liga = com_soccerway(tp, liga, r, tab0)
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1986/87, 1992/93: três e quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, 1974/75 e 1975/76, ou os dois virados, 1981/82):
    # se os mandos da lista não batem com a matriz nos dois jogos e outra combinação (um jogo em cada mando) bate, fica ela
    if r["fonte_jogos"] == "RSSSF" and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("awd"):
                por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        viradas = 0

        def placar(j, a):   # o placar do jogo com o `a` como mandante
            return (j["gm"], j["gv"]) if j["mandante"] == a else (j["gv"], j["gm"])

        for jj in por_par.values():
            if len(jj) != 2:
                continue
            a, b = sorted({jj[0]["mandante"], jj[0]["visitante"]})
            w_ab, w_ba = wr.get((a, b)), wr.get((b, a))
            if w_ab is None or w_ba is None:
                continue
            atual = [(j["mandante"], j["visitante"]) for j in jj]
            if all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            for casa_a in (jj[0], jj[1]):   # o jogo que fica com o `a` em casa
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                if placar(casa_a, a) == w_ab and placar(fora_a, b) == w_ba:
                    for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                        if jg["mandante"] != mand:
                            pm = placar(jg, mand)
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                            jg["obs"].append("mando pela matriz de resultados da Wikipédia (a lista da RSSSF não diz o mando)")
                            viradas += 1
                    break
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    idx = casar(liga, rj)
    # onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas
    if r["fonte_jogos"] == "ogol" and rj and wr:
        for j in liga:
            x = idx.get(id(j))
            w = wr.get((j["mandante"], j["visitante"]))
            if (j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido") or not x or x.get("awd") or w is None
                    or (x["gm"], x["gv"]) != w or w == (j["gm"], j["gv"])):
                continue
            antes = (j["gm"], j["gv"])
            j["gm"], j["gv"] = w
            j["corrigido"] = True
            j["obs"].append(f"placar da RSSSF e da Wikipédia ({w[0]}-{w[1]}; o ogol dá {antes[0]}-{antes[1]})")
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): placar da RSSSF e da Wikipédia "
                            f"(o ogol dá {antes[0]}-{antes[1]})")
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado
            trocou = False
            for j in liga:
                if j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido"):
                    continue
                x = idx.get(id(j))
                cands = ([((x["gm"], x["gv"]), "RSSSF")] if x else []) + \
                    ([(wr[(j["mandante"], j["visitante"])], "Wikipédia")] if (j["mandante"], j["visitante"]) in wr else [])
                for placar, fonte in cands:
                    if placar == (j["gm"], j["gv"]):
                        continue
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = placar
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da {fonte} ({placar[0]}-{placar[1]}; o ogol dá {antes[0]}-{antes[1]}): a tabela "
                                        "da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da {fonte} (o ogol dá {antes[0]}-{antes[1]})")
                        break
                    j["gm"], j["gv"] = antes
    # data da RSSSF nos jogos do ogol quando difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"]:
                continue
            fora = not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)")
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia (2014): fica a
        # data da RSSSF, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"]:
                continue
            dobra = any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
            livre = all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"]))
            if dobra and livre:
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']}, quando um dos clubes tem outro jogo)")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro "
                            "jogo do clube)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data, 2024/25): fica a
        # do ogol, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        for j in liga:
            x = outro.get(id(j))
            if not x or not x["data"] or not j["data"] or x["data"] == j["data"]:
                continue
            if any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"])) and \
                    all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"])):
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data do ogol (a RSSSF dá {j['data']}, quando um dos clubes tem outro jogo)")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: data do ogol ({x['data']}; a RSSSF dá {j['data']})")
                j["data"] = x["data"]
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    if rj and og:
        outro = casar(liga, rj)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, dif)
    # placares que ficam x a matriz de resultados da Wikipédia
    if wr and liga and r["fonte_jogos"] != "Wikipédia":
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    liga += extra
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (1972, 1977, 1996/97)
        r["fonte_jogos"] = "RSSSF"
    # autores e público da RSSSF também nos jogos do ogol (o jogo casado, com o mesmo placar)
    idx = casar(liga, rj)
    for j in liga:
        x = idx.get(id(j))
        if j["fonte"] == "ogol" and x and (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            j["autores"] = j["autores"] or x["autores"]
            j["publico"] = j["publico"] or x["publico"]
            j["gols_texto"] = j.get("gols_texto") or x.get("gols_texto", "")
    # autores (RSSSF)
    for j in liga:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: {r['fonte_tabela']} {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def _erros(liga: list[dict], tab0: dict, pv: int) -> int:
    calc = tabela(liga, pv)
    return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
               for k, q in (("jogos", "jogos"), ("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))


def com_soccerway(tp: str, liga: list[dict], r: dict, tab0: dict) -> list[dict]:
    """O Soccerway (fontes.soccerway, 2010/11 a 2012/13; pendências de fonte de 25/12/2026) nos jogos da temporada:
    - sem jogos em outra fonte (2010/11, a RSSSF só tem a tabela): os jogos do Soccerway, com a conferência do que falta
      contra a tabela da RSSSF;
    - nos jogos que já existem (RSSSF em 2012/13, matriz da Wikipédia em 2011/12), casados pelo mesmo mando e placar ou
      pelo mesmo resultado com o mando trocado (o par repetido com o mesmo resultado no Soccerway não casa: não dá para
      saber qual é qual): a data e a rodada que faltam; a data das rodadas de DATA_SOCCERWAY; o mando do Soccerway onde a
      RSSSF repete o mando nos dois jogos do par; o placar do Soccerway só quando a tabela da RSSSF fecha com ele; os
      jogos que faltam na matriz da Wikipédia (2011/12), quando o par não tem os dois jogos."""
    sw = F.soccerway(tp)
    if not sw:
        return liga
    pv, esp = r["pv"], r["esperados"]
    if r["fonte_jogos"] == "nenhuma":
        r["fonte_jogos"] = "Soccerway"
        for s in sw:
            s["obs"].append("do Soccerway (a RSSSF só tem a tabela)")
        r["obs"].append(f"{len(sw)} jogos do Soccerway (a RSSSF só tem a tabela; a página do Soccerway só mostra os últimos "
                        "jogos da temporada)")
        if tab0 and pv and esp and len(sw) < esp:
            calc = tabela(sw, pv)
            resto = {c: {k: x[q] - calc[c][k] for k, q in (("jogos", "jogos"), ("vitorias", "v"), ("empates", "e"),
                                                            ("derrotas", "d"), ("gols_pro", "gp"), ("gols_contra", "gc"))}
                     for c, x in tab0.items()}
            cabe = all(v >= 0 for x in resto.values() for v in x.values()) and \
                sum(x["jogos"] for x in resto.values()) == 2 * (esp - len(sw))
            pares = {(s["mandante"], s["visitante"]) for s in sw}
            faltam = sorted((a, b) for a in tab0 for b in tab0 if a != b and (a, b) not in pares)
            r["obs"].append(f"faltam {esp - len(sw)} jogos (os primeiros da temporada, que a página do Soccerway não mostra: "
                            + ", ".join(f"{a} x {b}" for a, b in faltam) + "); "
                            + ("o que falta a cada clube na tabela da RSSSF cabe neles (nenhum clube passa da tabela)" if cabe
                               else "os jogos do Soccerway não cabem na tabela da RSSSF"))
        return list(sw)
    regras = DATA_SOCCERWAY.get(tp, {})
    jl = [j for j in liga if j["fase"] == "Liga"]
    rep = Counter((s["mandante"], s["visitante"], s["gm"], s["gv"]) for s in sw)
    ambiguos = [s for s in sw if rep[(s["mandante"], s["visitante"], s["gm"], s["gv"])] > 1]
    amb = {id(s) for s in ambiguos}
    casado, usados = {}, set()
    for passo in ("igual", "mando", "placar"):
        for s in sw:
            if id(s) in casado or id(s) in amb:
                continue
            if passo == "igual":
                cand = [j for j in jl if (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (s["mandante"], s["visitante"], s["gm"], s["gv"])]
            elif passo == "mando":
                cand = [j for j in jl if (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (s["visitante"], s["mandante"], s["gv"], s["gm"])]
            else:
                cand = [j for j in jl if (j["mandante"], j["visitante"]) == (s["mandante"], s["visitante"])]
            cand = [j for j in cand if id(j) not in usados]
            if len(cand) == 1:
                casado[id(s)] = (cand[0], passo)
                usados.add(id(cand[0]))
    n_par = Counter(frozenset((j["mandante"], j["visitante"])) for j in jl)
    mesmo_mando = Counter((j["mandante"], j["visitante"]) for j in jl)
    ok = dif = d_ig = d_dif = 0
    for s in sw:
        if id(s) not in casado:
            continue
        j, passo = casado[id(s)]
        if passo == "placar" and not j.get("awd") and tab0 and pv and r["fonte_jogos"] == "Wikipédia":
            antes = (j["gm"], j["gv"])
            e0 = _erros(liga, tab0, pv)
            j["gm"], j["gv"] = s["gm"], s["gv"]
            if _erros(liga, tab0, pv) < e0:
                j["corrigido"] = True
                j["obs"].append(f"placar do Soccerway ({s['gm']}-{s['gv']}; a matriz da Wikipédia dá {antes[0]}-{antes[1]}): "
                                "a tabela da RSSSF fecha com ele")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar do Soccerway ({s['gm']}-{s['gv']}; a matriz da "
                                f"Wikipédia dá {antes[0]}-{antes[1]}), com o qual a tabela da RSSSF fecha")
            else:
                j["gm"], j["gv"] = antes
        if passo == "placar" and j.get("awd") and (j.get("campo") == (s["gm"], s["gv"])
                                                    or f"originally {s['gm']}-{s['gv']}" in (j.get("obs_fonte") or "")):
            ok += 1   # o jogo dado: o Soccerway tem o placar de campo, o mesmo da RSSSF
            j["obs"].append(f"o Soccerway dá {s['gm']}-{s['gv']}, o placar de campo")
        elif passo == "placar" and (j["gm"], j["gv"]) != (s["gm"], s["gv"]):
            dif += 1
            j["obs"].append(f"o Soccerway dá {s['gm']}-{s['gv']}")
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Soccerway {s['gm']}-{s['gv']})")
        else:
            ok += 1
        if passo == "mando":
            if r["fonte_jogos"] == "RSSSF" and mesmo_mando[(j["mandante"], j["visitante"])] == 2:
                j["obs"].append(f"mando do Soccerway (a RSSSF dá o {j['mandante']} em casa nos dois jogos do par)")
                r["obs"].append(f"{s['mandante']} x {s['visitante']} ({s['data']}): mando do Soccerway (a RSSSF dá o "
                                f"{j['mandante']} em casa nos dois jogos)")
                j.update(mandante=s["mandante"], visitante=s["visitante"], gm=s["gm"], gv=s["gv"])
            else:
                j["obs"].append(f"o Soccerway dá o {s['mandante']} em casa ({s['mandante']} {s['gm']}-{s['gv']} {s['visitante']})")
        if j.get("rodada") is None and s["rodada"]:
            j["rodada"] = s["rodada"]
        if j["rodada"] in regras:
            if j["data"] != s["data"]:
                j["obs"].append(f"data do Soccerway (a RSSSF dá {j['data']}: {regras[j['rodada']]})")
                j["data"] = s["data"]
        elif not j["data"] and s["data"]:
            j["data"] = s["data"]
            j["obs"] = [o.replace(" (sem a data)", "") for o in j["obs"]] + ["data do Soccerway"]
        elif j["data"]:
            if j["data"] == s["data"]:
                d_ig += 1
            else:
                d_dif += 1
                j["obs"].append(f"o Soccerway dá {s['data']}")
    n_regra = sum(1 for j in jl if j["rodada"] in regras and any("data do Soccerway (a RSSSF" in o for o in j["obs"]))
    if n_regra:
        rods = " e ".join(str(x) for x in sorted(regras))
        r["obs"].append(f"rodadas {rods}: {n_regra} jogos com a data do Soccerway ({next(iter(regras.values()))})")
    for j in jl:   # a rodada da regra sem jogo no Soccerway: sem a data
        if j["rodada"] in regras and id(j) not in usados and j["data"]:
            j["obs"].append(f"sem a data ({regras[j['rodada']]})")
            j["data"] = None
    # os pares repetidos com o mesmo resultado no Soccerway: a data na observação
    por_par = defaultdict(list)
    for s in ambiguos:
        por_par[(s["mandante"], s["visitante"], s["gm"], s["gv"])].append(s)
    for (m, v, gm, gv), ss in por_par.items():
        datas = " e ".join(x["data"] for x in ss)
        for j in jl:
            if frozenset((j["mandante"], j["visitante"])) == frozenset((m, v)) and id(j) not in usados:
                j["obs"] = [o.replace(" (sem a data)", "") for o in j["obs"]]
                j["obs"].append(f"sem a data: o Soccerway dá os dois jogos do par com o {m} em casa e {gm}-{gv} ({datas}); não "
                                "dá para saber qual é qual")
    # jogos que faltam na matriz da Wikipédia (o par sem os dois jogos)
    if r["fonte_jogos"] == "Wikipédia" and esp:
        novos = [s for s in sw if id(s) not in casado and id(s) not in amb and n_par[frozenset((s["mandante"], s["visitante"]))] < 2
                 and not mesmo_mando[(s["mandante"], s["visitante"])]]
        if novos and len(jl) + len(novos) <= esp:
            for s in novos:
                s["obs"].append("a matriz da Wikipédia não tem o jogo: do Soccerway")
            liga = liga + novos
            r["obs"].append(f"{len(novos)} jogo(s) que a matriz da Wikipédia não tem, pelo Soccerway: "
                            + "; ".join(f"{s['mandante']} {s['gm']}-{s['gv']} {s['visitante']} ({s['data']})" for s in novos))
    com_data = sum(1 for s in sw if id(s) in casado)
    if r["fonte_jogos"] == "Wikipédia":
        r["obs"] = [o.replace("), sem a data", "); a data e a rodada pelo Soccerway, onde ele tem o jogo") for o in r["obs"]]
    r["conf"]["Soccerway"] = (ok, dif)
    r["obs"].append(f"Soccerway (a página só mostra os {len(sw)} últimos jogos): {com_data} jogos casados"
                    + (f"; data igual à da RSSSF em {d_ig}, diferente em {d_dif}" if d_ig or d_dif else ""))
    return liga


def jogador(nome: str) -> str:
    """A grafia que fica para o jogador (explicacoes.NOME_JOGADOR)."""
    return NOME_JOGADOR[nome][0] if nome in NOME_JOGADOR else nome


def repescagem(tp: str) -> dict[str, str]:
    """O perdedor da "Relegation Playoff" da página da RSSSF (a seção depois da tabela) -> a nota com a prova. "A w/o B":
    o A venceu (o B não jogou, "dns")."""
    t = F.ler_rsssf.texto(tp)
    m = re.search(r"(?m)^Relegation Play-?off(.*)$", t)
    if not m:
        return {}
    cab = m.group(0).strip()
    saida = {}
    for ln in t[m.end():].split("\n\n\n")[0].strip("\n").splitlines():
        j, w = F.ler_rsssf.JOGO.match(ln), F.ler_rsssf.AWD.match(ln)
        if j:
            a, b, ga, gb, resto = clube(j.group(1), tp), clube(j.group(4), tp), int(j.group(2)), int(j.group(3)), j.group(5)
            pen = re.search(r"(\d+)-(\d+)\s*pen", resto)
            if ga == gb and pen:
                ga, gb = int(pen.group(1)), int(pen.group(2))
            if ga == gb or not a or not b:
                continue
            venc, perd = (a, b) if ga > gb else (b, a)
        elif w and "w/o" in ln:
            venc, perd = clube(w.group(1), tp), clube(w.group(2), tp)
            if not venc or not perd:
                continue
        else:
            continue
        linha = re.sub(r"\s+", " ", ln.strip())
        saida[perd] = f"perdeu a repescagem para o {venc} (RSSSF: \"{cab} {linha}\")"
    return saida


def artilheiro(tp: str, soma: list[tuple[str, str, int]] | None) -> tuple[list[dict], str]:
    """O artilheiro pela D-75: as fontes que dão o mesmo jogador com os mesmos gols, entre a soma dos gols com autor
    (soma: [(jogador, clube, gols)] dos que dividem o 1º lugar; None quando a soma não vale), a lista "Topscorers" da
    RSSSF (o 1º, só quando não há empate) e o top_goalscorer da Wikipédia en. Devolve as linhas e o texto das fontes."""
    fontes = []
    if soma and len(soma) == 1:
        fontes.append(("soma dos gols com autor", soma[0][0], soma[0][1], soma[0][2]))
    r = F.rsssf_artilheiro(tp)
    if r:
        fontes.append(("lista de artilheiros da RSSSF", jogador(r[0]), clube(r[1], tp) or "", r[2]))
    w = F.wiki_artilheiro(tp)
    if w:
        fontes.append(("Wikipédia en (top_goalscorer)", w[0], w[1], w[2]))
    # D-324 (02/01/2027, RC5-647): a soma dos autores da RSSSF e a lista de artilheiros da mesma página da RSSSF são uma
    # fonte só (não se conferem); a soma só fica com outra lista (a Wikipédia en)
    mesma = {"soma dos gols com autor", "lista de artilheiros da RSSSF"}
    for i in range(len(fontes)):
        bate = [f for f in fontes[i + 1:] if f[3] == fontes[i][3] and F.mesmo_jogador(f[1], fontes[i][1]) and
                {f[0], fontes[i][0]} != mesma]
        if bate:
            nome, cl = fontes[i][1], fontes[i][2] or next((f[2] for f in bate if f[2]), "")
            junto = [f for f in fontes if f not in bate and f is not fontes[i] and f[3] == fontes[i][3] and
                     F.mesmo_jogador(f[1], fontes[i][1])]
            return [{"temporada": tp, "jogador": nome, "clube": cl, "gols": fontes[i][3],
                     "fonte": " e ".join([fontes[i][0]] + [f[0] for f in bate]) + " (D-324)" +
                              "".join(f"; {f[0]} também dá {f[3]} (a mesma página dos jogos)" for f in junto)}], ""
    # D-324, 3 (D-253): a soma (95% dos gols com autor e a temporada com todos os jogos) e uma lista de outra página dão
    # o mesmo jogador com outro número: fica a soma, com as outras fontes na fonte
    if soma and len(soma) == 1:
        outras = [f for f in fontes[1:] if f[0] not in mesma and F.mesmo_jogador(f[1], soma[0][0])]
        if outras:
            iguais = [f for f in fontes[1:] if f[0] in mesma and f[3] == soma[0][2]]
            return [{"temporada": tp, "jogador": soma[0][0], "clube": soma[0][1], "gols": soma[0][2],
                     "fonte": "soma dos gols com autor" +
                              "".join(f" e {f[0]} (a mesma página dos jogos)" for f in iguais) + "; " +
                              "; ".join(f"{f[0]} dá {f[3]} (\"{f[1]}\")" for f in outras) +
                              ": o mesmo jogador, fica a soma, que cobre 95% (D-324, D-253)"}], ""
    return [], "; ".join(f"{f[0]}: {f[1]} {f[3]}" for f in fontes)


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": jogador(re.sub(r"\s+", " ", nome).strip(" .,'")), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    publicadas = [(("Liga", ""), x) for x in tab]
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for (f, g), x in publicadas]
    obs_linha = {}
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]] = "co-campeão (título dividido; D-07)"
    ordem = list(tab)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    perdeu = repescagem(tp) if r["fonte_tabela"] == "RSSSF" else {}
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        if x["clube"] in perdeu and re.search(r"(?i)play-?off", nota):   # "Relegation Playoff" na linha da tabela
            caiu = True
            obs_linha[x["clube"]] = "rebaixado: " + perdeu[x["clube"]]
        if x["clube"] in REBAIXADO.get(tp, {}):
            caiu = True
            obs_linha[x["clube"]] = "rebaixado: " + REBAIXADO[tp][x["clube"]]
        if x["clube"] in NOTA_LINHA.get(tp, {}):
            obs_linha[x["clube"]] = "; ".join(o for o in (obs_linha.get(x["clube"]), NOTA_LINHA[tp][x["clube"]]) if o)
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # o desempate do título
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return "pontos corridos (só os dois primeiros, com os jogos e os pontos)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp == "1998":
        s += " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    nome = "Jordanian Pro League" if tp >= "2020/21" else "Jordan League"   # os títulos dos artigos da Wikipédia
    return f"{nome} {tp}"


def _chave_grafia(nome: str) -> str:
    """A chave da grafia: sem acento, apóstrofo, hífen, espaço e ponto, em minúsculas ("Ala'a Ibrahim" = "Alaa Ibrahim")."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'`´\-.]", "", s)


def juntar_grafias(res: list[dict]) -> None:
    """D-313 (02/01/2027; RC5-593): as grafias do mesmo jogador (a mesma _chave_grafia) no mesmo clube viram uma só no
    gols.csv, na mesma temporada e nas temporadas seguidas da lista em que ele marcou pelo clube (uma cadeia); a que fica
    é a mais usada no clube (no empate, a mais usada na cadeia, depois a ordem alfabética). Temporadas não seguidas ficam
    separadas (na dúvida, D-313). A soma do artilheiro já juntava essas grafias por dentro; agora o gols.csv bate com ela
    (2004/05: "Ala'a Ibrahim" 10 e "Alaa Ibrahim" 4 = 14)."""
    pos = {r["tp"]: i for i, r in enumerate(res)}
    uso = defaultdict(lambda: defaultdict(Counter))   # (clube, chave) -> temporada -> grafia -> gols
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"]:
                    uso[(g["clube"], _chave_grafia(g["jogador"]))][r["tp"]][g["jogador"]] += 1
    troca_: dict[tuple, str] = {}   # (temporada, clube, grafia) -> a grafia que fica
    for (cl, _), por in uso.items():
        if len({n for c in por.values() for n in c}) < 2:
            continue
        no_clube = sum(por.values(), Counter())
        tps = sorted(por, key=pos.get)
        cadeias = [[tps[0]]]
        for t in tps[1:]:
            if pos[t] == pos[cadeias[-1][-1]] + 1:
                cadeias[-1].append(t)
            else:
                cadeias.append([t])
        for cad in cadeias:
            cnt = sum((por[t] for t in cad), Counter())
            if len(cnt) < 2:
                continue
            fica = min(cnt, key=lambda n: (-no_clube[n], -cnt[n], n))
            for t in cad:
                for n in por[t]:
                    if n != fica:
                        troca_[(t, cl, n)] = fica
    for r in res:
        n = 0
        for j in r["jogos"]:
            for g in j["gols"]:
                novo = troca_.get((r["tp"], g["clube"], g["jogador"]))
                if novo:
                    g["jogador"] = novo
                    n += 1
        if n:
            ex = sorted({f"{a} -> {b}" for (t, _, a), b in troca_.items() if t == r["tp"]})
            r["obs"].append(f"{n} gol(s) com a grafia do jogador unificada no clube (D-313: {'; '.join(ex)})")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in lista() if not so or o["temporada"] in so]
    juntar_grafias(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    art_sem = []   # as temporadas com artilheiro de uma fonte só ou de fontes que não batem (fica sem, D-75)
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("sem_placar"):
                    obs.append("a RSSSF dá só o vencedor (\"+:-\"), sem placar: fica 3-0, o placar dos jogos dados da época")
                if not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            # D-228: o jogo com intervalo de datas fica sem data no pacote (o 1º dia só serviu para a ordem e o id)
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": None if j.get("entre") else j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        # a soma dos gols com autor vale como fonte com 95% dos gols e a temporada com todos os jogos da liga (em 1996/97 o
        # pacote só tem o desempate); as grafias que só mudam no apóstrofo, no hífen ou no espaço são a mesma, no mesmo
        # clube (2004/05: "Ala'a Ibrahim" e "Alaa Ibrahim", Al-Wehdat)
        soma = None
        n_liga_ed = sum(1 for j in jogos if j["fase"] == "Liga")
        if gols_ed and autores_ed >= 0.95 * gols_ed and r["esperados"] and n_liga_ed >= r["esperados"]:
            por, grafia = Counter(), defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        k = (re.sub(r"[\s'\-]", "", g["jogador"]).lower(), g["clube"])
                        por[k] += 1
                        grafia[k][g["jogador"]] += 1
            if por:
                topo = max(por.values())
                soma = [(grafia[k].most_common(1)[0][0], k[1], topo) for k, n in por.items() if n == topo]
        linhas_art, sem = artilheiro(tp, soma)
        for a_ in linhas_art:
            a_["fonte"] = a_["fonte"].replace("soma dos gols com autor", f"soma dos gols com autor ({autores_ed} de {gols_ed})")
        ar_l.extend(linhas_art)
        if sem and not linhas_art:
            art_sem.append((tp, sem))
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = next((x["temporada"] for x in lista() if int(x["temporada"][:4]) == int(e["primeira"][:4])), None)
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if tp and clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(tp[:4])))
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
        "slug": "jor-1", "nome": "Campeonato Jordaniano", "nome_curto": "Jordaniano", "tipo": "liga", "nivel": 1,
        "pais": "JOR", "pais_nome": "Jordânia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Jordaniano",
        "menu_painel": "Jordânia · 1ª divisão", "do_painel": "do Campeonato Jordaniano", "o_painel": "o Campeonato Jordaniano",
        "observacao": "liga nacional desde 1944 (Jordan League e, desde 2020, Jordanian Pro League); de 1944 a 1966 só os "
                      "campeões"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "JOR", "nome": "Jordânia", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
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
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes, {len(ar_l)} artilheiros")
    for tp, sem in art_sem:
        print("  sem artilheiro (D-75):", tp, "|", sem)
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
