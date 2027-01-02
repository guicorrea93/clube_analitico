"""Monta o pacote do Campeonato Omanense (oma-1) em data/coleta/oma-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975/76 a 2025/26, as 51 da lista de campeões
  da RSSSF; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF (campeoes.py); vice: o 2º da tabela (a nota
  da lista em 1982/83, 1984/85 e 1989/90; o perdedor da decisão em 1975/76). Sem campeão: 2020/21 (abandonada pela
  covid e anulada), com a tabela do abandono. Só o campeão nos 15 anos sem página na RSSSF (1975/76 com a decisão Fanja
  4-0 Rowi, EXTRAS); 1983/84 só com a ordem final (ORDEM); 1994/95 só com os dois primeiros (SO_PONTOS) e o desempate
  do título; 2001/02 com os três primeiros (SO_PONTOS) e os jogos que a RSSSF tem; 1985/86 em fases (parte2.py, só as
  tabelas). A temporada é a da lista ("1975/76", "1999/00").
- Jogos: da RSSSF (as rodadas, com a data, de 1998/99 em diante; 4 rodadas em 1996/97; fontes.rsssf_jogos); o ogol
  confere (de 2016/17 em diante) e dá os de 2025/26; sem jogos na RSSSF nem no ogol (2010/11 e 2011/12), a matriz de
  resultados da Wikipédia (dois placares de 2010/11 corrigidos pelo Soccerway, explicacoes.MATRIZ_CORRIGE), com a data e
  a rodada do Soccerway nos jogos que ele tem (104 de 132 em 2010/11, 103 de 132 em 2011/12; outras_fontes.py). Rodada de
  vários dias da RSSSF (1996/97 e 1999/00, 15 jogos): sem data, com o intervalo na observação (D-228, d228). Os desempates (1994/95, 2011/12 e 2012/13 do título; 1998/99 do 2º lugar) são
  fases próprias.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- 2º parecer da revisão (30/12/2026; docs/revisao/oma-1.md): os rebaixados que a linha da tabela não marca ("Relegated:
  ..." e "NB: X relegated" depois da tabela e da repescagem; explicacoes.REBAIXADOS) e o que ficou pela ampliação da liga
  (NAO_REBAIXADO); com a marca, o que caiu e ficou pela desistência ou exclusão de outro (D-319, 02/01/2027:
  explicacoes.REBAIXADO_FICOU, 2019/20 Oman Club e 2023/24 Bahla); o artilheiro só com os jogos da edição completos (antes a regra dos 95% contava só os jogos do pacote:
  1994/95 saía do desempate); as grafias do mesmo jogador na página (explicacoes.GRAFIAS).
- Regras comuns (30/12/2026): a ordem de 1985/86 (parte2.py, D-263: os eliminados na primeira fase pelos pontos, não pela
  posição no grupo; a ordem não muda, só a observação); D-246, D-258 e D-259: nenhum caso (o "abd" de 2014/15 foi jogado
  de novo, "[replay]").
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia; em 2001/02, os jogos das rodadas 1 a 11
  contra a tabela da 11ª rodada da RSSSF (PARCIAL); em 2025/26, os jogos contra o transfermarkt e o Soccerway (pares,
  placares e datas; outras_fontes.py).

Uso: python coleta/oma-1/importar.py [temporada ...]   (ex.: 1998/99 2011/12)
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
import outras_fontes  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_oma import CLUBES, clube  # noqa: E402
from explicacoes import (AWD, AWD_SEM_GOLS, EXTRAS, GRAFIAS, JOGO_CORRIGE, MATRIZ_CORRIGE, NAO_REBAIXADO,  # noqa: E402
                         OBS_LINHA, REBAIXADO_FICOU, REBAIXADOS, SEM_AJUSTE, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "oma-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do 2º lugar": 1, "Desempate do título": 2, "Final": 3}
# pontos por vitória quando a tabela não deixa ver (1994/95: 26 jogos e 58 pontos; a Wikipédia dá 3 pontos desde 1995)
PONTOS_VITORIA: dict[str, int] = {"1994/95": 3, "2001/02": 3}
# as temporadas em fases (parte2.py)
PARTE_2 = {"1985/86"}
# tabelas da Wikipédia que não servem (2001/02: é a tabela parcial da 11ª rodada da RSSSF)
SEM_WIKI = {"2001/02"}
# a classificação que a RSSSF dá só com parte dos números: (nome, jogos, v, e, d, pontos)
SO_PONTOS = {
    "1994/95": [("Sur", 26, None, None, None, 58), ("Al Seib", 26, None, None, None, 58)],   # "Top Final Table"
    "2001/02": [("Al-Urooba", 18, 12, 2, 4, 38), ("Sur", 18, 10, 7, 1, 37), ("Seeb", 18, None, None, None, 30)],
}
# o número de clubes quando a tabela não está inteira (2001/02: os 10 da tabela da 11ª rodada)
NUM_CLUBES = {"2001/02": 10}
# os jogos esperados quando a tabela não está inteira (2001/02: 10 clubes em dois turnos)
ESPERADOS = {"2001/02": 90}
# a ordem final sem números (1983/84: "Final Ranking", 11 clubes; a Wikipédia lista 12, com o Muttrah, sem números)
ORDEM = {"1983/84": ["Fanja", "Al-Ahli", "Oman", "Rowi", "Zofar", "Al-Edjaia", "Al-Nasr", "Sedab", "Al-Masam", "Sur",
                     "Al-Talia'a"]}
# a tabela parcial que confere os jogos das primeiras rodadas: temporada -> última rodada da tabela
PARCIAL = {"2001/02": 11}
TEXTO_TEMPORADA = {
    "1975/76": "primeira temporada da lista da RSSSF: só a decisão do título (\"Fanja defeated Rowi 4-0 to claim the "
               "title\"), sem a data; a Wikipédia e o ogol começam em 1976/77",
    "1983/84": "a RSSSF só tem a ordem final (\"Final Ranking\", 11 clubes), sem os números; a Wikipédia lista 12 clubes "
               "(com o Muttrah), também sem os números",
    "1985/86": "\"Super League\": dois grupos de 5 (ida e volta) e o grupo do título com os dois primeiros de cada um (turno "
               "único); a RSSSF só tem as tabelas",
    "1994/95": "a RSSSF só tem os dois primeiros (Sur e Al-Seeb, 58 pontos em 26 jogos) e o desempate do título (Sur 2-1 "
               "Al-Seeb, a data do ogol)",
    "1996/97": "a RSSSF tem a tabela final e só 4 rodadas (12, 18, 19 e 22); a nota da tabela: \"goal difference "
               "incorrect\"",
    "1998/99": "Al-Nasr e Al-Suwaiq empatados em 2º (27 pontos): desempate do 2º lugar (Al-Nasr 2-1 Al-Suwaiq)",
    "2001/02": "a RSSSF tem os jogos das rodadas 1 a 11 e 18 (58 de 90) e a tabela final só dos três primeiros (o "
               "Al-Seeb só com os pontos); os outros 7 clubes ficam fora da classificação (a ordem final não é conhecida); "
               "sem rebaixamento (\"no relegation this season\")",
    "2003/04": "o Rowi e o Al-Bustan se fundiram no meio da temporada e o time passou a se chamar Muscat (RSSSF: \"Rowi and "
               "Bustan merged to form Muscat during the season\"): fica o Muscat",
    "2010/11": "a RSSSF só tem a tabela: os jogos são os da matriz de resultados da Wikipédia (a data, do Soccerway, só "
               "nas últimas rodadas); a nota da RSSSF \"promoted side Al-Itihad were renamed Salalah\" está errada: o "
               "Salalah é o antigo Al-Hilal (clubes_oma.py)",
    "2011/12": "a RSSSF só tem a tabela e o desempate do título (Fanja 3-3 Al-Shabab, 7-6 nos pênaltis): os jogos são os "
               "da matriz de resultados da Wikipédia (a data, do Soccerway, só nas últimas rodadas); depois da temporada "
               "a liga passou a 14 clubes e o Salalah e o Al-Musannah ficaram na 1ª divisão",
    "2012/13": "Al-Suwaiq e Fanja empatados em 1º (50 pontos): desempate do título (Al-Suwaiq 3-1 Fanja)",
    "2019/20": "parada em março de 2020 pela covid e retomada em 23/10/2020 (rodadas 24 a 26); o Fanja desistiu depois "
               "da temporada (\"withdrew\", por motivos financeiros) e o Oman Club ficou na 1ª divisão",
    "2023/24": "o Al-Musannah e o Al-Suwaiq desistiram ou foram excluídos antes da temporada (12 clubes); depois da "
               "temporada o Dhofar foi excluído (sem as licenças local e asiática) e o Bahla ficou na 1ª divisão",
    "2024/25": "o Bahla foi readmitido em 08/09/2024, no lugar do Dhofar, e começou a jogar depois das três primeiras "
               "rodadas",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga" or j["gm"] is None:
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (quando a RSSSF não tem a tabela)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"],
             "obs": "Relegated" if x.get("rebaixado") else "", "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def extras(tp: str) -> list[dict]:
    """Os jogos de explicacoes.EXTRAS (a decisão de 1975/76 e o desempate do título de 1994/95)."""
    saida = []
    for e in EXTRAS.get(tp, []):
        m, v = clube(e["mandante"], tp), clube(e["visitante"], tp)
        data = e.get("data")
        if e.get("data_ogol"):   # a data do jogo da fase do ogol ("F")
            o = next((o for o in F.ogol_jogo(tp, e["data_ogol"]) if (o["mandante"], o["visitante"]) == (m, v)
                      and (o["gols_mandante"], o["gols_visitante"]) == (e["gm"], e["gv"])), None)
            data = o["data"] if o else None
        j = F._novo(m, v, e["gm"], e["gv"], data, e["fonte"], e["fonte_id"], fase=e["fase"], publico=e.get("publico"),
                    obs=[e["motivo"]])
        j["gols"] = [{"clube": m if lado == 0 else v, "jogador": nome, "minuto": mi, "acrescimo": None, "tipo": tipo,
                      "fonte": "RSSSF"} for lado, nome, mi, tipo in e.get("gols", [])]
        saida.append(j)
    return saida


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if of.get("nota"):
        r["obs"].append(of["nota"])
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    tabs = F.rsssf_tabelas(tp) if tp not in SO_PONTOS else []
    tab = tabs[0] if tabs else []
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": v, "e": e, "d": d,
                "gp": None, "gc": None, "pontos": pt, "obs": "", "secao": "Top Final Table"}
               for k, (n, jg, v, e, d, pt) in enumerate(SO_PONTOS[tp], 1)]
    if tp in ORDEM:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Final Ranking"} for k, n in enumerate(ORDEM[tp], 1)]
    if not tab and tp not in SEM_WIKI:
        w = tabela_da_wiki(tp)
        if w:
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF não tem a tabela)")
    r["n"] = NUM_CLUBES.get(tp, len(tab))
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    extra = [j for j in rj if j["fase"] != "Liga"] + extras(tp)
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = [x for x in tab if tp not in SO_PONTOS and tp not in ORDEM]
    if tab_liga and all(x["jogos"] is not None for x in tab_liga):
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados"] = ESPERADOS.get(tp, r["esperados"])
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base; o ogol fica para conferir e para 2025/26 (a RSSSF ainda sem os jogos)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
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
    elif rj:   # os desempates (extra) entram depois, com a liga de qualquer fonte
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
    elif F.wiki_resultados(tp):   # 2010/11 e 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia"],
                        ordem=("", 0))   # a ordem de antes (os ids não mudam com a data do Soccerway)
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos)")
        matriz_soccerway(tp, liga, r)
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
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (três turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas dá os dois jogos do par com o mesmo time na frente, 2003/04 a 2008/09):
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
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1], virado=not jg.get("virado"))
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
    # o par com o mesmo mando nos dois jogos no ogol (2025/26: o ogol é a única fonte dos jogos): um dos dois é o jogo do
    # outro mando, com os clubes trocados e o placar escrito do lado do mandante certo; fica virado o que fecha a tabela
    # da RSSSF (os clubes trocam de lugar e o placar fica; para cada clube, o resultado inverte)
    if r["fonte_jogos"] == "ogol" and not rj and not wr and tab0 and pv:
        def erros_t() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        por_mando = defaultdict(list)
        for j in liga:
            por_mando[(j["mandante"], j["visitante"])].append(j)
        base_err = erros_t()
        for (m, v), jj in sorted(por_mando.items()):
            if len(jj) != 2 or (v, m) in por_mando:
                continue
            melhor = None
            for j in jj:
                j.update(mandante=v, visitante=m)
                e = erros_t()
                j.update(mandante=m, visitante=v)
                if e < base_err and (melhor is None or e < melhor[0]):
                    melhor = (e, j)
            if melhor:
                base_err, j = melhor
                j.update(mandante=v, visitante=m, corrigido=True)
                j["obs"].append(f"mando virado: o ogol dá {m} {j['gm']}-{j['gv']} {v}, com o mesmo mando do outro jogo do par; "
                                f"a tabela da RSSSF fecha com {v} {j['gm']}-{j['gv']} {m}")
                r["obs"].append(f"{m} x {v} ({j['data']}): o ogol repete o mando do par; fica {v} {j['gm']}-{j['gv']} {m}, "
                                "que fecha a tabela da RSSSF")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        # o par com o mesmo mando nos dois jogos na lista da RSSSF: o mando do ogol, quando ele tem o jogo do outro mando
        # com o mesmo placar (visto do outro lado)
        por_mando = defaultdict(list)
        for j in liga:
            por_mando[(j["mandante"], j["visitante"])].append(j)
        for (m, v), jj in sorted(por_mando.items()):
            if len(jj) != 2 or (v, m) in por_mando:
                continue
            for j in jj:
                if any((o["mandante"], o["visitante"], o["gm"], o["gv"]) == (v, m, j["gv"], j["gm"]) for o in og_conf):
                    j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"], virado=not j.get("virado"))
                    j["obs"].append(f"mando do ogol ({v} {j['gm']}-{j['gv']} {m}; a lista da RSSSF repete o mando do outro "
                                    "jogo do par)")
                    r["obs"].append(f"{v} x {m}: mando do ogol (a lista da RSSSF repete o mando do par)")
                    break
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data): fica a do ogol,
        # quando com ela o clube não joga duas vezes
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
    # os pares que ficam com o mesmo mando nos dois jogos (a lista da RSSSF não diz o mando certo e não há outra fonte)
    pares = Counter((j["mandante"], j["visitante"]) for j in liga)
    repetidos = sorted(p for p, n in pares.items() if n == 2 and (p[1], p[0]) not in pares)
    if repetidos:
        r["obs"].append(f"{len(repetidos)} par(es) com o mesmo mando nos dois jogos ({'; '.join(f'{a} x {b}' for a, b in repetidos)}): "
                        "a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando "
                        "certo de um deles (a tabela não muda)")
    conferir_outras(tp, liga, r)
    d228(liga, r)
    liga += extra
    if extra and r["fonte_jogos"] == "nenhuma":   # só a decisão ou o desempate (1975/76, 1994/95)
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
    # a tabela parcial da RSSSF (2001/02: a da 11ª rodada) x os jogos das mesmas rodadas
    if tp in PARCIAL:
        ate = PARCIAL[tp]
        parcial = next(t for t in F._blocos(tp) if t[0]["secao"].startswith("Table"))
        calc = tabela([j for j in liga if j["fase"] == "Liga" and (j["rodada"] or 99) <= ate], pv or 3)
        erros_p = []
        for x in F._com_clube(parcial, tp):
            cc = calc.get(x["clube"], {})
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            if any(cc.get(k) != v for k, v in pub.items()):
                erros_p.append(x["clube"])
                r["difs"].append(f"tabela da {ate}ª rodada, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        r["obs"].append(f"a tabela da {ate}ª rodada da RSSSF " + ("fecha com os jogos das rodadas 1 a " + str(ate) if not erros_p
                                                                  else "não fecha com os jogos em " + ", ".join(erros_p)))
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF" and tp not in SEM_WIKI:
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and w["jogos"] and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab) or any(j["fase"] == "Liga" for j in liga))
    r["formato"] = formato(tp, r)
    return r


def matriz_soccerway(tp: str, liga: list[dict], r: dict) -> None:
    """2010/11 e 2011/12 (os jogos da matriz da Wikipédia): os placares de explicacoes.MATRIZ_CORRIGE e, dos jogos que o
    Soccerway tem (o mesmo par, um jogo só por mando), a data e a rodada. Onde o placar do Soccerway é outro e não está
    no MATRIZ_CORRIGE, fica o da matriz (que fecha a tabela da RSSSF), com a nota."""
    sw = {(x["m"], x["v"]): x for x in outras_fontes.jogos("soccerway", tp)}
    n_data = n_dif = 0
    for j in liga:
        c = MATRIZ_CORRIGE.get((tp, j["mandante"], j["visitante"]))
        if c:
            j["obs"].append("corrigido: " + c["motivo"])
            r["obs"].append(f"{j['mandante']} {c['gm']}-{c['gv']} {j['visitante']}: corrigido: " + c["motivo"])
            j["gm"], j["gv"] = c["gm"], c["gv"]
        x = sw.get((j["mandante"], j["visitante"]))
        if not x:
            continue
        j["data"], j["rodada"] = x["data"], x["rodada"]
        n_data += 1
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            j["obs"].append("data e rodada do Soccerway (o mesmo placar)")
        else:
            n_dif += 1
            j["obs"].append(f"data e rodada do Soccerway; o Soccerway dá {x['gm']}-{x['gv']}, mas fica o placar da matriz, "
                            "que fecha a tabela da RSSSF")
            r["difs"].append(f"{x['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Soccerway {x['gm']}-{x['gv']})")
    if n_data:
        r["obs"].append(f"data e rodada do Soccerway em {n_data} jogos (o feed só tem as últimas rodadas); os outros ficam "
                        "sem a data" + (f"; em {n_dif} o Soccerway dá outro placar e fica o da matriz, que fecha a tabela da "
                                        "RSSSF" if n_dif else ""))
        r["conf"]["Soccerway"] = (n_data - n_dif, n_dif)


def conferir_outras(tp: str, liga: list[dict], r: dict) -> None:
    """Os jogos do ogol (2025/26) contra o transfermarkt e o Soccerway: o mesmo par (com o mando), o placar e a data."""
    if r["fonte_jogos"] != "ogol":
        return
    for fonte, nome in (("transfermarkt", "transfermarkt"), ("soccerway", "Soccerway")):
        outro = {(x["m"], x["v"]): x for x in outras_fontes.jogos(fonte, tp)}
        if not outro:
            continue
        ok = dif = 0
        for j in liga:
            x = outro.get((j["mandante"], j["visitante"]))
            if not x:
                continue
            if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({nome} {x['gm']}-{x['gv']})")
                continue
            ok += 1
            if j.get("corrigido"):
                j["obs"].append(f"confirmado pelo {nome} (o mesmo mando e o mesmo placar)")
            if x["data"] and j["data"] and x["data"] != j["data"]:
                r["difs"].append(f"data, {j['mandante']} x {j['visitante']}: {j['data']} ({nome} {x['data']})")
        r["conf"][nome] = (ok, dif)


def d228(liga: list[dict], r: dict) -> None:
    """D-228 (25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 12 [Feb 20,21]" de 1996/97; "[Jan 27,28]" e
    "Round 14 [Mar 10-13]" de 1999/00) fica sem data no pacote, com "data entre ... (a página dá só o intervalo)" na
    observação. Nenhuma outra fonte tem esses anos (o ogol, o transfermarkt e o Soccerway começam depois). O 1º dia fica
    só por dentro (ordem dos jogos: os ids não mudam)."""
    n = 0
    for j in liga:
        if j.get("entre") and j["fonte"] == "RSSSF" and j["data"] == j["entre"][0]:
            j["data_saida"] = None
            j["obs"].append(F.ler_rsssf.entre(*j["entre"]))
            n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação "
                        "(a página não dá o dia do jogo; D-228)")


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem o pênalti perdido ou outra nota
        return [], ""
    # o jogo com o mando virado (pela matriz da Wikipédia ou pelo ogol): os autores seguem a ordem da lista da RSSSF, com o
    # mandante dela (agora o visitante) na frente
    virado = bool(j.get("virado"))
    g1, g2 = (j["gv"], j["gm"]) if virado else (j["gm"], j["gv"])
    a = F.ler_rsssf.autores(j["autores"], g1, g2)
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["visitante"], j["mandante"]) if virado else (j["mandante"], j["visitante"])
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
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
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
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]                 and (tp, x["clube"]) not in SEM_AJUSTE:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)play-?off", nota)
        if tp in ORDEM:
            obs_linha[x["clube"]] = "a RSSSF só tem a ordem final, sem os números"
        elif re.search(r"(?i)withdrew", nota):
            obs_linha[x["clube"]] = "desistiu depois da temporada (RSSSF: \"Withdrew\")"
        elif re.search(r"(?i)excluded", nota):
            obs_linha[x["clube"]] = "excluído depois da temporada (RSSSF: \"Excluded\")"
        elif re.search(r"(?i)relegation playoff", nota):
            obs_linha[x["clube"]] = "foi à repescagem contra a 1ª divisão (\"Relegation Playoff\")"
        caiu = caiu or re.search(r"(?i)excluded", nota)
        # a prova que a linha da tabela não dá (explicacoes.REBAIXADOS, NAO_REBAIXADO e OBS_LINHA; 30/12/2026)
        if (tp, x["clube"]) in REBAIXADOS:
            caiu = True
            obs_linha[x["clube"]] = REBAIXADOS[(tp, x["clube"])]
        if (tp, x["clube"]) in NAO_REBAIXADO:
            caiu = False
            obs_linha[x["clube"]] = NAO_REBAIXADO[(tp, x["clube"])]
        if (tp, x["clube"]) in OBS_LINHA:
            obs_linha[x["clube"]] = OBS_LINHA[(tp, x["clube"])]
        if (tp, x["clube"]) in REBAIXADO_FICOU:   # D-319: caiu no campo e ficou pela desistência ou exclusão de outro
            caiu = True
            obs_linha[x["clube"]] = REBAIXADO_FICOU[(tp, x["clube"])]
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem_liga: bool) -> list[tuple]:
    saida = [("Liga", "liga", "pontos_corridos", "")] if tem_liga else []
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # os desempates e a decisão de 1975/76
    return saida


def formato(tp: str, r: dict) -> str:
    if tp in ORDEM:
        return f"pontos corridos, {r['n']} clubes (só a ordem final, sem os números)"
    if not r["n"]:
        return "decisão do título em jogo único (só o jogo)" if r["jogos"] else "pontos corridos (sem a tabela: só o campeão)"
    if tp in SO_PONTOS:
        s = f"pontos corridos, {r['n']} clubes (só os {len(SO_PONTOS[tp])} primeiros da tabela)" if tp in NUM_CLUBES else \
            f"pontos corridos (só os {len(SO_PONTOS[tp])} primeiros, com os jogos e os pontos)"
    else:
        s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga and tp not in SO_PONTOS:
        s += " (sem jogos: só a tabela final)"
    if r["of"].get("sem_campeao"):
        s += " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if any(j["fase"] == "Desempate do 2º lugar" for j in r["jogos"]):
        s += ", com desempate do 2º lugar"
    if n_liga and r["esperados"] and n_liga < r["esperados"] and not r["of"].get("sem_campeao"):
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    """O nome da liga nos títulos dos artigos da Wikipédia: Omani League (até 2008/09), Oman Mobile League (2009/10 e
    2010/11), Oman Elite League (2011/12 e 2012/13) e Oman Professional League (de 2013/14 em diante)."""
    nome = "Oman Professional League" if tp >= "2013/14" else "Oman Elite League" if tp >= "2011/12" else \
        "Oman Mobile League" if tp >= "2009/10" else "Omani League"
    return f"{nome} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in lista() if not so or o["temporada"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        vice = of["vice"]
        if not vice and not of.get("sem_campeao"):
            if len(r["clf"]) > 1:
                vice = r["clf"][1]["clube"]
            elif not r["clf"]:   # 1975/76: o perdedor da decisão
                fin = [j for j in r["jogos"] if j["fase"] == "Final"]
                if fin and vencedor(fin[0]) == of["campeao"]:
                    vice = fin[0]["visitante"] if fin[0]["mandante"] == of["campeao"] else fin[0]["mandante"]
        if of.get("vice") and r["clf"] and len(r["clf"]) > 1 and r["clf"][1]["clube"] != of["vice"]:
            r["difs"].append(f"o vice da nota da RSSSF ({of['vice']}) não é o 2º da tabela ({r['clf'][1]['clube']})")
        if of.get("vice") and not r["clf"]:
            r["obs"].append(f"vice: {of['vice']} (nota da lista da RSSSF)")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice or "", "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"])
                       + (j.get("ordem") or (j["data"] or "", j.get("rodada") or 0)))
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
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data_saida"] if "data_saida" in j else j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:   # a grafia do mesmo jogador na página (explicacoes.GRAFIAS; OMA1-004)
                g["jogador"] = GRAFIAS.get((tp, g["clube"], g["jogador"]), g["jogador"])
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if p["fonte"].startswith("RSSSF") else "wikipedia"].add((p["nome_fonte"], ini))
        # artilheiro: só com os jogos da liga completos (OMA1-003, 30/12/2026: a regra dos 95% olhava só os jogos do
        # pacote, e 1994/95 saía do desempate do título, o único jogo da edição)
        completa = bool(r["esperados"]) and r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga")) >= r["esperados"]
        if gols_ed and autores_ed >= 0.95 * gols_ed and completa:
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
        tp = e["rotulo"] if any(x["temporada"] == e["rotulo"] for x in lista()) else None   # o rótulo é a temporada
        if not tp or not e["jogos"]:
            continue
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c = F._co(nm, tp) if clube(nm, tp) or (tp, nm) in F.OGOL_CORRIGE else None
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
        "slug": "oma-1", "nome": "Campeonato Omanense", "nome_curto": "Omanense", "tipo": "liga", "nivel": 1,
        "pais": "OMA", "pais_nome": "Omã", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Omanense",
        "menu_painel": "Omã · 1ª divisão", "do_painel": "do Campeonato Omanense", "o_painel": "o Campeonato Omanense",
        "observacao": "liga nacional desde 1975/76 pela lista de campeões da RSSSF (Omani League; Oman Mobile League, "
                      "Oman Elite League e, desde 2013/14, Oman Professional League); de 1975/76 a 1993/94 quase só os "
                      "campeões"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "OMA", "nome": "Omã", "confederacao": "AFC"}])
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
