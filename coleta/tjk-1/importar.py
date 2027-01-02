"""Monta o pacote do Campeonato Tajique (tjk-1, Higher League / Ligai Olii) em data/coleta/tjk-1/pacote/. Cópia
adaptada do coleta/tkm-1/importar.py (que veio do vie-1).

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da Higher League desde a
  independência, da lista de campeões da RSSSF; o campeonato da RSS Tajique, de 1937 a 1991, fica de fora, como as
  copas, a 2ª divisão e a repescagem). As temporadas em fases (2022 e 2023: fase regular e os grupos do título e do
  rebaixamento, com os pontos acumulados) pelo parte2.py; as outras como tabela única. Campeão: a lista da RSSSF
  (campeoes.py; 1995 é o Pamir, decisão do Guilherme); o vice, da tabela.
- Jogos: da RSSSF (de 1997 a 2003 e em 2006 só parte dos jogos, "Known results"; completos em 2004, 2005 e de 2007 em
  diante, menos 2011); o ogol confere (de 2011 em diante) e é a base quando a RSSSF não tem todos os jogos (2011: a RSSSF
  só tem a tabela), com a RSSSF completando.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia (2012, 2014 a 2018).

Uso: python coleta/tjk-1/importar.py [temporada ...]   (ex.: 2004 2011)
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
from clubes_tjk import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, ARTILHEIRO_CONFERE, AWD, AWD_SEM_GOLS, GRAFIA_AUTOR, JOGO_CORRIGE, OGOL_CORRIGE,  # noqa: E402
                         TABELA_RSSSF, VICE, notas_clube, rebaixamento)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "tjk-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases pela RSSSF (parte2.py: 2022 e 2023)
PARTE_2 = {"2022", "2023"}
# as que ainda faltam (nenhuma)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia (nenhuma: a RSSSF tem a tabela de todas as temporadas)
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
TEXTO_TEMPORADA = {
    "1992": "o Khosilot Parkhar (o Hosilot Farkhor) e o Ravshan Kulyab (o Ravshan Kulob) desistiram no meio do campeonato, "
            "por razões políticas, depois de 10 jogos (RSSSF: \"withdrew because of political reasons\"; a guerra civil "
            "adiou o campeonato de outono e primavera planejado para 1992/93); a RSSSF só tem a tabela final",
    "1993": "a RSSSF só tem a tabela final",
    "1994": "dois pontos por vitória (RSSSF: \"two points for win that year\"); a RSSSF só tem a tabela final",
    "1995": "campeão: o Pamir Dushanbe (1º, 67 pontos), como a lista de campeões da RSSSF, a Wikipédia (o artigo da "
            "temporada e a lista de campeões) e a tabela; a página da temporada da RSSSF (taji95) põe \"(champion)\" no "
            "Sitora Dushanbe, que foi 3º (decisão do Guilherme de 23/12/2026); a RSSSF só tem a tabela final",
    "1996": "o Pamir Dushanbe deixou de existir (RSSSF: \"does not exist anymore, all players moved to Uzbekistan\"); o "
            "Dinamo Dushanbe, campeão, era um clube novo (\"a completely new club based on the Department of the "
            "Interior\"); a RSSSF só tem a tabela final",
    "1997": "o Pofanda (o Bofanda Dushanbe) e o Bokhtar Pyanj (o Bokhtar Panj) desistiram no 2º turno e tiveram todos os "
            "jogos dados aos adversários (RSSSF: \"had all their matches awarded against them (including the head-to-head "
            "game)\"); a RSSSF só tem 5 rodadas soltas",
    "1998": "o Bakhtiyer Pyanj (o Bokhtar Panj) foi desclassificado depois da 14ª rodada, por não pagar a taxa de "
            "inscrição (RSSSF); a RSSSF só tem parte dos jogos (\"Only some results available\"); o Khujand \"bt\" Vakhsh "
            "dos jogos adiados entra com o vencedor e sem os gols (regra comum de 02/01/2027)",
    "1999": "a RSSSF só tem parte dos jogos (\"Known results\"); os 10 resultados sem placar das 14ª e 15ª rodadas (\"bt.\", "
            "\"lt.\") entram com o vencedor e sem os gols (regra comum de 02/01/2027)",
    "2000": "o Saddam Sarband foi retirado no fim do 2º turno, por não pagar uma multa, e o Umed Dushanbe entrou no lugar "
            "dele, fora de concurso (\"hors-concours\"), só nos 3º e 4º turnos (RSSSF: \"Umed Dushanbe were admitted "
            "instead, though they play hors-concours\"); a tabela final é a da RSSSF (decisão do Guilherme de 23/12/2026), "
            "com o Umed em 18 jogos e sem os do Saddam; a RSSSF só tem parte dos jogos (\"Known results\", das rodadas 19 "
            "a 36)",
    "2001": "o Ravshan Kolob (o Ravshan Kulob) e o Lokomotiv Dushanbe desistiram antes do campeonato, por problemas "
            "financeiros, e foram trocados pelo Bofanda Dushanbe e pelo Poisk Dushanbe (RSSSF); a RSSSF só tem a 8ª rodada",
    "2002": "a RSSSF só tem as rodadas 16 e 17",
    "2003": "a RSSSF só tem as rodadas 1 a 4",
    "2004": "o Safarbek Karimov Gozimalik (o Khuja Karim Gozimalik) desistiu depois da 22ª rodada, e os jogos seguintes "
            "dele foram dados aos adversários; o FK Uroteppa (o Istaravshan) foi excluído depois da 31ª rodada, por faltar "
            "a dois jogos; o Aviator (o Parvoz) mudou de Chkalovsk para Bobojon Ghafurov no começo da temporada (RSSSF); a "
            "RSSSF tem os jogos por rodada, sem as datas, e 4 resultados sem placar, que entram com o resultado e sem os gols "
            "(regra comum de 02/01/2027; 16ª rodada: Aviator \"drw\" Vahsh; 32ª: Regar-TadAZ \"bt.\" Hujand, CSKA \"bt.\" "
            "Aviator, Danghara \"lt.\" Vahsh; a tabela fecha nos jogos, vitórias, empates e derrotas); na 36ª, "
            "Uroteppa x Safarbek Karimov foi dado como derrota aos dois (\"Awarded 0-3 against both\"), sem placar",
    "2005": "o BDA Dushanbe (o Varzob) e o FK Uroteppa (o Istaravshan) desistiram antes do campeonato (RSSSF)",
    "2006": "a RSSSF só tem parte dos jogos; o Regar-TadAZ \"bt\" CSKA de dezembro (\"[Dec ?]\") entra com o vencedor, sem "
            "os gols e sem a data (regra comum de 02/01/2027)",
    "2007": "o Hosilot Danghara desistiu antes do campeonato (RSSSF: \"withdrew before start of championship\"); 11 "
            "clubes, cada um com uma rodada de folga",
    "2008": "o Hima Dushanbe desistiu antes da temporada; o CSKA Pamir e o Saroykamar desistiram em novembro, e os jogos "
            "restantes deles foram dados 0-3 contra eles (RSSSF)",
    "2009": "o Spitamen Navkat desistiu depois do 1º turno, e os jogos restantes dele foram dados 0-3 contra ele (RSSSF: "
            "\"all remaining matches are awarded 0-3 against them\")",
    "2011": "a RSSSF só tem a tabela: os jogos são os do ogol (quatro turnos, 40 rodadas); o ogol põe dois jogos do mesmo "
            "clube no mesmo dia em três casos (CSKA Pamir em 26/5, Shodmon em 28/5 e em 13/11): datas erradas do ogol, sem "
            "outra fonte para corrigir",
    "2012": "um jogo foi dado como derrota aos dois clubes (RSSSF: \"2 more losses than wins as one match was awarded a "
            "0-0 loss to both clubs\")",
    "2013": "o Pandzhsher (o Panjsher Balkh) desistiu, e todos os resultados dele foram anulados (RSSSF: \"withdrew; all "
            "results annulled\"): os jogos anulados ficam fora da tabela e do pacote (decisão do Guilherme de 23/12/2026)",
    "2018": "o Vakhsh passou a se chamar Khatlon, quando a cidade de Qurghonteppa passou a se chamar Bokhtar; o Barki (o "
            "Barkchi) mudou de Dushanbe para Hisor (RSSSF)",
    "2021": "temporada em três turnos (27 rodadas)",
    "2024": "o Khatlon voltou ao nome Vakhsh (RSSSF: \"Xatlon reverted to their former name Vahsh\")",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("derrota_dupla"):   # a derrota dada aos dois (2011)
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols: só o resultado
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if c == j["vencedor"] else "derrotas"] += 1
                x["pontos"] += pv if c == j["vencedor"] else 0
            continue
        if j["gm"] is None and j.get("esp") in ("vit_m", "vit_v", "emp"):   # só o resultado ("bt.", "lt.", "drw")
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                if j["esp"] == "emp":
                    x["empates"] += 1
                    x["pontos"] += 1
                else:
                    ganhou = c == (j["mandante"] if j["esp"] == "vit_m" else j["visitante"])
                    x["vitorias" if ganhou else "derrotas"] += 1
                    x["pontos"] += pv if ganhou else 0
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
    # (a linha com 0 jogos seria a de um clube com os jogos anulados)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (fecha a tabela final; o ogol tem placares errados, como os 0-0 de 2024); o
    # ogol fica para conferir e é a base quando a RSSSF não tem todos (2012 e 2015)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # o que falta no ogol, pela matriz da Wikipédia (não ocorre)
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
    elif F.wiki_jogos(tp):   # 2011: nem a RSSSF nem o ogol têm os jogos
        liga = F.wiki_jogos(tp)
        r["fonte_jogos"] = "Wikipédia"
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
    # (só sobre o jogo do ogol casado com ele pela data: nas ligas de 4 turnos o mesmo mando se repete)
    par_ogol = casar([x for x in rj if x["awd"]], [j for j in liga if j["fonte"] == "ogol"]) if r["fonte_jogos"] == "ogol" else {}
    for x in (x for x in rj if x["awd"]):
        alvo = par_ogol.get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']}" + (" (placar de campo)" if x["gm"] is not None else ""))
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"],
                        vencedor=x.get("vencedor"), derrota_dupla=x.get("derrota_dupla", False))
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    # (sem a linha de 0 jogos de um clube com os jogos anulados)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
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
        # os clubes com jogo só com o resultado ("bt.", "lt.", "drw"): os gols desses jogos não se sabem; a tabela fecha
        # nos jogos, vitórias, empates e derrotas, e os gols dos jogos conhecidos não passam dos da tabela
        sem_gols = {c for j in liga if j["gm"] is None and j.get("esp") for c in (j["mandante"], j["visitante"])}
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if cc and c in sem_gols:
                if all(cc[k] == pub[k] for k in ("jogos", "vitorias", "empates", "derrotas")) and                         cc["gols_pro"] <= pub["gols_pro"] and cc["gols_contra"] <= pub["gols_contra"]:
                    continue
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
    txt = j["autores"].strip("[] ")
    # o colchete que não tem autores (a evolução do placar "6-2, 7-2, 8-2" e as notas "inferred, also reported 2-1",
    # "possibly awarded", "Dec ?" de 2006 e 2007): vai para a observação, não para o texto dos gols
    if not re.search(r"[^\W\d_]{4}", txt.replace("Dec", "")) or re.search(r"(?i)\b(inferred|reported|possibly|awarded)\b", txt):
        j["obs"].append(f"nota da RSSSF: [{txt}]")
        return [], ""
    if not a:
        return [], txt
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def sumulas_tm(r: dict, tp: str, jogos: list[dict]) -> None:
    """Os autores dos gols e os cartões das súmulas do transfermarkt (de 2020 em diante; pendência de 30/12/2026): cada
    jogo da RSSSF casa com o jogo do calendário do transfermarkt do mesmo par, com o mesmo placar (no mesmo mando ou no
    mando trocado), até 3 dias de diferença na data (ou o único que sobra com esse placar); entra só a súmula cujo placar final e cujos gols de cada lado fecham
    com o placar do jogo. O clube de cada gol é o que ganhou o gol (o placar parcial da súmula), também no gol contra."""
    sm = F.sumulas_tm(tp)
    if not sm:
        return
    tm = F.transfermarkt(tp)
    usados: set = set()
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 99
    n_gols = n_jogos = n_cart = sem = 0
    alvo = [j for j in jogos if not j.get("awd") and j["gm"] is not None]

    def chave(j: dict) -> tuple:   # o par e os gols de cada clube, sem o mando
        return tuple(sorted(((j["mandante"], j["gm"]), (j["visitante"], j["gv"]))))
    # 1º o jogo do transfermarkt com a mesma chave até 3 dias (o mais perto); depois, o que sobrar com a mesma chave
    # quando sobra um só de cada lado (o transfermarkt às vezes põe o jogo na data de outra rodada: 2022/23, Maharlika
    # 1-4 Kaya-Iloilo em 22/10 em vez de 22/09)
    casado: dict[int, dict] = {}
    for j in alvo:
        cands = [(dist(j, x), x["mandante"] != j["mandante"], k, x) for k, x in enumerate(tm)
                 if id(x) not in usados and chave(x) == chave(j) and dist(j, x) <= 3]
        if cands:
            x = min(cands, key=lambda t: t[:3])[3]
            casado[id(j)] = x
            usados.add(id(x))
    sobra_j = defaultdict(list)
    for j in alvo:
        if id(j) not in casado:
            sobra_j[chave(j)].append(j)
    sobra_x = defaultdict(list)
    for x in tm:
        if id(x) not in usados:
            sobra_x[chave(x)].append(x)
    for k, js in sobra_j.items():
        if len(js) == 1 and len(sobra_x.get(k, [])) == 1:
            casado[id(js[0])] = sobra_x[k][0]
    for j in alvo:
        x = casado.get(id(j))
        s = sm.get(x["fonte_id"].split(":")[1]) if x else None
        if not s or s["placar"] != f"{x['gm']}:{x['gv']}":
            sem += 1
            continue
        lados = {"m": x["mandante"], "v": x["visitante"]}
        gols = [{"clube": lados[g["lado"]], "jogador": g["jogador"], "minuto": g["minuto"], "acrescimo": g["acrescimo"],
                 "tipo": g["tipo"], "fonte": "transfermarkt"} for g in s["gols"]]
        if j["gm"] + j["gv"] and (len(gols) != j["gm"] + j["gv"]
                                  or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]):
            sem += 1
            continue
        n_jogos += 1
        if not j["gols"]:
            j["gols"] = gols
            n_gols += len(gols)
        j["cartoes"] = [{"clube": lados[c["lado"]], "jogador": c["jogador"], "minuto": c["minuto"],
                         "acrescimo": c["acrescimo"], "cor": c["cor"], "fonte": "transfermarkt"} for c in s["cartoes"]]
        n_cart += len(j["cartoes"])
    r["obs"].append(f"autores dos gols e cartões das súmulas do transfermarkt em {n_jogos} de {len(alvo)} jogos ({n_gols} "
                    f"gols, {n_cart} cartões)" + (f"; {sem} jogo(s) sem súmula que feche com o placar" if sem else ""))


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
        caiu, nota_reb = rebaixamento(tp, x["clube"], bool(caiu))
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(n for n in (obs_linha.get(x["clube"], ""), *notas_clube(tp, x["clube"]),
                                                          *nota_reb) if n)})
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


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # o nome da liga em tajique ("Ligai Olii Tojikiston", a liga superior; RSSSF de 2022 em diante: "Ligai olii")
    return f"Ligai Olii {tp}"


def _dm(d: str) -> str:
    return f"{d[8:]}/{d[5:7]}"


def regras_datas(tp: str, r: dict) -> None:
    """As datas da RSSSF pelas regras comuns (30/12/2026); o dia que estava fica só por dentro ("data_ordem": a ordem dos
    jogos e os ids não mudam):
    - D-228: o jogo da rodada de vários dias ("Round 9 [Jun 2,3]", 2007; "Round 36 [Nov 27-28]", 2004; 2006 e 2008)
      fica sem data, com "data entre 2 e 3/06 (a página dá só o intervalo)"; D-245: com o mesmo jogo (par, mando e
      placar) no ogol num dia do intervalo, fica o dia do ogol, com "...; dia do ogol)";
    - D-246: o dia com "?" ("Round 6 [Apr 13?]", 1999; "[Oct 6?]", 2007; 2006, 2008, 2010) fica, com "data incerta (a
      página: 06/10?)"; com o mesmo jogo no ogol em outro dia, fica o dia do ogol, com a nota; sem data se o dia daria
      dois jogos no mesmo dia a um clube."""
    og = [x for x in F.ogol(tp) if x["data"]]
    mesmo = lambda j: [x for x in og if (x["mandante"], x["visitante"], x["gm"], x["gv"]) ==
                       (j["mandante"], j["visitante"], j["gm"], j["gv"])]
    n228 = n245 = n246 = 0
    for j in r["jogos"]:
        mk = j.get("marca_data") or {}
        if j["fonte"] != "RSSSF" or "entre" not in mk:
            continue
        d1, d2 = mk["entre"]
        j["data_ordem"] = j["data"]
        dias = {x["data"] for x in mesmo(j) if d1 <= x["data"] <= d2}
        nota = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{_dm(d1)} e {_dm(d2)}"
        if len(dias) == 1:
            j["data"] = dias.pop()
            j["obs"].append(f"data entre {nota} (a página dá só o intervalo; dia do ogol)")
            n245 += 1
        else:
            j["data"] = None
            j["obs"].append(f"data entre {nota} (a página dá só o intervalo)")
        n228 += 1
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] for c in (j["mandante"], j["visitante"]))
    for j in r["jogos"]:
        mk = j.get("marca_data") or {}
        if j["fonte"] != "RSSSF" or "incerto" not in mk or j["data"] != mk["incerto"]:
            continue
        d = j["data"]
        j["data_ordem"] = d
        cand = {x["data"] for x in mesmo(j) if abs((date.fromisoformat(x["data"]) - date.fromisoformat(d)).days) <= 15}
        novo = cand.pop() if len(cand) == 1 else None
        n246 += 1
        if novo and novo != d and not any(dia[(c, novo)] for c in (j["mandante"], j["visitante"])):
            for c in (j["mandante"], j["visitante"]):
                dia[(c, d)] -= 1
                dia[(c, novo)] += 1
            j["data"] = novo
            j["obs"].append(f"data incerta na página ({_dm(d)}?): fica o dia do ogol, {_dm(novo)}")
        elif any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
            j["data"] = None
            j["obs"].append(f"sem data: o dia incerto da página ({_dm(d)}?) daria dois jogos no mesmo dia")
        else:
            j["obs"].append(f"data incerta (a página: {_dm(d)}?)")
    if n228:
        r["obs"].append(f"{n228} jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): "
                        + ", ".join(t for t in (f"{n228 - n245} sem data" if n228 > n245 else "",
                                                f"{n245} com o dia do ogol, dentro do intervalo (D-245)" if n245 else "") if t))
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"?\"; D-246): fica o dia, com a nota")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    ca_l: list[dict] = []
    for r in res:
        of, tp = r["of"], r["tp"]
        regras_datas(tp, r)
        sumulas_tm(r, tp, r["jogos"])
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
        # os jogos só com o resultado, acrescentados em 02/01/2027, ficam no fim da temporada (os ids dos outros não mudam)
        jogos = sorted(r["jogos"], key=lambda j: (j["gm"] is None and bool(j.get("esp")), ordem_fase[j["fase"]], j["grupo"],
                                                  j.get("data_ordem", j["data"]) or "", j.get("rodada") or 0))
        for j in jogos:   # as grafias do mesmo jogador num nome só (explicacoes.GRAFIA_AUTOR; D-313)
            for g in list(j["gols"]) + list(j.get("cartoes") or []):
                g["jogador"] = GRAFIA_AUTOR.get((tp, g["clube"], g["jogador"]), g["jogador"])
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j["gm"] is None and j.get("esp") in ("vit_m", "vit_v", "emp"):   # só o resultado (regra comum (a))
                esp = j["esp"]
                if esp == "emp":
                    obs.append(f"empate sem placar conhecido (RSSSF: \"{j['marca_resultado']}\"; a página diz só que foi empate)")
                else:
                    venc = j["mandante"] if esp == "vit_m" else j["visitante"]
                    obs.append(f"vitória do {venc} sem placar conhecido (RSSSF: \"{j['marca_resultado']}\"; a página diz só "
                               "quem venceu); a tabela conta a vitória sem os gols")
                if j.get("obs_fonte"):
                    obs.append(j["obs_fonte"])
                obs.append("acrescentado em 02/01/2027: o id fica depois dos outros da temporada")
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor") and j.get("cruzada"):
                    obs.append(f"W.O. para o {j['vencedor']} (tabela de confrontos da RSSSF: \"{j['obs_fonte'].split(': ')[-1]}\"), "
                               "sem placar: a tabela final conta a vitória e não conta gols")
                elif j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("derrota_dupla"):
                    obs.append(f"derrota dada aos dois, sem placar ({j['fonte']}: \"{j['obs_fonte']}\")")
                if not j.get("vencedor") and not j.get("derrota_dupla"):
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
            for c in j.get("cartoes") or []:
                ca_l.append(dict(c, partida_id=pid))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        # só com os jogos todos (2001 tem 5 jogos, todos com autor) e com a segunda fonte que confere (D-75)
        if gols_ed and autores_ed >= 0.95 * gols_ed and r["esperados"] and len(jogos) >= r["esperados"] and \
                tp in ARTILHEIRO_CONFERE:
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
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); "
                                              + ARTILHEIRO_CONFERE[tp]})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = e["rotulo"] if any(x["temporada"] == e["rotulo"] for x in lista()) else None   # o rótulo é a temporada
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c_o = (OGOL_CORRIGE.get((tp, nm), {}).get("clube") or clube(nm, tp)) if tp else None
                if c_o:
                    nomes_fonte[c_o]["ogol"].add((nm, int(tp[:4])))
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
        "slug": "tjk-1", "nome": "Campeonato Tajique", "nome_curto": "Tajique", "tipo": "liga", "nivel": 1,
        "pais": "TJK", "pais_nome": "Tajiquistão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Tajique",
        "menu_painel": "Tajiquistão · 1ª divisão", "do_painel": "do Campeonato Tajique", "o_painel": "o Campeonato Tajique",
        "observacao": "Higher League (Ligai Olii Tojikiston), a liga nacional desde a independência, em 1992; o campeonato "
                      "da RSS Tajique (1937 a 1991), uma liga regional sem os clubes das divisões soviéticas, não entra"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "TJK", "nome": "Tajiquistão", "confederacao": "AFC"}])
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
    # o artilheiro pela lista da página, onde a soma dos gols com autor fica abaixo (explicacoes.ARTILHEIRO)
    # (a lista dos empatados no topo, 2005)
    for tp_a, v in ARTILHEIRO.items():
        if so and tp_a not in so:
            continue
        ar_l = [a for a in ar_l if a["temporada"] != tp_a] + [
            {"temporada": tp_a, "jogador": jog, "clube": clu, "gols": n_a, "fonte": fonte_a}
            for jog, clu, n_a, fonte_a in (v if isinstance(v, list) else [v])]
    ar_l.sort(key=lambda a: a["temporada"])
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
