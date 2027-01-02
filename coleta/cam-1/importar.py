"""Monta o pacote do Campeonato Cambojano (cam-1) em data/coleta/cam-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1982 a 2025/26, as 41 da contagem de títulos da
  RSSSF; fora 1965, os anos sem liga, 2001, 2003 e 2004, e 2026/27, em andamento). Campeão e vice: a lista da RSSSF
  (campeoes.py). A temporada é a da lista ("2009", "2023/24"). 1982 a 1999 e 2002: só o campeão (nenhuma fonte tem mais).
- Formatos: tabela única (2008, 2011, 2014, 2016, 2018, 2019: edicao); primeira fase e playoff dos 4 primeiros (2000,
  2005, 2006, 2009, 2010, 2012, 2013, 2015, 2017; 2007 com a tabela só com os pontos: parte2.edicao); fase regular e
  segunda fase com os pontos acumulados (2020 a 2025/26: parte2.edicao_acumulada).
- Jogos: da RSSSF (as rodadas, com a data); o ogol confere (de 2010 em diante); sem jogos na RSSSF (2011 e a primeira
  fase de 2012), os do ogol. 2005 a 2008: só os jogos que a RSSSF tem (parte da temporada).
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas de playoff, a final, o 3º lugar, os semifinalistas
  e a primeira fase; nas acumuladas, os grupos e o resto da fase regular.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia (2016 em diante). O Soccerway e o
  globalsportsarchive (conferir_sw_gsa.py, 26/12/2026) não decidem o mando de 2009, 2011 e 2014 (copiam a RSSSF ou o
  ogol); dão a data de um jogo de 2011 (explicacoes.JOGO_CORRIGE; o jogo fica na ordem e no id da data antiga).
- Regras comuns (30/12/2026): D-259 (explicacoes.SUSPENSO: o jogo suspenso e completado depois é um jogo só, com o placar
  final, a data do início e "suspenso em ... e completado em ..."; 2015 e 2020; a ordem e o id pela data de antes); a
  ordem da classificação (D-263) já seguia a regra (uma tabela só na primeira fase; os semifinalistas sem a disputa do 3º
  lugar pela ordem dela); D-246 e D-258: nenhum caso (o "?" das páginas fica em intervalos, já sem data pela D-228, e num
  jogo sem placar de 2008, que entra pelo código comum a com o dia e "data incerta").
- 2º recado de 02/01/2027: código comum a (o resultado sem placar da RSSSF, "bt"/"lt"/"drw", entra como vit_m/vit_v/emp
  sem gols: 11 jogos de 2008, ler_rsssf.SEM_PLACAR e fontes.rsssf_sem_placar; ids novos no fim da temporada); D-319 (o
  salvo pela ampliação da liga fica sem a marca, com a nota: 2013 e 2016 Asia Euro United; explicacoes.REBAIXADO_NOTA).
- D-228 (25/12/2026): jogo sob cabeçalho de vários dias da RSSSF ("Round 6 [Jul 16,17]", "[Jul 25-Aug 1]") fica sem data,
  com "data entre 16 e 17/07 (a página dá só o intervalo)" na observação; com o dia pelo ogol (o mesmo par e placar,
  dentro do intervalo) quando houver. O 1º dia fica só por dentro (a ordem e os ids dos jogos não mudam). 33 jogos: 2005
  (7), 2006 (14) e 2008 (12); de 2009 em diante as páginas não têm intervalo.
- 3º recado de 02/01/2027: os 4 jogos dados ao adversário do Moha Garuda, que desistiu em 2008 (a página só tem a nota:
  ler_rsssf.desistentes, fontes.rsssf_dados_desistente), entram "awd" 0-3, sem data, no mando contrário ao do outro jogo
  do par, com os ids no fim da temporada (2008-0087 a 0090; RC5-652): a tabela final de 2008 fecha. Grafias do mesmo
  jogador no mesmo clube e temporada (explicacoes.GRAFIA; D-313, RC5-654).

Uso: python coleta/cam-1/importar.py [temporada ...]   (ex.: 2009 2011)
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
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_cam import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_FONTE, AWD, AWD_SEM_GOLS, GRAFIA, JOGO_CORRIGE, OGOL_CORRIGE, REBAIXADO_NOTA, SUSPENSO, TABELA_RSSSF,  # noqa: E402
                         TEXTO_TEMPORADA)
from ler_rsssf import anos, entre  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "cam-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
TABELA_WIKI: set = set()
SEM_JOGOS_RSSSF: set = set()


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
        if j["gm"] is None and j.get("esp") == "emp":   # empate sem placar ("drw", código comum a): só o resultado
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["empates"] += 1
                t[c]["pontos"] += 1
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


def conferir(base: list[dict], outra: list[dict], nome: str, r: dict) -> None:
    """Placares de `base` (os jogos que ficam) contra os de `outra` (o ogol): o mesmo par de clubes perto da data (até 3
    dias) com o mesmo placar é igual; com o par e o placar invertidos perto da data, é o mesmo jogo com o mando trocado
    na outra fonte (o ogol de 2014 inverte o mando de uns 20 jogos; a soma dos dois fecha a tabela do mesmo jeito); no
    resto, o jogo do mesmo par mais perto da data (casar). Escreve r["conf"][nome] = (iguais, diferentes) e, quando há,
    r["conf"][nome + " (mando trocado)"]."""
    livres = list(outra)
    usados: set = set()

    def perto(j, x) -> bool:
        return bool(j["data"] and x["data"]) and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= 3

    trocados, resto = 0, []
    for j in base:
        if j.get("awd"):
            continue
        x = next((x for x in livres if id(x) not in usados and (x["mandante"], x["visitante"]) == (j["mandante"], j["visitante"])
                  and perto(j, x) and (x["gm"], x["gv"]) == (j["gm"], j["gv"])), None)
        if x is None:
            y = next((y for y in livres if id(y) not in usados and (y["mandante"], y["visitante"]) == (j["visitante"], j["mandante"])
                      and perto(j, y) and (y["gm"], y["gv"]) == (j["gv"], j["gm"])), None)
            if y is not None:
                usados.add(id(y))
                trocados += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (mando trocado no {nome}: "
                                 f"{y['mandante']} {y['gm']}-{y['gv']} {y['visitante']})")
                continue
            resto.append(j)
            continue
        usados.add(id(x))
        j["_conf_ok"] = True
    ok = sum(1 for j in base if j.pop("_conf_ok", False))
    sobra = [x for x in livres if id(x) not in usados]
    outro = casar(resto, sobra)
    dif = 0
    for j in resto:
        x = outro.get(id(j))
        if x:
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({nome} {x['gm']}-{x['gv']})")
    r["conf"][nome] = (ok, dif)
    if trocados:
        r["conf"][nome + " (mando trocado)"] = (trocados, 0)


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997 e 1998: TABELA_WIKI)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"],
             "obs": "Relegated" if x.get("rebaixado") else "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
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
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF else []
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            if "data" in muda:   # a ordem (e o id) do jogo fica a da data antiga
                j["data_ordem"] = j["data"]
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos seria a de um clube com os jogos anulados)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (2014, 2016, 2018 e 2019: ela fecha a tabela final); o ogol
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
    elif F.wiki_resultados(tp):   # nem a RSSSF nem o ogol têm os jogos (não acontece no Camboja)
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
    # (2011 não tem os jogos na RSSSF nem a matriz de resultados na Wikipédia: o ogol fica sozinho, conferido com a
    # tabela da RSSSF)
    # (sem a linha de 0 jogos de um clube com os jogos anulados)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (três turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, ou os dois virados; 2018, um jogo):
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
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia: fica a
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
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data): fica a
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
        # o par de clubes que a RSSSF dá com o mesmo mandante nos dois turnos, quando o ogol dá um dos dois jogos com o
        # mando trocado (o mesmo dia e o placar invertido) e o outro igual: fica o mando do ogol nesse jogo (2014: 7
        # pares; com ele, cada clube recebe o outro uma vez)
        por_par = defaultdict(list)
        for j in liga:
            if j["fonte"] == "RSSSF" and not j.get("awd"):
                por_par[(j["mandante"], j["visitante"])].append(j)
        virados = 0
        for (m, v), jj in por_par.items():
            if len(jj) != 2 or (v, m) in por_par:
                continue
            for j in jj:
                x = next((x for x in og_conf if (x["mandante"], x["visitante"]) == (v, m) and (x["gm"], x["gv"]) == (j["gv"], j["gm"])
                          and j["data"] and x["data"] and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= 3), None)
                if x:
                    j["obs"].append(f"mando do ogol ({v} {j['gv']}-{j['gm']} {m}): a RSSSF dá {m} como mandante nos dois jogos "
                                    "do par")
                    j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"])
                    virados += 1
                    break
        if virados:
            r["obs"].append(f"{virados} jogo(s) com o mando do ogol (a RSSSF dá o mesmo mandante nos dois jogos do par)")
        conferir(liga, og_conf, "ogol", r)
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só os jogos fora da fase "Liga"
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
    # os jogos da liga com o resultado sem placar ("bt", "lt", "drw"; código comum a, 02/01/2027): vit_m, vit_v, emp,
    # sem gols; o id vai para o fim da temporada ("novo")
    sp = F.rsssf_sem_placar(tp) if tp not in SEM_JOGOS_RSSSF else []
    if sp and r["fonte_jogos"] == "RSSSF":
        liga += sp
        r["obs"].append(f"{len(sp)} jogo(s) da RSSSF sem placar (\"bt\", \"lt\", \"drw\": a página diz só o resultado), "
                        "com o resultado e sem gols")
    # os jogos que faltam do clube que desistiu, dados pela nota da página (2008, RC5-652: o Moha Garuda, 4 jogos 0-3)
    dd = F.rsssf_dados_desistente(tp, liga) if r["fonte_jogos"] == "RSSSF" else []
    if dd:
        liga += dd
        r["obs"].append(f"{len(dd)} jogo(s) que a página não lista, dados pela desistência (nota da RSSSF), sem data")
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
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": ac,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, ac, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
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
        real = re.search(r"\(([+-])\s*(\d+)\)\s*(?:\[\*(\d+)\])?", nota)   # 2008: "(+21) [*2]", o saldo real
        if real:
            obs_linha[x["clube"]] = (f"saldo real {real.group(1)}{real.group(2)} (RSSSF; os gols da tabela são os dos jogos "
                                     "com placar conhecido" + (f", faltam os de {real.group(3)} jogo(s)" if real.group(3) else "")
                                     + ")")
        if (tp, x["clube"]) in REBAIXADO_NOTA:   # o rebaixado que a linha da tabela não marca; quem caiu e ficou
            marca, nota_r = REBAIXADO_NOTA[(tp, x["clube"])]
            caiu = caiu or marca
            obs_linha[x["clube"]] = "; ".join(o for o in (obs_linha.get(x["clube"]), nota_r) if o)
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
    elif r["of"].get("sem_campeao"):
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


_OGOL_TODOS: dict = {}


def dia_no_intervalo(tp: str, j: dict) -> str | None:
    """D-228: o dia do jogo pelo ogol (o mesmo par e placar, dentro do intervalo do cabeçalho da RSSSF), ou None."""
    if tp not in _OGOL_TODOS:
        _OGOL_TODOS[tp] = F.ogol(tp, so_liga=False)
    d1, d2 = j["entre"]
    dias = {o["data"] for o in _OGOL_TODOS[tp] if (o["mandante"], o["visitante"], o["gm"], o["gv"]) ==
            (j["mandante"], j["visitante"], j["gm"], j["gv"]) and o["data"] and d1 <= o["data"] <= d2}
    return dias.pop() if len(dias) == 1 else None


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # os nomes da RSSSF e da Wikipédia, sem o patrocinador ("CELL Card", "Metfone"): o campeonato nacional (1982 a 2002),
    # a C-League (Cambodian League, de 2005 a 2021) e a Cambodian Premier League (de 2022 em diante)
    nome = "Cambodian Premier League" if tp >= "2022" else "C-League (Cambodian League)" if tp >= "2005" else \
        "Campeonato Nacional (Cambodian League)"
    return f"{nome} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    res = [parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else
           parte2.edicao(o, sys.modules[__name__]) if o["temporada"] in parte2.FASES else edicao(o)
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    n_susp = 0   # D-259: os jogos de explicacoes.SUSPENSO achados
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        # os clubes da lista de campeões (os de 1982 a 1999 só estão nela)
        usados |= {c for c in (of["campeao"], of.get("vice"), of.get("co_campeao")) if c}
        n228 = sum(1 for j in r["jogos"] if j.get("entre"))
        if n228:
            r["obs"].append(f"{n228} jogo(s) com só o intervalo de datas na página (\"[Jul 16,17]\"): sem data, com a nota "
                            "\"data entre ...\" na observação do jogo (D-228)")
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
        # o jogo novo (o sem placar do código comum a) vai para o fim da temporada: os ids de antes não mudam
        jogos = sorted(r["jogos"], key=lambda j: (j.get("novo", False), j.get("lote_novo", 0), ordem_fase[j["fase"]], j["grupo"],
                                                  j.get("data_ordem") or j["data"] or "", j.get("rodada") or 0))
        for j in jogos:   # D-313: a grafia única do mesmo jogador (explicacoes.GRAFIA; RC5-654)
            for g in j["gols"]:
                g["jogador"] = GRAFIA.get((tp, g["clube"], g["jogador"]), g["jogador"])
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            data = j["data"]
            if j.get("entre"):   # D-228: o 1º dia fica só por dentro (a ordem); o pacote grava a data vazia
                dia = dia_no_intervalo(tp, j)
                data = dia
                obs.append(entre(*j["entre"]) if not dia else
                           entre(*j["entre"]).replace(" (a página dá só o intervalo)", "") + " na página; o dia é o do ogol (o mesmo "
                           "jogo, com o mesmo placar)")
            susp = SUSPENSO.get((tp, j["mandante"], j["visitante"], j["data"]))
            if susp:   # D-259: a data do início (a ordem e o id ficam pela data de antes)
                data = susp[0]
                br = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
                obs.append(f"suspenso em {br(susp[0])} e completado em {br(susp[1])}")
                n_susp += 1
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
            if j.get("esp"):   # resultado sem placar: vit_m, vit_v ou emp (código comum a)
                esp = j["esp"]
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": data,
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
        for nm, c in r.get("nomes_extra", []):   # as linhas sem números (parte2.MANUAL)
            nomes_fonte[c]["rsssf"].add((nm, ini))
        for chave_nome, chave_clube in (("nome_campeao", "campeao"), ("nome_vice", "vice")):   # a lista de campeões
            if of.get(chave_nome) and of.get(chave_clube):
                nomes_fonte[of[chave_clube]]["rsssf"].add((of[chave_nome], ini))
        if tp in ARTILHEIRO_FONTE:   # o artilheiro publicado em duas fontes que batem (D-75, CAM1-005)
            for jogador, clube_, gols_ in ARTILHEIRO_FONTE[tp][0]:
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_, "gols": gols_, "fonte": ARTILHEIRO_FONTE[tp][1]})
        elif gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})"})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        rot = F.OGOL_ROTULO.get(e["rotulo"], e["rotulo"])
        tp = rot if any(x["temporada"] == rot for x in oficiais) else None
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c = (OGOL_CORRIGE.get((tp, nm), {}).get("clube") or clube(nm, tp)) if tp else None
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
        "slug": "cam-1", "nome": "Campeonato Cambojano", "nome_curto": "Cambojano", "tipo": "liga", "nivel": 1,
        "pais": "CAM", "pais_nome": "Camboja", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Cambojano",
        "menu_painel": "Camboja · 1ª divisão", "do_painel": "do Campeonato Cambojano", "o_painel": "o Campeonato Cambojano",
        "observacao": "campeonato nacional desde 1982 (de 1982 a 2002 só o campeão é conhecido; C-League e, desde 2022, "
                      "Cambodian Premier League); 1965, os anos sem liga (2001, 2003 e 2004) e as copas não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "CAM", "nome": "Camboja", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    if not so and n_susp != len(SUSPENSO):
        print(f"AVISO: D-259, {n_susp} dos {len(SUSPENSO)} jogos de explicacoes.SUSPENSO achados")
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
