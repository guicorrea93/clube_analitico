"""Monta o pacote do Campeonato Mongol (mng-1) em data/coleta/mng-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1955 a 2025/26, as 58 edições da lista de
  campeões da RSSSF, mongchamp.html). Campeão e vice: a lista (campeoes.py).
  - National Championship, de 1955 a 1995: os 27 anos com o campeão conhecido, só com o campeão; o pódio (PODIO) em
    1970, 1974, 1985, 1987 e 1989, e a final em 1987 e 1989 (explicacoes.EXTRAS). Os anos "not known" (1956 a 1963, 1986,
    1991 a 1993), "not held" (1965) e "not played?" (1977) ficam fora; os campeões que só a Wikipédia dá (1986, 1991,
    1992, 1993) também (decisão do Guilherme).
  - MFF League, de 1996 a 2025/26 (31 temporadas): só os três primeiros (PODIO) em 1996 e de 1998 a 2002; em fases
    (parte2.FASES) em 1997, 2003 a 2011, 2013 e 2014; a fase regular e os grupos do título e de baixo com os pontos
    levados (parte2.ACUMULADAS) em 2019 e 2025/26; tabela única em 2012, de 2015 a 2018 e de 2020 a 2024/25. 2006 sem
    campeão (a MFF não conta o título; decisão do Guilherme). Fora a temporada de transição de 2026 (MFF Development
    League).
- Jogos: da RSSSF (as rodadas, com a data; fontes.rsssf_jogos); o ogol confere (de 2011 a 2025/26, menos 2016, que o ogol não tem).
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o mata-mata e depois cada fase.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Bloco de regras comuns (30/12/2026): a ordem das temporadas em fases sem a posição no grupo antes dos pontos (D-263,
  D-268; parte2.classificacao); D-246 (o dia com "?", 2003); D-228 no formato comum (2010).

Uso: python coleta/mng-1/importar.py [temporada ...]   (ex.: 2007 2019)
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
from clubes_mng import CLUBES, clube  # noqa: E402
from explicacoes import ARTILHEIRO_WIKI  # noqa: E402
from explicacoes import AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, EXTRAS, JOGO_CORRIGE, TABELA_RSSSF, VICE  # noqa: E402
from explicacoes import GRAFIAS, MANDO, NOTA_JOGO  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mng-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {"2022/23": 3}   # 4 dos 9 clubes com pontos tirados
# as temporadas em fases (parte2.FASES) e as de pontos acumulados (parte2.ACUMULADAS)
PARTE_2 = set(parte2.FASES)
# as edições com só o pódio, sem números: temporada -> [(clube, nota)] na ordem (as páginas da RSSSF da temporada:
# "Champion: ... Runner-up: ... Third: ...", "Top of Final Ranking", "Champions: ... Runners-Up: ... Third: ...")
PODIO: dict[str, list[tuple[str, str]]] = {
    "1970": [("Aldar", "invicto (RSSSF: \"unbeaten\")"), ("Khudulmur", ""), ("Darkhan", "")],
    "1974": [("Aldar", ""), ("Zamchin", ""), ("Darkhan", "")],
    "1985": [("Khuch", ""), ("Friendship Darkhan", "o time da base militar soviética (RSSSF: \"represents Soviet military "
                                                  "base\")"), ("Labour Ulan Bator", "")],
    "1987": [("Sukhe-Bator", "o distrito Sükhbaatar de Ulaanbaatar (RSSSF: \"Sukhe-Bator District\")"),
             ("Strength", "o clube da segurança pública (RSSSF: \"'Strength' (Public Security Sports Association)\")"),
             ("October District", "o distrito Oktyabr de Ulaanbaatar (RSSSF: \"'October' District (Ulan-Bator)\")")],
    "1989": [("Khudulmur", "4º título (RSSSF: \"won Mongolian championship for the 4th time\")"), ("Suhbaator", "")],
    "1996": [("Erchim", ""), ("Biznesijn Cengeruud", "RSSSF: \"Business (Biznesijn Cengeruud)\""), ("Tasyn Suudal", "")],
    "1998": [("Erchim", ""), ("Delger", ""), ("Dinozavr", "")],
    "1999": [("ITI Bank-Bars", "RSSSF: \"ITI Bank-Bars (aka CHOTS)\""), ("Erchim", ""), ("Bajangol", "")],
    "2000": [("Erchim", ""), ("Sonor", ""), ("Bajangol", "")],
    "2001": [("Khangarid", ""), ("Mon-Uran", ""), ("Sonor", "")],
    "2002": [("Erchim", ""), ("Khangarid", ""), ("Darchan", "3º lugar dividido com o Mon-Uran (RSSSF: \"Third: Darchan "
                                                           "and Mon-Uran\")"),
             ("Mon-Uran", "3º lugar dividido com o Darkhan (RSSSF: \"Third: Darchan and Mon-Uran\"); a ordem entre os dois "
                          "não é conhecida")],
}
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia (nenhuma: a RSSSF tem todas)
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
# rebaixados que a tabela não marca: temporada -> {clube: motivo}
REBAIXADOS: dict = {
    # MNG1-001 (revisão de 02/01/2027): o 9º e último de 2015 não está na liga de 2016 (os 8 de cima de 2015 e os dois
    # promovidos da 1st League de 2015) e a tabela da 1st League de 2016 da RSSSF o marca "[R]" (o que veio de cima)
    "2015": {"Soyombiin Barsuud": "rebaixado: a tabela da 2ª divisão (1st League) de 2016 da RSSSF o marca \"[R]\" "
                                  "(\"3.Soëmbyn Barsuud 17 10 1 6 47-27 31 [R]\"), e a liga de 2016 não o tem"},
    # D-319 (02/01/2027): o último em campo, que ficou na 1ª divisão pela desistência ou exclusão de outro, fica com a
    # marca de rebaixado e a nota
    "2021/22": {"BCH Lions": "último em campo; ficou na 1ª divisão pela desistência ou exclusão do Athletic 220 (RSSSF: "
                             "\"BCH Lions reprieved from relegation due to withdrawal or exclusion Athletic 220 FC\"); com a "
                             "marca de rebaixado pela D-319"},
    "2021": {"Khoromkhon": "perdeu a repescagem contra o Tuv Buganuud (3-4 e 1-2; RSSSF: \"Tuv Buganuud promoted, "
                           "Khoromkhon relegated\"), que fica fora do pacote"},
    "2022/23": {"BCH Lions": "perdeu a repescagem contra o Bavarians (0-2 e 3-6; RSSSF: \"Bavarians promoted, BCH Lions "
                             "relegated\"), que fica fora do pacote"},
}
TEXTO_TEMPORADA = {
    "1955": "o primeiro campeonato nacional (RSSSF: \"The first national championship was apparently held in 1955\"); "
            "o vice foi o time reserva do Soyol (\"Soyol (2nd team)\")",
    "1970": "a RSSSF só tem o pódio (fonte: Novosti Mongolii, 8/8/1970)",
    "1974": "a RSSSF só tem o pódio (\"Top of Final Ranking\"; fonte: Deutsches Sportecho, 1974)",
    "1985": "a RSSSF só tem o pódio (\"National Championship (biennial)\"; fonte: [MB 86])",
    "1987": "13 clubes; a RSSSF só tem o pódio e a final (fonte: Xinhua)",
    "1989": "a RSSSF só tem a final (fonte: Deutsches Sportecho, 13/9/1989)",
    "1995": "o campeão foi a seleção das universidades (RSSSF: \"Idsskh (Mongolian All-University Team)\")",
    "1996": "a primeira temporada da MFF League (liga semiprofissional); a RSSSF só tem os três primeiros",
    "1997": "os dois turnos vêm só nas tabelas de confrontos (sem o mando e sem a data); depois os 3 primeiros da tabela "
            "geral e o HET, que não jogou a liga (a Wikipédia: \"It is not clear how they became involved at this stage\"), "
            "jogaram as semifinais em ida e volta, o 3º lugar e a final",
    "2002": "a RSSSF só tem o pódio, com o 3º lugar dividido (\"Third: Darchan and Mon-Uran\")",
    "2003": "a fase regular, em três turnos (12 jogos por clube), tem os jogos com os autores dos gols, sem a data e sem "
            "dizer o mando (cada par tem dois jogos com o mesmo mandante na lista)",
    "2023/24": "três turnos (27 jogos por clube); um par de clubes tem dois jogos com o mesmo mandante",
    "2024/25": "três turnos (27 jogos por clube); a liga parou depois da eleição da MFF de 28/4/2025 e voltou cinco "
               "semanas depois (RSSSF); o Tuv Azarganuud x Khangarid foi abandonado aos 10 minutos e dado 0-4",
    "2004": "a RSSSF só tem o mata-mata dos 4 primeiros (6 participantes; \"Erchim and Mazaalai eliminted in regular "
            "stage\")",
    "2005": "a RSSSF só tem o mata-mata (5 participantes; \"first round matches eliminated Kharaatsai\")",
    "2006": "jogada em duas fases de grupos de 4 por causa da reforma do único campo de futebol do país; a MFF não conta o "
            "título (decisão do Guilherme de 23/12/2026: sem campeão)",
    "2007": "na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante; o mando dos pares sai da "
            "matriz de resultados da Wikipédia (que dá um jogo para cada lado), onde ela bate com os placares. A RSSSF põe "
            "dois jogos do UB United no mesmo dia, em 28/7 e em 24/8 (o UB United não joga em 1/7 nem em 25/7, e o "
            "Khangarid e o Erchim folgam em 28/7): um dos dois deve ser de outro dia, que não se sabe; ficam as datas da "
            "RSSSF",
    "2008": "na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante, e não há outra fonte com o "
            "mando (nem matriz na Wikipédia, nem o ogol): fica o mando da lista",
    "2010": "um jogo da 7ª rodada só com o vencedor (\"Ulaanbaatar DS   lt  Erchim\"; a tabela: \"missing goals rd 7\"): "
            "fica sem placar, e a tabela conta a vitória do Erchim sem os gols",
    "2011": "o FC Ulaanbaatar, recém-admitido, ganhou a final na prorrogação",
    "2012": "o Ulaanbaataryn Mazaalaynuud desistiu depois do primeiro turno e os jogos dele foram anulados (RSSSF: \"withdrew "
            "after first half of season; all results annulled\"): fica fora da tabela e dos jogos",
    "2022/23": "três turnos (27 jogos por clube); o Ulaanbaatar City desistiu e os jogos dele foram anulados (RSSSF: "
               "\"withdrew; all results annulled\"; o clube fechou)",
    "2025/26": "o SP Falcons desistiu nas férias de inverno e os jogos dele foram anulados; o Erchim desistiu antes da "
               "temporada. O ogol dá o nome do Khovd Broncos (o Khovdyn Khuleguud, código 259894) a vários jogos do Khovd "
               "Western: esses jogos não conferem",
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
        if j.get("ambos"):   # derrota por 0-3 dada aos dois clubes (2015/16, Al-Nasr x Al-Sahel)
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
                t[c]["gols_contra"] += 3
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (TABELA_WIKI; nenhuma na Mongólia)."""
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
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in PODIO or not F.ler_rsssf.ARQUIVO.get(tp):
        return edicao_podio(of, r)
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
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos seria a do clube com os jogos anulados: na Mongólia os que desistiram saem da tabela)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base; o ogol fica para conferir (a RSSSF tem os jogos de todas as temporadas)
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
    elif F.wiki_resultados(tp):   # nem a RSSSF nem o ogol têm os jogos (não acontece na Mongólia)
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
    # (só sobre os jogos do ogol, o mais perto na data: com a RSSSF de base, o outro jogo do mesmo par é outro jogo; em
    # 2012/13 o 1-1 da 1ª rodada virava o 0-3 dado da 15ª)
    do_ogol = [j for j in liga if j["fonte"] == "ogol"]
    for x in (x for x in rj if x["awd"]):
        alvo = casar([x], do_ogol).get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (a temporada sem os jogos na RSSSF: a tabela dela confere os placares do ogol; nenhuma na Mongólia)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1989/90 e de 2009/10 a 2012/13: três turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando):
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
            # (o par com o mesmo placar e o mesmo clube na frente nos dois jogos também bate com a matriz num dos
            # mandos: não é pulado; parecer da revisão de 30/12/2026)
            if atual[0] != atual[1] and all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            # o jogo que fica com o `a` em casa
            cands = [c for c in (jj[0], jj[1]) if placar(c, a) == w_ab and placar(jj[1] if c is jj[0] else jj[0], b) == w_ba]
            com_ogol = ""
            if len(cands) == 2:   # os dois jogos com o mesmo placar: a matriz não diz qual é de cada mando; o ogol, pela data
                cands = [c for c in jj if c["data"] and any(o["data"] == c["data"] and (o["mandante"], o["visitante"]) == (a, b)
                                                            for o in og_conf)]
                cands = cands if len(cands) == 1 else []
                com_ogol = " e pelo ogol na data"
            for casa_a in cands[:1]:
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                    if jg["mandante"] != mand:
                        pm = placar(jg, mand)
                        jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1],
                                  lados_trocados=not jg.get("lados_trocados"))
                        jg["obs"].append(f"mando pela matriz de resultados da Wikipédia{com_ogol} (a lista da RSSSF não diz o "
                                         "mando)")
                        viradas += 1
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    if r["fonte_jogos"] == "RSSSF":
        mando_repetido(liga, og_conf, wr, r)
    # o mando da lista da RSSSF contra duas outras fontes (explicacoes.MANDO; MNG1-002)
    for j in liga:
        motivo = MANDO.get((tp, j["data"], j["mandante"], j["visitante"]))
        if motivo:
            j.update(mandante=j["visitante"], visitante=j["mandante"], gm=j["gv"], gv=j["gm"], pm=j["pv"], pv=j["pm"],
                     lados_trocados=not j.get("lados_trocados"))
            j["obs"].append(motivo)
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): {motivo}")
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (nenhum na Mongólia)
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
        n_wiki = sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x Wikipédia"))
        fecha = n_liga >= (esperados or 1) and not any(d.startswith("tabela,") for d in r["difs"])
        if n_wiki and fecha and tp not in TABELA_RSSSF:
            r["obs"].append(f"a tabela do artigo da Wikipédia difere da da RSSSF em {n_wiki} clube(s) (quase sempre 1 ou 2 "
                            f"gols); a da RSSSF fecha com os jogos ({r['fonte_jogos']}) e fica")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def mando_repetido(jogos: list[dict], og: list[dict], wr: dict, r: dict) -> None:
    """O par de clubes com os dois jogos da fase (do grupo) com o mesmo mando na lista da RSSSF (o returno teria o mando
    trocado): o jogo que o ogol traz no mesmo dia (ou no dia seguinte) com o mando e o placar invertidos fica com o mando
    do ogol; sem ele, o jogo cujo placar invertido é o da matriz de resultados da Wikipédia para o outro mando (e o outro
    jogo bate com a matriz no mando dele). Sem segunda fonte, fica como na lista (a varredura avisa)."""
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
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    troca = j.get("lados_trocados")   # o mando trocado depois da leitura: os lados dos autores vêm na ordem da lista
    a = F.ler_rsssf.autores(j["autores"], j["gv"] if troca else j["gm"], j["gm"] if troca else j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    if troca:
        a = (a[1], a[0])
    lados = (j["mandante"], j["visitante"])
    # o gol contra sem o nome ("own goal 63", 2003) fica sem o jogador
    gols = [{"clube": lados[i], "jogador": "" if nome.strip().lower() == "own goal" else re.sub(r"\s+", " ", nome).strip(" .,'"),
             "minuto": mi, "acrescimo": None,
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
        if x["clube"] in REBAIXADOS.get(tp, {}):
            caiu = True
            obs_linha[x["clube"]] = REBAIXADOS[tp][x["clube"]]
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def edicao_podio(of: dict, r: dict) -> dict:
    """As edições só com o campeão (e o vice da lista) ou só com o pódio (PODIO): a classificação sem números e, em 1987
    e 1989, a final (explicacoes.EXTRAS)."""
    tp = of["temporada"]
    nomes = [(clube(n, tp), nota) for n, nota in PODIO.get(tp, [])] or \
        [(c, "") for c in (of["campeao"], of["vice"]) if c]
    fid = F.ler_rsssf.ARQUIVO.get(tp, "")[:-5]
    for e in EXTRAS.get(tp, []):
        j = F._novo(e["mandante"], e["visitante"], e["gm"], e["gv"], e["data"], "RSSSF", fid or "mongchamp", fase=e["fase"])
        j["obs"].append(e["motivo"])
        r["jogos"].append(j)
    fonte = f"RSSSF ({fid}: o pódio)" if tp in PODIO else "RSSSF (lista de campeões)"
    r["clf"] = [{"posicao": k, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                 "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                 "situacao": "campeao" if c == of["campeao"] else "", "fonte": fonte, "observacao": nota}
                for k, (c, nota) in enumerate(nomes, 1)]
    if r["jogos"]:
        r["fonte_jogos"] = "RSSSF"
        r["fases"] = [("Final", "mata_mata", "jogo_unico", "")]
    r["formato"] = ("só o pódio" if tp in PODIO else "só o campeão" + (" e o vice" if len(nomes) > 1 else "")) + \
        (" e a final" if r["jogos"] else "") + " (a RSSSF não tem a tabela)"
    r["ordem_fase"] = {"Final": 0}
    r["esperados_total"] = None
    return r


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


def _tipografia(nome: str) -> str:
    """A grafia sem as diferenças de tipografia: maiúsculas, acentos, hífen ou espaço, apóstrofo, hífen dobrado."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'\-]+", " ", n).strip()


def juntar_grafias(res: list[dict]) -> None:
    """O mesmo jogador escrito de jeitos que só diferem na tipografia (maiúsculas, acentos, hífen, apóstrofo), no mesmo
    clube: fica a grafia mais usada na liga (parecer da revisão de 30/12/2026). Grafias com outra letra ou sem o artigo
    não se juntam: sem prova de que é o mesmo jogador."""
    cont = defaultdict(Counter)
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                cont[(g["clube"], _tipografia(g["jogador"]))][g["jogador"]] += 1
    canon = {}
    for k, c in cont.items():
        if len(c) > 1:
            melhor = sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0]
            for nome in c:
                canon[(k[0], nome)] = melhor
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                g["jogador"] = canon.get((g["clube"], g["jogador"]), g["jogador"])
                # a letra trocada no mesmo clube e temporada (regra comum de 02/01/2027, D-313; explicacoes.GRAFIAS)
                g["jogador"] = GRAFIAS.get((r["tp"], g["clube"], g["jogador"]), g["jogador"])


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # os nomes da RSSSF e da Wikipédia, sem o patrocinador ("Khurkhree", "Mazala"): National Championship até 1995, MFF
    # League (National Football League) de 1996 a 2011, Niislel Lig de 2012 a 2014, National Premier League depois
    if tp <= "1995":
        return f"Mongolian National Championship {tp}"
    if tp <= "2011":
        return f"MFF League {tp}"
    if tp <= "2014":
        return f"Niislel Lig {tp}"
    return f"National Premier League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else
           edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
    juntar_grafias(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("co_campeao")) if c}   # o campeão das edições só com o campeão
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
                         "gols no agregado, gols fora de casa, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j["data"] or "", j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if (tp, j["data"], j["mandante"], j["visitante"]) in NOTA_JOGO:
                obs.append(NOTA_JOGO[(tp, j["data"], j["mandante"], j["visitante"])])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j["gm"] is None and j.get("vencedor") and not j.get("awd"):
                # "lt"/"bt": vitória sem placar conhecido, não W.O. (regra comum de 02/01/2027, RC5-084)
                esp = "vit_m" if j["vencedor"] == j["mandante"] else "vit_v"
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("sem_placar"):
                    obs.append("a RSSSF dá só o vencedor (\"+:-\"), sem placar: fica 3-0, o placar dos jogos dados da época")
                if j.get("ambos"):
                    obs.append("decidido fora de campo: derrota por 0-3 dada aos dois clubes (RSSSF: \"awarded 0-3 loss "
                               "against both\"); no placar, 0-3 ao mandante")
                elif not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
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
        if gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:   # D-75: só quando a segunda fonte (ARTILHEIRO_WIKI) dá o mesmo jogador e os mesmos gols
                topo = max(sum(c.values()) for c in por.values())
                lideres = sorted(p_ for p_, c in por.items() if sum(c.values()) == topo)
                w = ARTILHEIRO_WIKI.get(tp)
                if w and [_tipografia(w[0])] == [_tipografia(x) for x in lideres] and w[1] == topo:
                    ar_l.append({"temporada": tp, "jogador": lideres[0], "clube": por[lideres[0]].most_common(1)[0][0],
                                 "gols": topo, "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}) e Wikipédia en (Mongolian Premier League, Top goalscorers) (D-75)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(x for x in (ed_l[-1]["observacao"], (
                        f"artilheiro: a soma dos gols com autor ({autores_ed} de {gols_ed}) dá {', '.join(lideres)} ({topo})"
                        + (f" e a Wikipédia en (Mongolian Premier League, Top goalscorers), {w[0]} ({w[1]})" if w else " e não há segunda fonte")
                        + "; sem duas fontes iguais, fica de fora (D-75)")) if x)
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for tp in F.OGOL_ID:
        for o in F._ogol_bruto(tp):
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
        "slug": "mng-1", "nome": "Campeonato Mongol", "nome_curto": "Mongol", "tipo": "liga", "nivel": 1,
        "pais": "MNG", "pais_nome": "Mongólia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Mongol",
        "menu_painel": "Mongólia · 1ª divisão", "do_painel": "do Campeonato Mongol", "o_painel": "o Campeonato Mongol",
        "observacao": "o campeonato nacional desde 1955 (National Championship até 1995, só com os campeões e alguns "
                      "pódios) e a MFF League desde 1996 (Niislel Lig de 2012 a 2014, National Premier League desde 2015); "
                      "2006 sem campeão (a MFF não conta o título); a temporada de transição de 2026 não entra"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "MNG", "nome": "Mongólia", "confederacao": "AFC"}])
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
