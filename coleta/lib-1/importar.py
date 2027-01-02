"""Monta o pacote do Campeonato Libanês (lib-1) em data/coleta/lib-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1933/34 a 2025/26, as 64 edições com campeão da
  lista da RSSSF, "Number of Wins (64)", e 2000/01 e 2019/20 sem campeão; os anos sem campeonato, as copas e a 2026/27,
  em andamento, ficam de fora). Campeão: a lista da RSSSF (campeoes.py). A temporada é a da Wikipédia e do ogol, com
  dois anos ("1933/34"; a RSSSF dá o ano final, "1934").
  - só a final: 1933/34 (a Edmond Rubeiz Cup, em mata-mata; a RSSSF só tem a final, Nahda 7-1 DPHB; SO_FINAL);
  - só o campeão (26): 1934/35 a 1972/73, menos 1962/63 (sem tabela em fonte nenhuma);
  - só a tabela: 1962/63 (só os jogos e os pontos, turno único, SO_PONTOS) e 1974/75 ("Reported Final Table", com
    números que não fecham, TABELA_RSSSF);
  - com jogos: 1987/88 a 2025/26 (de 1987/88 a 2009/10 e de 2012/13 a 2024/25 pela RSSSF; 2010/11 e 2011/12 pela matriz
    de resultados da Wikipédia, sem a data; 2025/26 pelo ogol, só a fase regular);
  - em fases: 1991/92 (grupos e mata-mata, parte2.FASES), 2002/03, 2020/21 e 2021/22 (segunda fase com os pontos
    inteiros da primeira, parte2.ACUMULADAS) e 2022/23 a 2025/26 (com a metade dos pontos, parte2.METADE);
  - sem campeão: 2000/01 (anulada pelo escândalo de manipulação: os jogos da temporada inteira e a tabela "revogada"
    da RSSSF) e 2019/20 (3 rodadas, depois parada e cancelada: os jogos e a tabela do abandono).
- Jogos: da RSSSF (as rodadas, com a data); o ogol e a matriz da Wikipédia conferem onde houver.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol e
  RSSSF x matriz da Wikipédia nos placares.

Uso: python coleta/lib-1/importar.py [temporada ...]   (ex.: 1987/88 2000/01)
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
from clubes_lib import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_RSSSF, AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, JOGO_CORRIGE, SUSPENSO,  # noqa: E402
                         TABELA_RSSSF, VICE)
from explicacoes import NAO_REBAIXADO, REBAIXADO, SEGUNDA_FONTE_ART  # noqa: E402
from explicacoes import DATA_JOGO, GRAFIA_UMA_LETRA, MESMO_JOGADOR, NOME_EPOCA  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "lib-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1, "Desempate do rebaixamento": 2, "Final": 1}
# pontos por vitória quando a tabela não deixa ver (1962/63: só os jogos e os pontos)
PONTOS_VITORIA: dict[str, int] = {"1962/63": 2, "1987/88": 2}
# as temporadas em fases pela RSSSF (parte2.py)
PARTE_2 = set(parte2.FASES)
ACUMULADAS = set(parte2.ACUMULADAS)
METADE = set(parte2.METADE)
# as que ainda faltam (nenhuma)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem (2000/01: a Wikipédia tem a tabela oficial provisória, só com os 5 clubes não
# envolvidos na manipulação e os 8 jogos de cada um; a RSSSF, a revogada, com todos os jogos)
SEM_WIKI: set = {"2000/01"}
# a classificação que a RSSSF dá só com os jogos e os pontos (1962/63: " 1.Homenetmen   7   12  Champions", tabela do
# jornal Le Jour de 19/04/1963; o Salam com os números inteiros, 0-0-7): [(nome, jogos, pontos, observação)]
SO_PONTOS: dict = {
    "1962/63": [("Homenetmen", 7, 12, "Champions"), ("Racing club", 7, 10, ""), ("Jeunesse sportive", 7, 10, ""),
                ("Nejmeh", 7, 8, ""), ("Homenmen", 7, 7, ""), ("Safa", 7, 5, ""), ("Cercle de la Sagesse", 7, 4, ""),
                ("Salam", 7, 0, "")],
}
# só a final (1933/34: "top level championship contested in knock-out format for the Edmund Rubeiz Cup")
SO_FINAL = {"1933/34"}
# só a tabela do meio do turno (nenhuma)
MEIO_TURNO: set = set()
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
TEXTO_TEMPORADA = {
    "1933/34": "primeira edição, a Edmond Rubeiz Cup, em mata-mata (RSSSF: \"top level championship contested in "
               "knock-out format for the Edmund Rubeiz Cup\"; a Wikipédia: \"began in May 1934 as the Edmond Rubeiz "
               "Cup\"); só a final é conhecida, sem a data",
    "1962/63": "a RSSSF só tem os jogos e os pontos de cada clube (2 pontos por vitória; fonte: o jornal Le Jour de "
               "19/04/1963); \"the F.L.F.A. committee decided to base the championship on a single round robin\"",
    "1974/75": "a RSSSF só tem a tabela \"reported\" (a publicada na época), sem os jogos",
    "1987/88": "primeira temporada depois de 13 anos de guerra, toda jogada em 1988 (de abril a outubro); o Nejmeh e o "
               "Tadamon Beirut desistiram no 1º turno e todos os jogos deles foram anulados; o Safa e o Shabiba Mazraa "
               "desistiram no 2º turno e só os jogos do 1º turno valeram; Safa, Salam Zgharta, Shabab Al-Sahel e "
               "Shabiba Mazraa perderam 4 pontos por brigas da torcida (RSSSF)",
    "1989/90": "nominalmente 1989/90, mas jogada toda em 1990 (RSSSF); o Riyada Wal Adab desistiu depois da 3ª rodada e "
               "os jogos dele foram anulados",
    "1992/93": "o Salam Zgharta e o Harakat Al-Shabab empataram em 12º (30 pontos): repescagem do rebaixamento em jogo "
               "único (0-0) e jogo extra (Salam 1-0 na prorrogação); o Harakat caiu. O Homenetmen perdeu 4 pontos por "
               "não comparecer à 8ª rodada",
    "1997/98": "a RSSSF dá as datas no formato dd/mm e não tem as datas das rodadas 19, 22 e 23 nem os jogos das "
               "rodadas 24 a 26",
    "2000/01": "os jogos da temporada inteira e a tabela \"revogada\" da RSSSF (\"Revoked Final Table\"); os 6 jogos "
               "manipulados ficaram com a derrota por 0-2 dada aos dois clubes; a federação primeiro anulou os jogos "
               "dos 7 clubes envolvidos (a tabela oficial provisória, só com Ansar, Nejmeh, Sagesse, Racing e "
               "Homenetmen, deu o título ao Ansar) e em outubro de 2001 cancelou o campeonato: sem campeão, sem "
               "rebaixamento, e dois clubes subiram (Bourj e Ahed)",
    "2019/20": "a liga parou em 21/01/2020 pelos protestos, depois de 3 rodadas, e foi cancelada em 28/05/2020 pela "
               "covid-19, com todos os resultados anulados; ficam os 15 jogos e a tabela do abandono",
    "2025/26": "a RSSSF e a Wikipédia só têm as tabelas; os jogos da fase regular vêm do ogol (116 com placar dos 121) "
               "e, os 4 adiados das rodadas 5 e 6 que o ogol não tem, de outras fontes (explicacoes.JOGOS_EXTRA, "
               "30/12/2026: Racing Beirut 1-6 Safa e Shabab Al-Sahel 1-1 Al-Ansar em 02/12/2025, Safa 1-0 Shabab "
               "Al-Sahel e Al-Ansar 4-1 Al-Bourj em 30/12/2025, os placares que a tabela da RSSSF pede); fica de fora o "
               "Racing Beirut x Al-Mabarra de 11/06/2026, sem placar no ogol (\"ANU\"; pela tabela da RSSSF, Al-Mabarra "
               "1-0, sem fonte). O Al-Bourj desistiu "
               "em janeiro de 2026, depois de 11 jogos (RSSSF: \"Withdrew\"; os jogos que faltavam foram cancelados). "
               "A liga parou de março a maio de 2026 pelos ataques israelenses e acabou em julho; a segunda fase fica "
               "só com as tabelas",
    "2010/11": "a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data",
    "2011/12": "a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data",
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
        if j.get("ambos"):   # derrota por 0-2 dada aos dois clubes (2000/01, os jogos manipulados)
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
                t[c]["gols_contra"] += j["gv"]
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
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": ob, "secao": "Final Table"}
               for k, (n, jg, pt, ob) in enumerate(SO_PONTOS[tp], 1)]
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
    if tp in MEIO_TURNO:   # só a tabela do meio do turno: em tabelas_publicadas; a classificação, só o campeão
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                     "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                     "gols_contra": x["gc"], "pontos": x["pontos"],
                     "fonte": f"RSSSF ({fid}: tabela do meio do turno, {x['jogos']} jogos)"} for x in tab]
        r["clf"] = [{"posicao": 1, "clube": of["campeao"], "jogos": None, "vitorias": None, "empates": None,
                     "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                     "situacao": "campeao", "fonte": "RSSSF (lista de campeões; a página só tem a tabela do meio do turno)",
                     "observacao": ""}]
        r["formato"] = formato(tp, r)
        return r
    if tp in SO_FINAL:
        return so_final(r)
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
            if "data" in muda and muda["data"] is None:   # sem a data, sem a hora do ogol
                j["hora"] = None
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (quem desistiu com os jogos anulados vem sem números, "-.Nejmeh  withdrew" em 1987/88, e não entra)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (ela fecha a tabela final em todas as temporadas completas e o ogol não); o
    # ogol fica para conferir
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # o que falta no ogol, pela matriz da Wikipédia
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
    elif F.wiki_resultados(tp):   # 2010/11 e 2011/12: nem a RSSSF nem o ogol têm os jogos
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
    # (só sobre o jogo do ogol casado pela data: com os jogos da RSSSF o jogo dado já está na lista, e o primeiro jogo do
    # mesmo par podia ser o outro jogo do par, quando a lista repete o mando; 2000/01: o Shabab 0-3 Akha'a Ahli de 27/01
    # virava 0-2, a derrota dada aos dois no jogo manipulado de 15/04)
    og_casado = casar([x for x in rj if x["awd"]], [j for j in liga if j["fonte"] != "RSSSF"])
    for x in (x for x in rj if x["awd"]):
        if any(j is x for j in liga):
            continue
        alvo = og_casado.get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par: a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, ou os dois virados; 2009/10: 2 jogos):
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
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia : fica a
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título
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
    if r["fonte_tabela"] == "RSSSF" and tp not in SEM_WIKI:
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela " +
                        ("revogada da RSSSF (a de todos os jogos)" if tp == "2000/01" else "no momento do abandono"))
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def so_final(r: dict) -> dict:
    """1933/34: só a final (a RSSSF: "Final / Nahda 7-1 DPHB"), sem a data; campeão e vice pela final."""
    tp, of = r["tp"], r["of"]
    js = [dict(j, fase="Final") for j in F.rsssf_jogos(tp, todos=True) if re.match(r"(?i)^final", j["secao"])]
    assert len(js) == 1, js
    j = js[0]
    j["obs"].append("só a final é conhecida, sem a data; o mando não é conhecido (fica a ordem da RSSSF)")
    r["jogos"], r["fonte_jogos"], r["fonte_tabela"] = js, "RSSSF", "RSSSF"
    venc = vencedor(j)
    perd = j["visitante"] if venc == j["mandante"] else j["mandante"]
    if venc != of["campeao"]:
        r["difs"].append(f"o campeão da lista ({of['campeao']}) não é o vencedor da final ({venc})")
    r["clf"] = [{"posicao": k, "clube": c, "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
                 "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                 "situacao": "campeao" if k == 1 else "", "fonte": "RSSSF (a final)",
                 "observacao": "campeão (venceu a final)" if k == 1 else "vice (perdeu a final)"}
                for k, c in enumerate((venc, perd), 1)]
    r["n"] = 2
    r["fases"] = [("Final", "mata_mata", "jogo_unico", "")]
    r["formato"] = "mata-mata (Edmond Rubeiz Cup; só a final é conhecida)"
    r["esperados"] = r["esperados_total"] = 1
    return r


def _sem_minuto(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """Os autores sem o minuto ("[Malam Boubakar (2), Hassan Rahal (2); Babkin Malikian]"), com o minuto em parte.
    Autor desconhecido ("?") ou um lado sem nome: None (o texto fica em gols_texto)."""
    s = (txt or "").strip().lstrip("[").rsplit("]", 1)[0]
    if not s or "?" in s:
        return None
    lados = s.split(";") if gm and gv else ([s, ""] if gm else ["", s])
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z'][A-Za-z'. -]*?)(?:\s+(\d+)(?:\+(\d+))?\s*(pen|og)?)?\s*(?:\((\d+)\))?\s*(?:\((pen|og)\))?",
                             item)
            if not m:
                return None
            tipo = m.group(4) or m.group(6)
            tipo = "contra" if tipo == "og" else "penalti" if tipo == "pen" else "normal"
            minuto = int(m.group(2)) + int(m.group(3) or 0) if m.group(2) else None
            gols += [(m.group(1).strip(), minuto, tipo)] * int(m.group(5) or 1)
        saida.append(gols)
    if (len(saida[0]), len(saida[1])) != (gm, gv):
        return None
    return saida[0], saida[1]


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    lados = (j["mandante"], j["visitante"])
    if not a or sum(len(x) for x in a) != j["gm"] + j["gv"]:
        a = _sem_minuto(j["autores"], j["gm"], j["gv"]) or a
    if not a:
        return [], j["autores"].strip("[] ")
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
    # a repescagem do rebaixamento (1992/93: jogo e jogo extra entre os empatados em 12º): o perdedor do último jogo cai
    rep = [j for j in liga if j["fase"] == "Desempate do rebaixamento"]
    caiu_rep = set()
    if rep:
        ult = rep[-1]
        v = vencedor(ult)
        p_ = ult["visitante"] if v == ult["mandante"] else ult["mandante"]
        if v:
            caiu_rep.add(p_)
            obs_linha[v] = "ficou na 1ª divisão pela repescagem do rebaixamento"
            obs_linha[p_] = "rebaixado pela repescagem do rebaixamento"
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota) or x["clube"] in caiu_rep
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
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
        saida.append((f, "mata_mata", "jogo_unico", ""))   # os desempates do título e do rebaixamento
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "só o campeão (sem a tabela nem os jogos)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return f"pontos corridos, {r['n']} clubes (só os jogos e os pontos da tabela final)"
    if tp in MEIO_TURNO:
        return f"pontos corridos, {r['n']} clubes (só a tabela do meio do turno e o campeão)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (anulada)" if tp == "2000/01" else " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if any(j["fase"] == "Desempate do rebaixamento" for j in r["jogos"]):
        s += ", com desempate do rebaixamento (jogo e jogo extra)"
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
    # o nome dos artigos da Wikipédia ("1987–88 Lebanese Premier League"); 1933/34 foi a Edmond Rubeiz Cup
    if tp == "1933/34":
        return "Edmond Rubeiz Cup 1933/34"
    return f"Lebanese Premier League {tp}"


def rebaixamento(cf_l: list[dict]) -> None:
    """Revisão de 30/12/2026: os rebaixados que a página prova e os readmitidos (explicacoes.REBAIXADO e NAO_REBAIXADO)."""
    achou = set()
    for c in cf_l:
        t, cl = c["temporada"], c["clube"]
        for tab, sit in ((REBAIXADO, "rebaixado"), (NAO_REBAIXADO, "")):
            nota = tab.get(t, {}).get(cl)
            if nota and c["situacao"] != "campeao":
                c["situacao"] = sit
                c["observacao"] = "; ".join(x for x in (c.get("observacao") or "", nota) if x)
                achou.add((t, cl))
    falta = [(t, cl) for tab in (REBAIXADO, NAO_REBAIXADO) for t, d in tab.items() for cl in d if (t, cl) not in achou]
    if falta:
        raise SystemExit(f"rebaixamento: clube fora da classificação: {falta}")


def _chave_nome(nome: str) -> str:
    """O nome sem acento, caixa, apóstrofo e hífen (a junção de grafias do mesmo jogador)."""
    import unicodedata
    n = re.sub(r"['’‘`´ʻʼ]", "", nome.replace("ı", "i"))
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z]+", " ", n).split())


def _maiusculas(nome: str) -> bool:
    """O primeiro e o último nome com a maiúscula ("Mohammad Kassas", não "Mohammad kassas" nem "wAlid Al-Miri")."""
    p = [w for w in re.split(r"[\s.]+", nome.strip(" *}")) if w and w[0].isalpha()]
    return bool(p) and p[0][0].isupper() and p[-1][0].isupper() and not (len(p[0]) > 1 and p[0][1].isupper() and
                                                                           p[0][0].islower())


def grafias(jogos: list[dict], curtos: bool = False) -> tuple[int, int]:
    """Recado da revisão de 02/01/2027 (regra comum d): as grafias do mesmo autor no mesmo clube e temporada ficam com
    uma só, a mais usada: (1) as que só mudam por acento, caixa, espaço, apóstrofo ou hífen; (2) o nome curto, só o
    sobrenome, com o nome com inicial ou prenome, quando ele é o único com aquele sobrenome no clube e na temporada (a prova do
    nome curto; com dois ou mais, como "S.Kutsov" e "V.Kutsov", ficam separados), só com curtos (a kgz-1, KGZ1-006; nas
    outras ligas o nome curto só junta com prova). Fica a grafia sem sobra da página ("*", "}"), com a maiúscula no
    primeiro e no último nome e, entre essas, a mais usada. Devolve (pares, curtos)."""
    por = defaultdict(Counter)
    for j in jogos:
        for g in j.get("gols") or []:
            if g.get("jogador"):
                por[g["clube"]][g["jogador"]] += 1
    troca, n1, n2 = {}, 0, 0
    for c, cont in por.items():
        grupos = defaultdict(list)
        for nm in cont:
            grupos[_chave_nome(nm).replace(" ", "")].append(nm)   # (o espaço também: "P J Jose" = "PJ Jose")
        final = {}
        for k, nms in grupos.items():
            alvo = max(nms, key=lambda x: (not re.search(r"[*{}\[\]´`]", x), _maiusculas(x), cont[x], len(x), x))
            for nm in nms:
                if nm != alvo:
                    troca[(c, nm)] = alvo
                    n1 += 1
            final[k] = sum(cont[x] for x in nms), alvo
        longos = defaultdict(list)   # sobrenome -> os nomes com mais de uma parte
        for k, (_, alvo) in final.items():
            partes = _chave_nome(alvo).split()
            if len(partes) > 1:
                longos[partes[-1]].append(alvo)
        for k, (_, alvo) in final.items():
            t = _chave_nome(alvo).split()
            if curtos and len(t) == 1 and len(longos.get(t[0], [])) == 1:
                for nm in grupos[k]:
                    troca[(c, nm)] = longos[t[0]][0]
                n2 += 1
    for j in jogos:
        for g in j.get("gols") or []:
            novo = troca.get((g["clube"], g.get("jogador")))
            if novo:
                g["jogador"] = novo
    return n1, n2


def epoca(cf_l: list[dict]) -> None:
    """O nome e a cidade de época na observação das linhas da classificação (explicacoes.NOME_EPOCA; D-318)."""
    for c in cf_l:
        for de, ate, nota in NOME_EPOCA.get(c["clube"], []):
            if de <= c["temporada"] <= ate:
                c["observacao"] = "; ".join(x for x in (c.get("observacao") or "", nota) if x)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    eu = sys.modules[__name__]
    res = [parte2.edicao(o, eu) if o["temporada"] in PARTE_2 else parte2.edicao_acumulada(o, eu)
           if o["temporada"] in ACUMULADAS else parte2.edicao_metade(o, eu) if o["temporada"] in METADE else edicao(o)
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        if r["of"].get("nao_oficial_rsssf"):
            r["obs"].append("a lista de campeões da RSSSF marca este título com \"[*]\": \"3 titles of American University "
                            "and 2 titles of Al-Nijmeh are apparently unofficial\"; ela e a Wikipédia contam o título "
                            "(oficial, decisão do Guilherme de 23/12/2026)")
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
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
                     "observacao": "; ".join(r["obs"]), "oficial": "sim"})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        for j in r["jogos"]:   # D-259: o jogo suspenso e completado depois, com a data do início (a ordem dos ids não muda)
            ini_ = SUSPENSO.get((tp, j["mandante"], j["visitante"], j["data"]))
            if ini_:
                j["data_ordem"], j["data"] = j["data"], ini_[0]
                d1, d2 = ini_[0], j["data_ordem"]
                j["obs"].append(f"suspenso em {d1[8:]}/{d1[5:7]}/{d1[:4]} e completado em {d2[8:]}/{d2[5:7]}/{d2[:4]} ({ini_[1]})")
        for j in r["jogos"]:   # a data trocada por outras fontes, ou só a nota (explicacoes.DATA_JOGO; LIB1-003)
            d = DATA_JOGO.get((tp, j["data"], j["mandante"], j["visitante"]))
            if d:
                j.setdefault("data_ordem", j["data"])
                j["data"] = d[0]
                j["obs"].append(d[1])
        for j in r["jogos"]:   # grafias com prova (explicacoes.MESMO_JOGADOR; LIB1-004)
            for g in j.get("gols") or []:
                novo = MESMO_JOGADOR.get((tp, g["clube"], g.get("jogador")))
                if novo:
                    g["jogador"] = novo
        n1, _ = grafias(r["jogos"])
        n1 += sum(1 for (t, _, _) in MESMO_JOGADOR if t == tp)
        for j in r["jogos"]:   # RC5-669: as grafias a uma letra do mesmo jogador (explicacoes.GRAFIA_UMA_LETRA)
            for g in j.get("gols") or []:
                g["jogador"] = GRAFIA_UMA_LETRA.get((tp, g["clube"], g.get("jogador")), g.get("jogador"))
        n_d1 = sum(1 for (t, _, _) in GRAFIA_UMA_LETRA if t == tp)
        if n1 or n_d1:
            r["obs"].append("autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): " + "; ".join(
                t for t in (f"{n1} que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais "
                            "usada)" if n1 else "", f"{n_d1} a uma letra, a letra trocada (fica a mais usada)" if n_d1 else "")
                if t))
            ed_l[-1]["observacao"] = "; ".join(r["obs"])
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem", j["data"]) or "",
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
                if j.get("ambos"):
                    obs.append(f"jogo manipulado: derrota por {j['gm']}-{j['gv']} dada aos dois clubes (RSSSF: \"match fixed; "
                               f"awarded 0-2 loss against both teams\"); no placar, {j['gm']}-{j['gv']} ao mandante; em campo "
                               f"{j['campo'][0]}-{j['campo'][1]}" + (f" ({j['autores_campo'].strip('[] ')})" if j.get("autores_campo") else ""))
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
        if tp in ARTILHEIRO_RSSSF:   # o artilheiro que a RSSSF publica, no lugar da soma dos gols com autor
            fonte_art, linhas_art = ARTILHEIRO_RSSSF[tp]
            for jogador, clube_art, n_art in linhas_art:
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_art, "gols": n_art,
                             "fonte": f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {fonte_art})" +
                                      (f"; {SEGUNDA_FONTE_ART[tp]}" if tp in SEGUNDA_FONTE_ART else "")})
        elif gols_ed and autores_ed >= 0.95 * gols_ed and tp in SEGUNDA_FONTE_ART:   # (só com a 2ª fonte, D-75)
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
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})" +
                                              (f"; {SEGUNDA_FONTE_ART[tp]}" if tp in SEGUNDA_FONTE_ART else "")})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    arq_ogol = DADOS / "ogol" / "edicoes.json"
    for e in json.loads(arq_ogol.read_text(encoding="utf-8")) if arq_ogol.exists() else []:
        if not e["primeira"]:
            continue
        tp = e["rotulo"] if any(x["temporada"] == e["rotulo"] for x in lista()) else None   # o rótulo é a temporada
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
        "slug": "lib-1", "nome": "Campeonato Libanês", "nome_curto": "Libanês", "tipo": "liga", "nivel": 1,
        "pais": "LBN", "pais_nome": "Líbano", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Libanês",
        "menu_painel": "Líbano · 1ª divisão", "do_painel": "do Campeonato Libanês", "o_painel": "o Campeonato Libanês",
        "observacao": "liga nacional desde 1933/34 (a Edmond Rubeiz Cup, em mata-mata; depois Lebanese Premier League), "
                      "com muitos anos sem campeonato (a guerra civil de 1975 a 1987); de 1934/35 a 1972/73 só os "
                      "campeões; 2000/01 (anulada) e 2019/20 (cancelada) sem campeão"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "LBN", "nome": "Líbano", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    rebaixamento(cf_l)
    epoca(cf_l)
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
