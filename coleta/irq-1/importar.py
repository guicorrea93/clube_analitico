"""Monta o pacote do Campeonato Iraquiano (irq-1) em data/coleta/irq-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 22/12/2026 (opção A: a liga nacional, de 1974/75 a 2025/26), em duas
  partes: a 1 com as 42 temporadas de tabela única (com a de 2000/01, cuja liga é a fase final), a 2 com as 11 em fases
  (PARTE_2, montadas pelo parte2.py). Campeão: a lista da RSSSF (campeoes.py); vice: o 2º da tabela (ou o finalista).
  Sem campeão: as abandonadas (1984/85, 2002/03, 2003/04, 2013/14, 2019/20 e 2020), com a tabela no momento do abandono.
  A temporada é a escrita ("1974/75"; "2020").
- Jogos: do ogol de 2018/19 em diante (a RSSSF completa os que faltam, confere os placares, dá a data quando a do ogol é
  a do dia seguinte e os autores dos gols); antes, da RSSSF: as rodadas (com a data) e a tabela de confrontos (sem a data),
  juntas (fontes.rsssf_jogos); 1979/80 e 1989/90 pela lista da RSSSF com os dois jogos do par numa linha (lida desde
  25/12/2026; antes vinham da matriz da Wikipédia, sem a data); sem jogos na RSSSF nem no ogol (2011/12), a matriz de
  resultados da Wikipédia, sem a data.
- D-228 (25/12/2026): jogo sob um cabeçalho de vários dias ("Round 1 [Oct 3, 4]", "[Jan 12-13]") fica sem data, com
  "data entre ..." na observação; o 1º dia fica só por dentro, para a ordem e os ids (1975/76, 1991/92 e 2004/05).
- D-259 (30/12/2026): o jogo suspenso e completado depois é um jogo só, com o placar final, a data do início e
  "suspenso em ... e completado em ..." (explicacoes.SUSPENSO: 2010/11 e 2017/18); a ordem e o id pela data de antes.
- Autores dos gols: os da RSSSF e, de 2023/24 em diante, os das rodadas do transfermarkt (autores_tm; só onde os gols
  somam o placar, lado a lado; pendência de fonte de 25/12/2026).
- Classificação: a tabela final da RSSSF (a da Wikipédia quando a RSSSF não tem), com o campeão em cima; os excluídos no
  meio da temporada ("-.", 1990/91) no fim.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Recado 3 da revisão (02/01/2027): grafias do mesmo jogador juntas (juntar_grafias, D-313, RC5-644, o modelo do
  jor-1); artilheiro pela D-324 (RC5-647: a soma dos autores da RSSSF mais a lista de artilheiros da mesma página é uma
  fonte só; 2005/06, 2009/10 e 2010/11 pela Wikipédia en); datas de clube com dois jogos no dia (explicacoes.
  DATA_MESMO_DIA, RC5-648); 1977/78: o "[Oct 289" lido como 28/10 (o jogo que faltava, 197778-0091, e a 5ª rodada) e três
  jogos com o mando da matriz da Wikipédia, que fecham a tabela da RSSSF.

Uso: python coleta/irq-1/importar.py [temporada ...]   (ex.: 1974/75 2020)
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
from clubes_irq import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_2F, AWD, AWD_SEM_GOLS, DATA_MESMO_DIA, JOGO_CORRIGE, JOGO_DA, LINHA_CORRIGE,  # noqa: E402
                         PLACAR_MATRIZ, REPESCAGEM_PERDEU, SUSPENSO, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "irq-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
# pontos por vitória quando a tabela não deixa ver (1994/95: bônus por vitória por 3 gols ou mais, entre colchetes na
# tabela da RSSSF: o bônus fica como ajuste de pontos)
PONTOS_VITORIA = {"1994/95": 3}
# as temporadas em fases (grupos regionais e fase final): parte 2 da coleta (parte2.py)
PARTE_2 = {"1988/89", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08", "2008/09", "2009/10", "2010/11",
           "2014/15", "2015/16"}
TEXTO_TEMPORADA = {
    "1974/75": "primeira temporada da liga nacional de clubes (criada em 18/08/1974); a RSSSF não dá as datas dos jogos",
    "1990/91": "no meio da temporada, os três clubes do Ministério da Defesa (Al-Tayaran, Al-Jaish e Al-Bahri) foram "
               "dissolvidos depois da Guerra do Golfo (o Al-Tayaran voltou como Al-Quwa Al-Jawiya) e o Erbil desistiu "
               "pelas revoltas de 1991 (os 4 jogos que faltavam do primeiro turno dados 0-3); a seleção sub-19 entrou no "
               "segundo turno; os excluídos ficam no fim da classificação (RSSSF: sem posição)",
    "1992/93": "três turnos (69 rodadas); depois da rodada 46, Al-Tijara, Al-Amana, Al-Shabab, Al-Salam e Al-Dawr Al-Ahli "
               "deram a vaga a Al-Umal, Nasiriya, Diyala, Karbala e Sulaymaniya, que ficaram com a campanha deles (RSSSF: "
               "\"includes record\"); os cinco que saíram não têm linha na classificação",
    "1994/95": "bônus de pontos por vitória por 3 gols ou mais de diferença (RSSSF: entre colchetes; fica como ajuste de "
               "pontos); a liga reduzida a 12 clubes: os 12 de baixo rebaixados, sem promovidos",
    "1988/89": "quatro grupos regionais (a RSSSF só tem os resultados do grupo de Bagdá; dos outros, os classificados e os "
               "participantes) e uma fase nacional em Bagdá (dois grupos de turno único, semifinais, 3º lugar e final); no "
               "grupo de Bagdá, empate ia para a prorrogação e os pênaltis, e a vitória por 2 gols ou mais valia 3 pontos, a "
               "por 1 gol ou na prorrogação 2 e a nos pênaltis 1 (a tabela da RSSSF separa as vitórias e os empates: aqui "
               "eles vêm somados e os pênaltis ficam no jogo)",
    "2000/01": "a liga é a fase final (\"Final Stage\", 16 clubes); a fase de classificação antes dela (\"Qualifying "
               "Stage\", aberta a todos os clubes do país, de setembro a dezembro de 2000) fica fora, como a repescagem",
    "2003/04": "só a primeira fase (4 grupos) foi jogada: o campeonato foi abandonado em maio de 2004 (RSSSF: \"presumably "
               "none of the missing matches was played\")",
    "2005/06": "a disputa do 3º lugar (Erbil x Al-Quwa Al-Jawiya) foi cancelada (o Al-Quwa Al-Jawiya foi desclassificado)",
    "2007/08": "o melhor 2º da fase de elite saiu de uma repescagem de três (Al-Quwa Al-Jawiya, Al-Najaf e Karbala), com "
               "um jogo de desempate (Al-Quwa Al-Jawiya 1-1 Al-Najaf, 8-7 nos pênaltis), jogado no mesmo dia, logo depois "
               "do jogo da 3ª rodada entre os dois (RSSSF: \"extra time match round 3\")",
    "2009/10": "a rodada de acesso de dezembro de 2009 (seis clubes por duas vagas) fica fora, como a repescagem; na "
               "primeira fase, clubes que saíram nas rodadas 12 e 13 voltaram depois (RSSSF)",
    "2015/16": "o Duhok desistiu no meio da primeira fase (os dois últimos jogos dele anulados; RSSSF: sem posição)",
    "1993/94": "a seleção sub-19 do Iraque jogou no lugar do Babil numa parte da temporada (RSSSF: os jogos com \"*\")",
    "1979/80": "jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o "
               "primeiro clube em casa no 1º jogo)",
    "1989/90": "jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o local "
               "na observação quando a RSSSF o dá); dois jogos sem a data (\"date ?\")",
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
    if not tab or all(x.get("v") is None for x in tab):
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            # o placar que só fica (o mesmo do ogol) também trava o jogo: as trocas pela tabela não mexem nele
            mudou = any(j[k] != v for k, v in muda.items())
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if mudou else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if mudou else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    if tab_liga and all(x["jogos"] for x in tab_liga):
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
    elif rj or extra:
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
        d = JOGO_DA.get((tp, o["mandante"], o["visitante"], o["data"]))
        if d and o["resultado"] == "DA":   # revisão de 30/12/2026 (IRQ1-004): no fim da temporada (os ids não mudam)
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                hora=F._hora(o["data"], o.get("hora")), rodada=o.get("rodada"), awd=d["awd"],
                                corrigido=True, no_fim=True, obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}): " + d["motivo"])
    # jogo do ogol com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] != "ogol":
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    # o jogo do mesmo par com a data mais perto (revisão de 30/12/2026, IRQ1-003: em 2024/25 a RSSSF põe o Naft Al-Basra
    # em casa nos dois jogos contra o Al-Najaf, e o 0-3 dado da rodada 33 caía também no 0-0 da rodada 11)
    def _dist(a, b):
        return abs((date.fromisoformat(a["data"]) - date.fromisoformat(b["data"])).days) if a["data"] and b["data"] else 999

    for x in (x for x in rj if x["awd"]):
        mesmos = [j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])]
        alvo = min(mesmos, key=lambda j: (j is not x, _dist(j, x))) if mesmos else None
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1986/87, 1992/93: três e quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, 1974/75 e 1975/76, ou os dois virados, 1981/82):
    # se os mandos da lista não batem com a matriz nos dois jogos e outra combinação (um jogo em cada mando) bate, fica ela
    # o par com o mesmo clube em casa nos dois jogos na lista da RSSSF, onde o ogol (na mesma data) e a matriz da Wikipédia
    # põem o outro clube em casa num deles: fica o mando das duas (revisão de 30/12/2026, IRQ1-003 e IRQ1-008: 2024/25)
    if r["fonte_jogos"] == "RSSSF" and og_conf and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("mando_nb"):
                por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        perto = lambda x, j: x["data"] and j["data"] and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1
        for jj in por_par.values():
            if len(jj) != 2 or (jj[0]["mandante"], jj[0]["visitante"]) != (jj[1]["mandante"], jj[1]["visitante"]):
                continue
            m_, v_ = jj[0]["mandante"], jj[0]["visitante"]
            for j in jj:
                virado = [x for x in og_conf if (x["mandante"], x["visitante"]) == (v_, m_) and perto(x, j)]
                igual = [x for x in og_conf if (x["mandante"], x["visitante"]) == (m_, v_) and perto(x, j)]
                if j.get("awd") or len(virado) != 1 or igual or (virado[0]["gm"], virado[0]["gv"]) != (j["gv"], j["gm"]) \
                        or wr.get((v_, m_)) != (j["gv"], j["gm"]):
                    continue
                j.update(mandante=v_, visitante=m_, gm=j["gv"], gv=j["gm"], inverte_autores=True)
                j["obs"].append(f"mando do ogol e da matriz de resultados da Wikipédia (a lista da RSSSF põe o {m_} em casa "
                                "nos dois jogos)")
                r["obs"].append(f"{v_} x {m_} ({j['data']}): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o "
                                f"{m_} em casa nos dois jogos)")
                break
    if r["fonte_jogos"] == "RSSSF" and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("awd") and not j.get("mando_nb"):   # 1979/80, 1989/90: a RSSSF dá o mando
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
                # o mesmo clube em casa nos dois jogos, com o mesmo placar, e a matriz dá um jogo em cada mando (os dois
                # placares iguais): vira o 2º jogo, o returno (revisão de 30/12/2026, IRQ1-008; antes o par passava
                # porque "os dois batem" com a mesma célula)
                m_, v_ = atual[0]
                if atual[0] == atual[1] and wr.get((v_, m_)) == (jj[1]["gv"], jj[1]["gm"]):
                    seg = sorted(jj, key=lambda j: (j["data"] or "", j.get("rodada") or 0))[1]
                    seg.update(mandante=v_, visitante=m_, gm=seg["gv"], gv=seg["gm"], inverte_autores=True)
                    seg["obs"].append(f"mando pela matriz de resultados da Wikipédia (a lista da RSSSF põe o {m_} em casa "
                                      "nos dois jogos, com o mesmo placar; vira o 2º jogo, o returno)")
                    viradas += 1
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
    # o placar da matriz da Wikipédia que fecha a tabela da RSSSF (explicacoes.PLACAR_MATRIZ; revisão de 30/12/2026, IRQ1-005)
    trocas = [(k, de, para) for k, (de, para) in PLACAR_MATRIZ.items() if k[0] == tp]
    for (_, m_, v_), de, para in trocas:
        alvos = [j for j in liga if (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (m_, v_) + de and not j.get("awd")]
        if len(alvos) != 1 or wr.get((m_, v_)) != para:
            raise SystemExit(f"{tp}: PLACAR_MATRIZ {m_} x {v_}: {len(alvos)} jogo(s) com {de}; matriz {wr.get((m_, v_))}")
        j = alvos[0]
        j.update(gm=para[0], gv=para[1], corrigido=True)
        j["obs"].append(f"placar da matriz de resultados da Wikipédia ({para[0]}-{para[1]}; a RSSSF dá {de[0]}-{de[1]}): com "
                        "ele a tabela da RSSSF fecha")
    if trocas:
        r["obs"].append(f"{len(trocas)} placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela "
                        "da RSSSF fecha)")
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
    autores_tm(tp, liga, r)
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


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    inv = j.get("inverte_autores")   # o mando virado pela matriz (parte2): os lados dos autores também
    a = F.ler_rsssf.autores(j["autores"], *((j["gv"], j["gm"]) if inv else (j["gm"], j["gv"])))
    if a and inv:
        a = (a[1], a[0])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Penalty": "penalti", "Own-goal": "contra", "Own goal": "contra"}


def artilheiro_rsssf(tp: str) -> tuple[int, str, str] | None:
    """O 1º da lista "Topscorers:" da página da RSSSF: (gols, jogador, clube), nos dois formatos ("17 Loay Salah (Arbil)";
    " 1.Ali Husain Mahmud (Al-Shurta)   18"); None se a lista não existe ou o clube não tem regra."""
    linhas = F.ler_rsssf.texto(tp).split("\n")
    k = next((i for i, l in enumerate(linhas) if l.strip().lower().startswith("topscorers")), None)
    if k is None:
        return None
    for l in linhas[k + 1:k + 4]:
        m = re.match(r"^\s*(\d+)\s+([A-Za-z'][^(]*?)\s*\(([^)]+)\)", l) or None
        if m:
            g, nome, cl = int(m.group(1)), m.group(2), m.group(3)
        else:
            m = re.match(r"^\s*1\.\s*([A-Za-z'][^(]*?)\s*\(([^)]+)\)\s+(\d+)", l)
            if not m:
                continue
            g, nome, cl = int(m.group(3)), m.group(1), m.group(2)
        c = clube(cl, tp)
        return (g, nome.strip(), c) if c else None
    return None


# o nome do artilheiro no "top_goalscorer" da Wikipédia en quando a transliteração muda: (temporada, nome do pacote) ->
# nome na Wikipédia (D-324, RC5-647)
NOME_WIKI_ARTILHEIRO = {("2010/11", "Loay Salah"): "Luay Salah"}


def artilheiro_wiki(tp: str) -> str:
    """O "top_goalscorer" do artigo da temporada na Wikipédia en (o texto, sem os links), ou ""."""
    arq = DADOS / "wikipedia" / "temporadas" / f"{tp.replace('/', '-')}.txt"
    if not arq.exists():
        return ""
    m = re.search(r"top_goalscorer\s*=\s*(.*?)\n\|", arq.read_text(encoding="utf-8"), re.S)
    return re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", m.group(1)) if m else ""


def artilheiro_2f(tp: str) -> list[dict]:
    """D-75 (revisão de 30/12/2026, IRQ1-011): o artilheiro pela lista "Topscorers" da RSSSF e pelo "top_goalscorer" do
    artigo da temporada na Wikipédia en, quando os dois dão o mesmo jogador e os mesmos gols (explicacoes.ARTILHEIRO_2F;
    o nome da Wikipédia, o clube da RSSSF). Confere os dois textos: o nome da RSSSF com os gols nas linhas da lista, o nome
    e os gols ("(13 goals") no da Wikipédia."""
    linhas = F.ler_rsssf.texto(tp).split("\n")
    k = next(i for i, l in enumerate(linhas) if re.match(r"(?i)\s*top ?scorers", l))
    lista = linhas[k + 1:k + 8]
    w = (DADOS / "wikipedia" / "temporadas" / f"{tp.replace('/', '-')}.txt").read_text(encoding="utf-8")
    m = re.search(r"top_goalscorer\s*=\s*(.*?)\n\|", w, re.S)
    wk = m.group(1) if m else ""
    saida = []
    for nome_w, nome_r, cl, gols in ARTILHEIRO_2F[tp]:
        ok_r = any(nome_r in l and re.search(rf"\b{gols}\b", l.split(nome_r, 1)[1]) for l in lista)
        ok_w = nome_w in wk and re.search(rf"\({gols} goals", wk)
        c = clube(cl.replace("Al-(", "Al-").strip("()"), tp)
        if not (ok_r and ok_w and c):
            raise SystemExit(f"{tp}: ARTILHEIRO_2F {nome_w}/{nome_r} {gols}: RSSSF {bool(ok_r)}, Wikipédia {bool(ok_w)}, clube {c}")
        saida.append({"temporada": tp, "jogador": nome_w, "clube": c, "gols": gols,
                      "fonte": f"lista de artilheiros da RSSSF (\"{nome_r}\") e Wikipédia en (artigo da temporada): o mesmo "
                               "jogador e os mesmos gols (D-75)"})
    return saida


def autores_tm(tp: str, liga: list[dict], r: dict) -> None:
    """Autores dos gols das rodadas do transfermarkt (baixar_tm_gols.py; pendência de fonte de 25/12/2026, como no
    ksa-1) nos jogos da liga sem autor. Os nomes do transfermarkt vão para os do pacote por votos (mesmo placar com até 1
    dia de diferença; vale com 3 votos ou mais). O jogo só recebe os autores quando o placar do transfermarkt é o do
    pacote e os gols com autor contam o placar passo a passo ("1:0", "1:1"...: o lado do gol vem do placar, também no gol
    contra) até o placar final. O transfermarkt tem a liga de 2018/19 em diante, com os gols só de 2023/24 em diante."""
    tm = F.tm_gols(tp)
    if not tm:
        return
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and t["data"] and j["data"] and \
                    abs((date.fromisoformat(t["data"]) - date.fromisoformat(j["data"])).days) <= 1:
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{tp}: dois nomes do transfermarkt para o mesmo clube: {mapa}")
    por_par = defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    ok = dif = com = 0
    for j in liga:
        ts = por_par.get((j["mandante"], j["visitante"]), [])
        if len(ts) != 1 or j.get("awd") or j["fase"] != "Liga" or j["gm"] is None:
            continue
        t = ts[0]
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok += 1
        if j["gols"]:
            continue
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = l["minuto"] or None, l["acrescimo"]   # "0'" = minuto desconhecido
            if mi and mi > 90 and ac is None:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": re.sub(r"\s+", " ", l["jogador"]).strip(" .,'"),
                         "minuto": mi, "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt",
                         "id_tm": l["tm_jogador"]})
            antes = agora
        if gols and antes == (j["gm"], j["gv"]):
            j["gols"] = gols
            com += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    if com:
        r["obs"].append(f"autores dos gols do transfermarkt em {com} jogo(s) (só onde os gols somam o placar, lado a lado)")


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
    sem_queda = F.sem_rebaixamento(tp)
    repescagem = F.rebaixados_repescagem(tp)
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        notas = [obs_linha[x["clube"]]] if x["clube"] in obs_linha else []
        if x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            notas = ["excluído no meio da temporada (RSSSF: sem posição)"]
        # revisão de 30/12/2026: a queda que a página desfaz depois (IRQ1-001) e a da repescagem (IRQ1-002)
        if caiu and sem_queda:
            caiu = False
            notas.append(f"a tabela da RSSSF marca \"Relegated\", mas no fim ninguém caiu (RSSSF: \"{sem_queda}\")")
        if x["clube"] in repescagem:
            caiu = True
            notas.append(f"perdeu a repescagem (RSSSF: \"{repescagem[x['clube']]}\")")
        if (tp, x["clube"]) in REPESCAGEM_PERDEU:
            caiu = True
            notas.append(REPESCAGEM_PERDEU[(tp, x["clube"])])
        # "includes record": a linha junta a campanha de quem saiu no meio (IRQ1-009)
        inc = re.search(r"(?i)includes record\s+(.+?)(?:\s*\((\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-(\d+)\s+(\d+)\))?\s*\]", nota)
        if inc:
            outro = "da seleção sub-19 do Iraque" if inc.group(1).strip().lower().startswith("iraq u-19") else \
                "do " + (clube(inc.group(1).strip(), tp) or inc.group(1).strip()) + ", que deu a vaga no meio da temporada"
            num = (f": {inc.group(2)} jogos, {inc.group(3)}-{inc.group(4)}-{inc.group(5)}, {inc.group(6)}-{inc.group(7)}, "
                   f"{inc.group(8)} pontos") if inc.group(2) else ""
            notas.append(f"inclui a campanha {outro}{num} (RSSSF: \"includes record {inc.group(1).strip()}\")")
        v, e, d = x["v"], x["e"], x["d"]
        lc = LINHA_CORRIGE.get((tp, x["clube"]))
        if lc:   # IRQ1-010: a linha pelos jogos e pela Wikipédia (a tabela publicada fica a da página)
            v, e, d = lc["v"], lc["e"], lc["d"]
            notas.append(lc["motivo"])
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": v, "empates": e, "derrotas": d,
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(notas)})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "grupos", "pontos_corridos", 2))
    return saida


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp in ("1984/85", "2002/03", "2013/14", "2019/20", "2020"):
        s += " (abandonada)"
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
    nome = "Iraq Stars League" if tp >= "2023/24" and tp != "2020" else "Iraqi Premier League"
    return f"{nome} {tp}"


def _chave_grafia(nome: str) -> str:
    """A chave da grafia: sem acento, apóstrofo, hífen, espaço e ponto, em minúsculas (como no jor-1; "Đại Ninh" =
    "Ðại Ninh", com a letra Ð islandesa)."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'`´\-.]", "", s)


def juntar_grafias(res: list[dict]) -> None:
    """D-313 (02/01/2027; RC5-644, o modelo do jor-1/importar.py): tira os caracteres de controle do nome ("Hilton
    \x93Mauro Moreira") e junta as grafias do mesmo jogador (a mesma _chave_grafia) no mesmo clube, na mesma temporada e
    nas temporadas seguidas da lista em que ele marcou pelo clube (uma cadeia); a que fica é a mais usada no clube (no
    empate, a mais usada na cadeia, depois a ordem alfabética). Temporadas não seguidas ficam separadas (D-313)."""
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"] and re.search(r"[\x00-\x1f\x7f-\x9f]", g["jogador"]):
                    g["jogador"] = re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f-\x9f]", "", g["jogador"])).strip()
                    r["obs"].append(f"o nome \"{g['jogador']}\" vinha com um caractere de controle da página (tirado)")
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
    juntar_grafias(res)   # D-313 (RC5-644)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        n_varios = sum(1 for j in r["jogos"] if j.get("varios_dias"))
        if n_varios:
            r["obs"].append(f"{n_varios} jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; \"data "
                            "entre ...\" na observação)")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = gols_campo = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # o jogo que entrou depois da coleta (explicacoes.NO_FIM, JOGO_A_MAIS) vai para o fim: os ids dos outros não mudam
        # data_ordem: a data de antes de uma correção do ano (ler_rsssf.JANELA_ANTES), só para a ordem e os ids
        jogos = sorted(r["jogos"], key=lambda j: (1 if j.get("no_fim") else 0, ordem_fase[j["fase"]], j["grupo"],
                                                  j.get("data_ordem") or j["data"] or "", j.get("rodada") or 0))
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
            data = j["data"]
            if j.get("varios_dias"):   # D-228 (25/12/2026): o 1º dia fica só por dentro, para a ordem e os ids
                data = None
                obs.append(f"data entre {j['varios_dias']} (a página dá só o intervalo)")
            susp = SUSPENSO.get((tp, j["mandante"], j["visitante"], j["data"]))
            if susp:   # D-259: a data do início (a ordem e o id ficam pela data de antes)
                data = susp[0]
                br = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
                obs.append(f"suspenso em {br(susp[0])} e completado em {br(susp[1])}")
            # RC5-648 (D-245, D-246): o clube com dois jogos no dia pela data da página (a ordem e o id pela data de antes)
            md = DATA_MESMO_DIA.get((tp, j["mandante"], j["visitante"], j["data"], j["fase"])) or                 DATA_MESMO_DIA.get((tp, j["mandante"], j["visitante"], j["data"]))
            if md:
                data = md[0]
                obs.append(md[1])
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": data,
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            gols_campo += 0 if j.get("awd") else (j["gm"] or 0) + (j["gv"] or 0)   # o placar dado não tem autor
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
        por = defaultdict(Counter)
        for j in jogos:
            for g in j["gols"]:
                if g["tipo"] != "contra":   # o jogador pelo id do transfermarkt, quando há
                    por[(g["jogador"], g.get("id_tm"))][g["clube"]] += 1
        if por:
            topo = max(sum(c.values()) for c in por.values())
            lideres = [(p_, c.most_common(1)[0][0]) for (p_, _), c in por.items() if sum(c.values()) == topo]
            fonte_art = f"soma dos gols com autor ({autores_ed} de {gols_campo}" + \
                (", fora os dos jogos dados)" if gols_campo != gols_ed else ")")
            rs = artilheiro_rsssf(tp)
            ok_rs = rs and len(lideres) == 1 and rs[0] == topo and rs[2] == lideres[0][1] and \
                re.sub(r"\W", "", rs[1].lower()) == re.sub(r"\W", "", lideres[0][0].lower())
            # D-324 (02/01/2027; RC5-647): a soma vale com 95% dos gols com autor (fora os dos jogos dados) e a temporada
            # com todos os jogos, mais uma lista com o mesmo jogador e o mesmo número que não seja a página dos jogos: a
            # lista de artilheiros da RSSSF, quando os autores também vêm da RSSSF, é a mesma fonte (2005/06, 2009/10 e
            # 2010/11 ficam pelo "top_goalscorer" da Wikipédia en, que cita o Goalzz); sem a 2ª fonte, o artilheiro sai
            so_rsssf = all(g["fonte"] == "RSSSF" for j in jogos for g in j["gols"])
            completa = bool(r["esperados_total"]) and len(jogos) >= r["esperados_total"]
            wk = artilheiro_wiki(tp)
            ok_w = bool(wk) and f"({topo} goals" in wk and \
                all(NOME_WIKI_ARTILHEIRO.get((tp, p_), p_) in wk for p_, _ in lideres)
            if autores_ed < 0.95 * gols_campo or not completa:
                lideres = []
            elif ok_rs and not so_rsssf:
                fonte_art += "; igual ao 1º da lista de artilheiros da RSSSF (D-324)"
            elif ok_w:
                fonte_art += "; igual ao artilheiro do artigo da temporada na Wikipédia en" + \
                    (f" (\"{NOME_WIKI_ARTILHEIRO[(tp, lideres[0][0])]}\")" if (tp, lideres[0][0]) in NOME_WIKI_ARTILHEIRO
                     else "") + " (D-324)" + \
                    ("; a lista de artilheiros da RSSSF dá o mesmo, mas é a página dos jogos (uma fonte só)" if ok_rs else "")
            else:
                lideres = []
            for p_, cl in lideres:
                ar_l.append({"temporada": tp, "jogador": p_, "clube": cl, "gols": topo, "fonte": fonte_art})
        if tp in ARTILHEIRO_2F and not any(a["temporada"] == tp for a in ar_l):
            ar_l += artilheiro_2f(tp)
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
        "slug": "irq-1", "nome": "Campeonato Iraquiano", "nome_curto": "Iraquiano", "tipo": "liga", "nivel": 1,
        "pais": "IRQ", "pais_nome": "Iraque", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Iraquiano",
        "menu_painel": "Iraque · 1ª divisão", "do_painel": "do Campeonato Iraquiano", "o_painel": "o Campeonato Iraquiano",
        "observacao": "liga nacional desde 1974/75 (Iraqi National League, Iraqi Premier League e, desde 2023/24, Iraq "
                      "Stars League); a liga de Bagdá (1948 a 1973) não entra"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "IRQ", "nome": "Iraque", "confederacao": "AFC"}])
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
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
