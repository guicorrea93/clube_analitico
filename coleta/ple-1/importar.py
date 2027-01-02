"""Monta o pacote do Campeonato Palestino (ple-1), a liga da Cisjordânia (West Bank Premier League, a que dá a vaga na
AFC), em data/coleta/ple-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1976/77 a 2023/24, as 26 temporadas da lista de
  campeões da RSSSF, paleschamp.html, seção "West Bank League"). Campeão: a lista (campeoes.py). Sem campeão: 1986/87
  (a Intifada), 2005/06 ("not known, possibly abandoned") e 2023/24 (a guerra de outubro de 2023).
  - De 1976/77 a 1997 e em 2006/07 (10 temporadas): só o que a página da RSSSF da temporada tem, sem números inventados
    (PARCIAL): a ordem dos 5 primeiros com os pontos (1976/77), os 2 primeiros (1979), a ordem dos 12 (1981/82), os 3
    primeiros (1984, 1985/86 e 1986/87, esta na parada da Intifada) ou só o campeão (1980, 1997, 2006/07).
  - 2005/06: as 7 rodadas que a RSSSF tem (turno único de 22 clubes, campo neutro) e a tabela parcial delas.
  - 2008/09 e 2009/10, de 2012/13 a 2022/23: todos os jogos e a tabela final; 2008/09 com o desempate pelo 10º lugar
    (a vaga na nova 1ª divisão de 12 clubes) em fase própria.
  - 2010/11 e 2011/12: a tabela final da RSSSF e os jogos do Soccerway (revisão de 02/01/2027, PLE1-002: 2011/12 com os
    90, que fecham a tabela; 2010/11 com 105 dos 132, os que a página mostra; a RSSSF, o ogol e a Wikipédia não têm os
    jogos).
  - 2023/24: as 4 rodadas e a tabela na hora do abandono.
  - Ficam fora: a liga de Gaza (pode virar competição à parte), o "Palestine Championship" de 1996 a 2002, o campeonato
    do Mandato (1938, 1944/45 a 1946/47), as copas, a 2ª divisão e a temporada 2026/27, em andamento.
- Jogos: da RSSSF (as rodadas, com a data; fontes.rsssf_jogos); o ogol confere (2014/15 e de 2017/18 a 2023/24).
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas antigas, os clubes que a página dá, sem
  números (a não ser os pontos de 1976/77).
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares.
- Bloco de regras comuns (30/12/2026): D-259 (o resto do jogo abandonado jogado depois, 2018/19 e 2019/20: a data do
  início, o id na ordem de antes por data_ordem); D-246 (o dia com "?", 2009/10).
- Conferência de 30/12/2026: os rebaixados de 2008/09 pela nota da página (explicacoes.REBAIXADO_POS); as rodadas de
  agosto de 2008 (1 e 2) estavam em 2009 (o desempate de janeiro vem antes das rodadas na página; ler_rsssf.py), com o id
  na ordem de antes (data_ordem).
- Revisão de 02/01/2027: a 12ª rodada de 2021/22 em 28/01 (explicacoes.DATA_CORRIGE, PLE1-001; o id na ordem de antes);
  os jogos de 2010/11 e 2011/12 pelo Soccerway (fontes.soccerway, PLE1-002).

Uso: python coleta/ple-1/importar.py [temporada ...]   (ex.: 2008/09 2018/19)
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
from campeoes import lista  # noqa: E402
from clubes_ple import CLUBES, clube  # noqa: E402
from explicacoes import (AWD_SEM_GOLS, CONSERTA_TEXTO, DATA_CORRIGE, JOGO_CORRIGE, OGOL_DIVERGE, REBAIXADO_POS,  # noqa: E402
                         TABELA_RSSSF, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ple-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do 10º lugar": 1}
_FEB28_OBS = ("a 12ª rodada de 2021/22 em 28/01/2022, não em 28/02 (erro de digitação do mês na página da RSSSF; o ogol e "
              "o Soccerway dão 28/01)")
# as temporadas antigas só com o que a página da RSSSF da temporada tem: temporada -> {"clubes": [(nome na página,
# pontos ou None, nota)], "n": número de clubes que a página dá (ou None), "secao": o título da lista na página}
PARCIAL: dict[str, dict] = {
    "1976/77": {"clubes": [("Silwan SC (Jerusalem)", 28, ""), ("Al-Arabi Beit Safafa (Jerusalem)", 23, ""),
                           ("YMCA (Jerusalem)", 22, ""), ("Al-Bireh Group (Al-Bireh)", 22, ""),
                           ("Shabab Al-Khalil (Al-Khalil)", 22, "")],
                "n": None, "secao": "Reported Final Standings"},
    "1979": {"clubes": [("Shabab Al-Khalil", None, ""), ("Silwan SC", None, "")], "n": None, "secao": "Top Standings"},
    "1980": {"clubes": [("Markaz-Tulkarm", None, "")], "n": None, "secao": "Champions"},
    "1981/82": {"clubes": [("Nadi Shabab al-Khalil [Hebron SC]", None, ""), ("YMCA Jerusalem", None, ""),
                           ("Silwan SC", None, ""), ("Hittin Club Nablus", None, ""),
                           ("Al-Nadi al-Thaqafi Tulkarim [Cultural SC]", None, ""), ("Hilal al-Quds", None, ""),
                           ("Mu'assassat al-Bireh", None, ""),
                           ("Markaz Ashabab al-Ijtima'i Tulkarm [Youth Social Center]", None, ""),
                           ("Al-Nadi al Ahli Qalqilia", None, ""),
                           ("Shabab Azzaririya", None, "a grafia da RSSSF; pode ser o Shabab Al-Dhahiriya ou um clube de "
                                                       "al-Eizariya (a confirmar)"),
                           ("Markaz ash-Shabab al Ijtima'i [Balata]", None, ""),
                           ("Nadi Islami Beithlehem [Islamic Club of Bethlehem]", None, "")],
                "n": 12, "secao": "Final Standings"},
    "1984": {"clubes": [("Markaz Shabab Tulkarm", None, ""), ("Majmoo'at Hittin", None, ""), ("YMCA", None, "")],
             "n": None, "secao": "Top Standings"},
    "1985/86": {"clubes": [("Shabab Al-Khalil", None, ""), ("Thaqafi Tulkarm", None, ""),
                           ("Islamic Club of Bethlehem", None, "")],
                "n": None, "secao": "Top Standings"},
    "1986/87": {"clubes": [("Markaz Tulkarm", None, "1º na parada (RSSSF: \"at breakout of Intifada\")"),
                           ("Shabab Azthahiryya", None, ""), ("Islamic Club of Bethlehem", None, "")],
                "n": None, "secao": "Top Standings (at breakout of Intifada)"},
    "1997": {"clubes": [("Shabab al-Amaari", None, "")], "n": None, "secao": "Champions (West Bank)"},
    "2006/07": {"clubes": [("Wadi Al-Neiss", None, "")], "n": None, "secao": "lista de campeões"},
}
# a página da temporada não tem a liga: a classificação sai da lista de campeões
SO_LISTA = {"2006/07"}
TEXTO_TEMPORADA = {
    "1976/77": "a primeira temporada da liga da Cisjordânia (\"First Division (West Bank)\"); a RSSSF só tem os 5 "
               "primeiros com os pontos (\"Reported Final Standings\"; \"NB: points system unclear\"; fonte: [Kha 13] e "
               "a Wikipédia); a Wikipédia dá a mesma tabela",
    "1979": "a RSSSF só tem os dois primeiros (\"Top Standings\"; fonte: [Kha 13]); a lista de campeões da Wikipédia não tem "
            "1979 (vale a RSSSF; decisão do Guilherme)",
    "1980": "a RSSSF só tem o campeão (\"Champions: Markaz-Tulkarm\"; fonte: [Kha 13]); clubes do norte (Nablus, Tulkarm, "
            "Qalqilya, Jenin) entraram na liga; a lista de campeões da Wikipédia não tem 1980 (vale a RSSSF)",
    "1981/82": "a RSSSF tem a ordem dos 12 clubes, sem os números (\"Final Standings\"; fonte: [Kha 13]); a Wikipédia "
               "(seção sem fonte) dá uma liga de 24 clubes, com o Shabab Al-Khalil campeão com 81 pontos e o YMCA em 2º",
    "1984": "12 clubes; a RSSSF só tem os 3 primeiros (\"Top Standings\"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) "
            "dá o Markaz Tulkarm com 60 pontos, um à frente do Hittin (\"Hateen\"); o ogol chama a temporada de 1983/84 "
            "(vale o rótulo da RSSSF; decisão do Guilherme)",
    "1985/86": "12 clubes; a RSSSF só tem os 3 primeiros (\"Top Standings\"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) "
               "dá o Shabab Al-Khalil com 60 pontos, seis à frente do Thaqafi Tulkarm, e conta dois títulos dele, em 1985 e "
               "1986 (a RSSSF só tem este; vale a RSSSF); o ogol chama a temporada de 1984/85",
    "1986/87": "a RSSSF só tem os 3 primeiros no momento da parada (fonte: [Kha 13]); o ogol não tem a temporada",
    "1997": "a RSSSF só tem o campeão (\"Champions (West Bank): Shabab al-Amaari\"; fonte: AFC Magazine); a Wikipédia (seção "
            "sem fonte) dá 16 clubes, o Markaz Shabab Al-Am'ari com 64 pontos e o Thaqafi Tulkarm vice com 53; o ogol "
            "chama a temporada de 1996/97",
    "2005/06": "22 clubes em turno único, em campo neutro (RSSSF: \"22 participants playing single round robin with matches "
               "on neutral grounds; 8 clubs to be relegated, 2 promoted\"); a RSSSF só tem as 7 primeiras rodadas (de "
               "setembro de 2005 a março de 2006) e a tabela delas; o resto não se sabe. Jogos sem placar na página: "
               "Markaz Balata x Shabab Al-Khadr, Al-Arabi Beit Safafa x Markaz Tulkarm, Hilal Ariha x Mosaset Al-Bireh e "
               "Ahli Al-Khalil x Thaqafi Tulkarm (\" - \"), e Sur Baher x Markaz Askar, abandonado em 0-1 (fora da "
               "tabela)",
    "2006/07": "a RSSSF só tem o campeão, na lista de campeões (a página da temporada só tem as copas e o \"West Bank Club "
               "Championship\", em mata-mata, que é outro torneio)",
    "2008/09": "22 clubes em turno único: os 10 primeiros foram para a nova 1ª divisão (\"Division A\") de 2009/10, do 11º ao "
               "20º para a 2ª (\"Division B\") e os 2 últimos para a 3ª. O Shabab Al-Khalil e o Markaz Askar empataram em "
               "10º com 32 pontos e jogaram um desempate (2-1), que fica em fase própria",
    "2009/10": "12 clubes (a \"Division A\", os 10 primeiros de 2008/09 e os 2 que subiram); na lista da RSSSF o Jabal "
               "Al-Mukaber x Hilal Al-Quds tem o mesmo mandante nos dois turnos (2-1 na 6ª rodada e 1-1 na 17ª); não há "
               "outra fonte com o mando (o ogol não tem os jogos e o artigo da Wikipédia não tem a matriz): fica o da lista",
    "2010/11": "a primeira temporada da liga profissional; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os "
               "jogos); os jogos são os 105 do Soccerway (a página mostra só os últimos, da 5ª rodada em diante; faltam 27 "
               "das rodadas 1 a 5); sem acesso da 2ª divisão: a 1ª caiu para 10 clubes",
    "2011/12": "10 clubes; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os jogos); os 90 jogos do Soccerway, "
               "com a data, fecham a tabela da RSSSF clube a clube",
    "2018/19": "o Markaz Balata x Thaqafi Tulkarm (2-1 em campo, abandonado aos 80 minutos quando o Markaz Balata saiu de "
               "campo) foi dado 0-3; com isso o Hilal Al-Quds foi campeão com 45 pontos, um à frente do Shabab Al-Khalil e "
               "dois do Markaz Balata. O ogol traz o 2-1 de campo e dá o título ao Markaz Balata",
    "2023/24": "a liga parou depois de 4 rodadas (de 17/8 a 7/10/2023) por causa da guerra; a RSSSF tem os jogos e a tabela "
               "do abandono (\"Table at abandonment\"); 6 jogos da 4ª rodada ficaram sem data (\"tba\") e não foram "
               "jogados",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols."""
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


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in PARCIAL:
        return edicao_parcial(of, r)
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    r["n"] = len(tab)
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    for j in rj:   # a data da RSSSF errada, com a prova (explicacoes.DATA_CORRIGE); o id na ordem da data antiga
        c = DATA_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            j["obs"].append(f"data corrigida (a RSSSF dá {j['data']}): {c[1]}")
            j.update(data_ordem=j["data"], data=c[0])
    if any(k[0] == tp for k in DATA_CORRIGE):
        r["obs"].append(f"{sum(k[0] == tp for k in DATA_CORRIGE)} jogos com a data corrigida: {_FEB28_OBS}")
    sw = F.soccerway(tp) if not rj else []
    if sw:   # a RSSSF só tem a tabela: os jogos do Soccerway (PLE1-002), conferidos com a tabela da RSSSF
        rj = sw
        r["fonte_jogos_sw"] = True
        r["obs"].append(f"jogos pelo Soccerway ({len(sw)}, com a data; a RSSSF, o ogol e a Wikipédia não têm os jogos), "
                        "conferidos com a tabela da RSSSF")
    og = F.ogol(tp)
    # correções com prova (explicacoes.py) nos jogos do ogol
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    if tab and all(x["jogos"] is not None for x in tab):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    liga = list(rj)
    if rj:
        r["fonte_jogos"] = "Soccerway" if r.get("fonte_jogos_sw") else "RSSSF"
        if og:
            r["obs"].append("jogos pela RSSSF; o ogol confere os placares")
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    # placares RSSSF x ogol (o jogo dado da RSSSF vale sobre o placar de campo do ogol)
    if rj and og:
        outro = casar(liga, og)
        # a data da RSSSF que põe um clube em dois jogos no dia: fica a do ogol, quando com ela o clube não joga duas vezes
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
        # o jogo do ogol com o mando trocado (o mesmo par, ao contrário, no mesmo dia) casa também
        usados_og = {id(v) for v in outro.values()}
        for j in liga:
            if id(j) in outro:
                continue
            x = next((x for x in og if id(x) not in usados_og and (x["mandante"], x["visitante"]) == (j["visitante"], j["mandante"])
                      and x["data"] == j["data"]), None)
            if x:
                outro[id(j)] = dict(x, mandante=j["mandante"], visitante=j["visitante"], gm=x["gv"], gv=x["gm"], trocado=True)
                usados_og.add(id(x))
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if not x:
                continue
            if j.get("awd"):
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                    j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']} (o placar de campo)")
                continue
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]) and not x.get("trocado"):
                ok += 1
                continue
            dif += 1
            motivo = OGOL_DIVERGE.get((tp, j["data"], j["mandante"], j["visitante"]))
            txt = (f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol "
                   + (f"{j['visitante']} {x['gv']}-{x['gm']} {j['mandante']}, com o mando trocado)" if x.get("trocado")
                      else f"{x['gm']}-{x['gv']})"))
            r["difs"].append(txt + (": explicado" if motivo else ""))
            if motivo:
                j["obs"].append(motivo)
                r["obs"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({j['data']}): {motivo}")
        for x in og:
            if id(x) not in usados_og:
                r["difs"].append(f"ogol sem par na RSSSF: {x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}")
        r["conf"]["ogol"] = (ok, dif)
        # os jogos do ogol sem placar: os adiados que não houve (ADI) e os decididos fora de campo (DA), que a RSSSF tem
        # como jogo dado
        sp = F.ogol_sem_placar(tp)
        adi = [o for o in sp if o["resultado"] == "ADI"]
        if adi:
            r["obs"].append(f"o ogol tem {len(adi)} jogo(s) adiado(s) sem placar (\"ADI\"), os mesmos que a RSSSF dá sem "
                            "placar (\" - \", \"tba\"): não foram jogados")
        for o in sp:
            if o["resultado"] != "ADI" and not any({j["mandante"], j["visitante"]} == {o["mandante"], o["visitante"]}
                                                   and j.get("awd") for j in liga):
                r["difs"].append(f"ogol sem placar ({o['resultado']}): {o['data']} {o['mandante']} x {o['visitante']}")
    mando_repetido(liga, og, r)
    liga += extra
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
    elif esperados and n_liga < esperados and rj:
        r["obs"].append(f"{n_liga} dos {esperados} jogos da tabela (" + ("o Soccerway só mostra estes"
                        if r.get("fonte_jogos_sw") else "a RSSSF não tem os outros") + ")")
    # tabela da RSSSF x tabela da Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    n_wiki = 0
    # a tabela do artigo de antes do fim (2015/16, 2023/24): não confere
    menos = sum(1 for c, x in tab0.items() if c in wt and wt[c]["jogos"] < x["jogos"])
    if wt and tab0 and menos > len(tab0) / 2:
        r["obs"].append(f"a tabela do artigo da Wikipédia é de antes do fim ({sum(w['jogos'] for w in wt.values()) // 2} "
                        f"jogos, contra {sum(x['jogos'] for x in tab0.values()) // 2} da RSSSF): não confere")
        wt = {}
    for c, x in tab0.items():
        w = wt.get(c)
        if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            n_wiki += 1
            r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                             f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if wt and tab0:
        r["conf"]["Wikipédia (tabela)"] = (len([c for c in tab0 if c in wt]) - n_wiki, n_wiki)
        faltam = set(tab0) ^ set(wt)
        if faltam:
            r["difs"].append(f"tabela RSSSF x Wikipédia: clubes só numa das duas: {sorted(faltam)}")
    fecha = n_liga >= (esperados or 1) and not any(d.startswith("tabela,") for d in r["difs"])
    if n_wiki and fecha:
        r["obs"].append(f"a tabela do artigo da Wikipédia difere da da RSSSF em {n_wiki} clube(s); a da RSSSF fecha com os "
                        f"jogos e fica")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento da parada")
    r["clf"], r["pub"] = classificacao(tp, of, tab, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def mando_repetido(jogos: list[dict], og: list[dict], r: dict) -> None:
    """O par de clubes com os dois jogos com o mesmo mando na lista da RSSSF: o jogo que o ogol traz no mesmo dia (ou no
    dia seguinte) com o mando e o placar invertidos fica com o mando do ogol. Sem o ogol, fica como na lista (a
    varredura avisa)."""
    pares = Counter((j["mandante"], j["visitante"]) for j in jogos if j["fase"] == "Liga")
    for (m, v), n in pares.items():
        if n != 2 or pares.get((v, m)):
            continue
        dois = [j for j in jogos if (j["mandante"], j["visitante"]) == (m, v) and j["fase"] == "Liga"]
        for j in dois:
            x = next((x for x in og if (x["mandante"], x["visitante"]) == (v, m) and (x["gm"], x["gv"]) == (j["gv"], j["gm"])
                      and x["data"] and j["data"]
                      and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1), None)
            if x:
                antes = f"{m} {j['gm']}-{j['gv']} {v}"
                j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"])
                j["obs"].append(f"mando trocado: a lista da RSSSF dá {antes}, com o mesmo mando do outro jogo do par; o "
                                f"ogol dá {v} {x['gm']}-{x['gv']} {m} em {x['data']}")
                r["obs"].append(f"{v} x {m} ({j['data']}): mando trocado pelo ogol (na lista da RSSSF os dois jogos têm o "
                                f"{m} na frente)")
                break


def classificacao(tp: str, of: dict, tab: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp = of["campeao"]
    fonte_pub = lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})"
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for x in tab]
    ordem = list(tab)
    if camp:
        ordem = sorted(ordem, key=lambda x: 0 if x["clube"] == camp else 1)
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        obs = ""
        if tp == "2008/09" and x["clube"] in ("Shabab Al-Khalil", "Markaz Askar"):
            obs = "empatou em 10º com 32 pontos; o desempate (Shabab Al-Khalil 2-1 Markaz Askar) decidiu a vaga na Division A"
        if i in REBAIXADO_POS.get(tp, {}) and sit != "campeao":   # a queda que a tabela não marca (30/12/2026)
            sit = "rebaixado"
            obs = "; ".join(o for o in (obs, REBAIXADO_POS[tp][i]) if o)
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs})
    return clf, pub


def edicao_parcial(of: dict, r: dict) -> dict:
    """As edições antigas só com o que a página da temporada tem (PARCIAL): a classificação sem números (os pontos em
    1976/77) e, na tabelas_publicadas, a mesma lista."""
    tp = of["temporada"]
    p = PARCIAL[tp]
    fid = F.ler_rsssf.ARQUIVO.get(tp, "")[:-5]
    fonte = "RSSSF (lista de campeões)" if tp in SO_LISTA else f"RSSSF ({fid}: {p['secao']})"
    nomes = [(clube(n, tp), n, pt, nota) for n, pt, nota in p["clubes"]]
    assert all(c for c, *_ in nomes), (tp, nomes)
    if of["campeao"]:
        assert nomes[0][0] == of["campeao"], (tp, nomes[0][0], of["campeao"])
    r["clf"] = [{"posicao": k, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                 "gols_pro": None, "gols_contra": None, "pontos": pt, "ajuste_pontos": "",
                 "situacao": "campeao" if c == of["campeao"] else "", "fonte": fonte, "observacao": nota}
                for k, (c, n, pt, nota) in enumerate(nomes, 1)]
    if len(nomes) > 1 and tp not in SO_LISTA:
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": k, "nome_fonte": n, "clube": c, "jogos": None,
                     "vitorias": None, "empates": None, "derrotas": None, "gols_pro": None, "gols_contra": None,
                     "pontos": pt, "fonte": fonte} for k, (c, n, pt, nota) in enumerate(nomes, 1)]
    r["n"] = p["n"] or 0
    if len(nomes) == 1:
        r["formato"] = "só o campeão (a RSSSF não tem a tabela)"
    elif p["n"] == len(nomes):
        r["formato"] = f"pontos corridos, {p['n']} clubes (só a ordem final, sem os números)"
    else:
        r["formato"] = f"só os {len(nomes)} primeiros" + (" com os pontos" if any(pt for *_, pt, _ in nomes) else "") + \
            " (a RSSSF não tem a tabela inteira)"
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"])
    r["ordem_fase"] = {"Liga": 0}
    r["esperados_total"] = None
    return r


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # o desempate pelo 10º lugar
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    turno = "turno único" if tp in ("2005/06", "2008/09") else "dois turnos"
    s = f"pontos corridos, {r['n']} clubes, {turno}"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada)" if tp != "2005/06" else " (só as 7 primeiras rodadas; o fim não se sabe)"
    if any(j["fase"] == "Desempate do 10º lugar" for j in r["jogos"]):
        s += ", com desempate pelo 10º lugar"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # os nomes da RSSSF: "First Division (West Bank)" em 1976/77 e 1979; "Premier League (West Bank)" / "West Bank Premier
    # League" de 1980 a 2008/09; "Division A" em 2009/10; "West Bank League" (a liga profissional) de 2010/11 em diante
    if tp in ("1976/77", "1979"):
        return f"West Bank First Division {tp}"
    if tp <= "2009/10":
        return f"West Bank Premier League {tp}"
    return f"West Bank League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    for o in oficiais:
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
    ed_l, fa_l, pa_l, cf_l, pu_l, co_l = [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("co_campeao")) if c}
        vice = "" if of.get("sem_campeao") else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else "")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice, "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "jogo único"})
        gols_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # data_ordem: o dia que ordena os ids quando a data do pacote é outra (D-259: o jogo completado fica com o dia do
        # início e o id na ordem do dia do fim, como antes)
        if tp == "2008/09":   # as rodadas de agosto de 2008 iam para 2009 (conferência de 30/12/2026): o id na ordem de antes
            for j in r["jogos"]:
                if j["data"] and j["data"].startswith("2008-08") and not j.get("data_ordem"):
                    j["data_ordem"] = "2009" + j["data"][4:]
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": "",
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        n_liga = sum(1 for j in jogos if j["fase"] == "Liga")
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": 0, "observacao": "; ".join(r["difs"][:3])})
    # as grafias de cada fonte (RSSSF nas rodadas, ogol, Wikipédia)
    for r in res:
        tp = r["tp"]
        ini = anos(tp)[0]
        if tp in F.ler_rsssf.ARQUIVO and tp not in PARCIAL:
            for j in F.ler_rsssf.pagina(tp)["jogos"]:
                for nm in (j["mandante"], j["visitante"]):
                    if clube(nm, tp):
                        nomes_fonte[clube(nm, tp)]["rsssf"].add((nm, ini))
        for o in F._ogol_bruto(tp):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, ini))
        for w in F.wiki_tabela(tp):
            nomes_fonte[w["clube"]]["wikipedia"].add((w["nome"], ini))
        for j in F.soccerway(tp):
            for c, nm in zip((j["mandante"], j["visitante"]), j["nomes"]):
                nomes_fonte[c]["soccerway"].add((nm, ini))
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
        "slug": "ple-1", "nome": "Campeonato Palestino", "nome_curto": "Palestino", "tipo": "liga", "nivel": 1,
        "pais": "PLE", "pais_nome": "Palestina", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Palestino",
        "menu_painel": "Palestina · 1ª divisão", "do_painel": "do Campeonato Palestino", "o_painel": "o Campeonato Palestino",
        "observacao": "a liga da Cisjordânia (West Bank Premier League, a que dá a vaga na AFC), de 1976/77 a 2023/24, pela "
                      "lista de campeões da RSSSF; as temporadas antigas (até 1997 e 2006/07) só com o campeão ou os "
                      "primeiros; 1986/87, 2005/06 e 2023/24 sem campeão; a liga de Gaza, o \"Palestine Championship\" de "
                      "1996 a 2002 e o campeonato do Mandato não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "PLE", "nome": "Palestina", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, 0 gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:3])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
