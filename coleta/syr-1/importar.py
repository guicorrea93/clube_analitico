"""Monta o pacote do Campeonato Sírio (syr-1) em data/coleta/syr-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1966/67 a 2025/26, as 55 da lista de campeões da
  RSSSF, syrchamp.html; 2026/27, em andamento, as copas e as divisões de baixo ficam de fora). Campeão, vice e 3º: a
  lista da RSSSF (campeoes.py); 2010/11 sem campeão (decisão do Guilherme). A temporada é a da lista ("1966/67";
  "2013" e "2014" de ano civil).
  - só o campeão (e o vice e o 3º da lista): 1994/95 (SO_CAMPEAO);
  - só a ordem final, sem números: 1968/69, 1972/73, 1974/75 e 1976/77 (os 3 primeiros e os outros participantes)
    (ORDEM);
  - só a tabela: 1967/68, 1969/70, 1975/76, 1978/79 (incompleta, MANUAL), 1984/85 (sem os gols, MANUAL), 1988/89,
    1990/91 e 2025/26;
  - com jogos: 1966/67, 1981/82 a 1983/84 e 1991/92 (a tabela de confrontos, sem data), 1985/86 a 1987/88, 1989/90,
    1992/93, 1993/94, 1996/97 (49 de 182) e de 1997/98 a 2010/11 (2010/11 pela matriz da Wikipédia, com a data do Soccerway) e de
    2016/17 a 2023/24;
  - em fases (parte2.py): 1979/80, 1995/96, 2011/12, 2013, 2014, 2014/15, 2015/16 e 2024/25.
- Jogos: da RSSSF (as rodadas, com a data quando há; a tabela de confrontos nos anos 60 a 80); o ogol confere (2008/09,
  2009/10, 2016/17 em diante); sem jogos na RSSSF, os da matriz da Wikipédia (2010/11, com a data e a rodada do Soccerway).
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.

Uso: python coleta/syr-1/importar.py [temporada ...]   (ex.: 1985/86 2010/11)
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
from clubes_syr import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_RSSSF, AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, JOGO_CORRIGE, REBAIXAMENTO,  # noqa: E402
                         TABELA_RSSSF, VICE, WIKI_CORRIGE)
from explicacoes import ARTILHEIRO_WIKI_RSSSF, CIDADE_EPOCA, GRAFIAS  # noqa: E402
# o artilheiro da lista da Wikipédia en ("List of Syrian Premier League top scorers", lida em 30/12/2026), a segunda
# fonte da soma dos gols com autor (D-75)
ARTILHEIRO_WIKI = {"1997/98": ("Aref Al Agha", 27), "2001/02": ("Radwan al-Abrash", 14), "2002/03": ("Zyad Chaabo", 22),
                   "2004/05": ("Raja Rafe", 14), "2005/06": ("Jumah Abbas", 19), "2006/07": ("Aref Al Agha", 15),
                   "2007/08": ("Raja Rafe", 21), "2008/09": ("Mohamed Al-Zeno", 17), "2009/10": ("Firas Kashosh", 15)}
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "syr-1"
PACOTE = DADOS / "pacote"
FINAL_AFC = "Final pela vaga na Copa da AFC"
ORDEM_FASE = {"Liga": 0, "Desempate do 5º lugar": 1, "Desempate do título": 2, FINAL_AFC: 3}
# pontos por vitória quando a tabela não deixa ver (1978/79: "4 points/win, 2 points/draw"; 1984/85: "3 pts/win")
PONTOS_VITORIA: dict[str, int] = {"1978/79": 4, "1984/85": 3, "1997/98": 3}
# as temporadas em fases pela RSSSF (parte2.py)
PARTE_2 = {"1979/80", "1995/96", "2011/12", "2013", "2014", "2014/15", "2015/16", "2024/25"}
# as que ainda faltam (nenhuma)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos: [(nome, jogos, pontos, observação)] (nenhuma)
SO_PONTOS: dict = {}
# tabelas que a RSSSF dá com números faltando, digitadas da página: [(nome, jogos, v, e, d, gp, gc, pontos, obs)]
MANUAL: dict = {
    # "Reported Final Table": só o Al-Jaish com a linha inteira; o 2º e o 3º com o saldo; os outros só com os pontos
    # (4 por vitória, 2 por empate; "total number of points 832; ... that should be 840")
    "1978/79": [("Al-Jaish (Damascus)", 28, 24, 3, 1, 80, 9, 102, "Champions"),
                ("Al-Shorta (Damascus)", 28, None, None, None, None, None, 96, "saldo +41"),
                ("Al-Ittihad (Aleppo)", 28, None, None, None, None, None, 84, "saldo +20"),
                ("Al-Karama (Homs)", None, None, None, None, None, None, 68, ""),
                ("Al-Horriya (Aleppo)", None, None, None, None, None, None, 58, ""),
                ("Al-Foutoua (Deir ez-Zor)", None, None, None, None, None, None, 54, ""),
                ("Al-Wathba (Homs)", None, None, None, None, None, None, 52, ""),
                ("Al-Majd (Damascus)", None, None, None, None, None, None, 48, ""),
                ("Teshrin (Latakia)", None, None, None, None, None, None, 46, ""),
                ("Hottin (Latakia)", None, None, None, None, None, None, 46, ""),
                ("Al-Nasr", None, None, None, None, None, None, 46, ""),
                ("Al-Yarmouk (Aleppo)", None, None, None, None, None, None, 40, ""),
                ("Al-Jazeera (Hasaka)", None, None, None, None, None, None, 40, ""),
                ("Al-Wahda (Damascus)", None, None, None, None, None, None, 38, ""),
                ("Al-Taliya (Hama)", None, None, None, None, None, None, 14, "")],
    # "Final Table" sem os gols (" 1.Al-Jaish (Damascus)  22  13  7  2   46  Champions"; "NB: 3 pts/win")
    "1984/85": [("Al-Jaish (Damascus)", 22, 13, 7, 2, None, None, 46, "Champions"),
                ("Al-Karama (Homs)", 22, 12, 5, 5, None, None, 41, ""),
                ("Al-Ittihad (Aleppo)", 22, 9, 10, 3, None, None, 37, ""),
                ("Jabala (Jabala)", 22, 9, 9, 4, None, None, 36, ""),
                ("Al-Wathba (Homs)", 22, 8, 8, 6, None, None, 32, ""),
                ("Al-Shorta (Damascus)", 22, 7, 7, 8, None, None, 28, ""),
                ("Teshrin (Latakia)", 22, 7, 6, 9, None, None, 27, ""),
                ("Al-Wahda (Damascus)", 22, 5, 12, 5, None, None, 27, ""),
                ("Al-Jihad (Qameshli)", 22, 5, 9, 8, None, None, 24, ""),
                ("Al-Majd (Damascus)", 22, 3, 10, 9, None, None, 19, ""),
                ("Al-Horriya (Aleppo)", 22, 3, 10, 9, None, None, 19, ""),
                ("Al-Yaqaza (Deir ez-Zor)", 22, 2, 5, 15, None, None, 11, "Relegated")],
}
# só a ordem final ("Final Standings", sem números), digitada da página: [(posição ou None, nome)]; None é o
# participante sem a posição (1976/77: "Other participants")
ORDEM: dict = {
    "1968/69": [(1, "Al-Barada (Damascus)"), (2, "Al-Ghazy (Deir ez-Zor)"), (3, "Al-Ahly (Aleppo)"),
                (4, "Al-Ahly (Damascus)"), (5, "Al-Soori (Aleppo)"), (6, "Al-Fidaa (Homs)"), (7, "Al-Hasaka (Hasaka)"),
                (8, "Al-Qasioun (Damascus)"), (9, "Al-Wahda (Homs)")],
    "1972/73": [(1, "Al-Jaish (Damascus)"), (2, "Al-Shorta (Damascus)"), (3, "Al-Karama (Homs)"),
                (4, "Al-Foutoua (Deir ez-Zor)"), (5, "Al-Ittihad (Aleppo)"), (6, "Al-Horriya (Aleppo)"),
                (7, "Al-Yarmouk (Aleppo)"), (8, "Al-Wahda (Damascus)"), (9, "Al-Majd (Damascus)"),
                (10, "Al-Nidal (Damascus)")],
    "1974/75": [(1, "Al-Karama (Homs)"), (2, "Al-Foutoua (Deir ez-Zor)"), (3, "Al-Ittihad (Aleppo)"),
                (4, "Al-Horriya (Aleppo)"), (5, "Al-Yarmouk (Aleppo)"), (5, "Al-Majd (Damascus)"),
                (7, "Al-Wahda (Damascus)"), (8, "Al-Ommal (Aleppo)"), (9, "Al-Nidal (Damascus)")],
    "1976/77": [(1, "Al-Ittihad (Aleppo)"), (2, "Al-Karama (Homs)"), (3, "Al-Horriya (Aleppo)"), (None, "Al-Nasr"),
                (None, "Al-Foutoua (Deir ez-Zor)"), (None, "Al-Majd (Damascus)"), (None, "Al-Jazeera (Hasaka)"),
                (None, "Al-Yarmouk (Aleppo)"), (None, "Teshrin (Latakia)"), (None, "Al-Wahda (Damascus)")],
}
# só o campeão na página (1994/95: "Championship Playoff (between the top-4 of regular season) 1.Al Ittihad (Aleppo)
# Champions"): a classificação tem o campeão, o vice e o 3º da lista de campeões
SO_CAMPEAO = {"1994/95"}
# compatibilidade com o código do modelo
MEIO_TURNO: set = set()
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = {"1974/75", "1994/95"}   # o único jogo da página é da repescagem (1974/75) ou da final da copa (1994/95)
TEXTO_TEMPORADA = {
    "1966/67": "primeira liga nacional, com 9 clubes classificados nas preliminares regionais; o Al-Ommayya (Hama) "
               "desistiu depois de um jogo e o resultado foi anulado (RSSSF: \"withdrew after playing one match "
               "(annulled)\"); jogos da tabela de confrontos da RSSSF, sem a data; a lista de campeões da Wikipédia põe "
               "o Al-Fotuwa (o Al-Ghazy) em 2º, mas a tabela da RSSSF dá o 2º ao Al-Soori (Homenetmen Aleppo), 18 pontos "
               "contra 16",
    "2014/15": "a lista de campeões da Wikipédia põe o Al-Wahda em 2º; a RSSSF põe o Al-Shorta, que tem os mesmos 11 pontos "
               "na fase final e o saldo melhor (+4 contra +1)",
    "1968/69": "a RSSSF só tem a ordem final (\"Final Standings\"), sem os números",
    "1972/73": "a RSSSF só tem a ordem final (\"Final Standings\"), sem os números; o Al-Jaish e o Al-Shorta entram na "
               "liga nesta temporada, depois da reforma de 1971/72 (syr72.html)",
    "1974/75": "a RSSSF só tem a ordem final (\"Final Standings\"), sem os números, com o Al-Yarmouk e o Al-Majd "
               "empatados em 5º",
    "1976/77": "a RSSSF só tem os 3 primeiros (\"Top Final Table\") e a lista dos outros participantes (\"Other "
               "participants\"), sem as posições; o Al-Qadisiya se fundiu com o Al-Nahda no Teshrin",
    "1978/79": "a RSSSF só tem a linha inteira do Al-Jaish, o saldo do 2º e do 3º e os pontos dos outros (4 por vitória, 2 "
               "por empate; \"total number of points 832; if all matches were played and no points were deducted from "
               "any clubs, that should be 840\"); os 28 resultados do Al-Jaish (\"Results Al-Jaish\") ficam de fora, "
               "porque a página não diz o mando",
    "1981/82": "o Al-Taliya e o Al-Thawra desistiram no meio da temporada e os resultados deles foram anulados (RSSSF: "
               "\"all their results were annulled\"); jogos da tabela de confrontos da RSSSF, sem a data",
    "1982/83": "o Al-Majd desistiu no meio da temporada e os resultados dele foram anulados; jogos da tabela de "
               "confrontos da RSSSF, sem a data",
    "1983/84": "4 pontos por vitória e 2 por empate; jogos da tabela de confrontos da RSSSF, sem a data",
    "1984/85": "a RSSSF só tem a tabela sem os gols (\"3 pts/win\")",
    "1991/92": "jogos da tabela de confrontos da RSSSF, sem a data; a página não tem a linha do Al-Foutoua (os 11 jogos "
               "dele em casa ficam de fora)",
    "1993/94": "4 pontos por vitória e 2 por empate (\"4-2-0 points system\")",
    "1994/95": "a RSSSF só tem o campeão do quadrangular final entre os 4 primeiros da fase regular (\"Championship Playoff "
               "(between the top-4 of regular season) 1.Al Ittihad (Aleppo) Champions\"); o vice e o 3º são os da lista "
               "de campeões",
    "1996/97": "a RSSSF só tem 7 das 26 rodadas (1 a 3, 20, 21, 25 e 26)",
    "2000/01": "o quadrangular final entre Al-Jaish, Al-Karama, Al-Ittihad e Al-Horriya foi cancelado pela federação, que "
               "declarou o Al-Jaish campeão e dissolveu as diretorias de 7 clubes por manipulação de resultados (RSSSF)",
    "2001/02": "o Al-Jihad e o Teshrin foram excluídos depois da 21ª rodada e os jogos deles foram anulados (RSSSF: "
               "\"excluded from the championship and their matches annulled after round 21\"); saem da tabela",
    "2008/09": "Al-Ittihad de Alepo e Al-Karama empataram em pontos (52): desempate do título em 12/06/2009, vencido pelo "
               "Al-Karama (2-1); no mesmo dia, o desempate do 5º lugar entre Al-Wathba e Al-Majd (37 pontos; 3-2 para o "
               "Al-Wathba); o Al-Foutoua x Umayya abandonado com 2-1 em 13/03/2009 (19ª rodada) teve o tempo que faltava ou "
               "um novo jogo em 31/03/2009 (2-2, \"remaining time or replay\"; o 2-2 fecha a tabela)",
    "2010/11": "a liga parou na 15ª rodada pela guerra civil (último jogo em 20/03/2011) e a federação cancelou o título em "
               "11/08/2011 (decisão do Guilherme de 23/12/2026: sem campeão; a RSSSF dá o título ao Al-Shorta); a final "
               "Al-Jaish x Al-Shorta de setembro (0-0 e 1-0) só deu a vaga na Copa da AFC e fica numa fase à parte; os jogos "
               "da liga são os da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm), com a data e a rodada do "
               "Soccerway",
    "1995/96": "a lista do quadrangular final põe quase sempre o mesmo clube na frente (o Al-Karama x Teshrin 4 vezes): o mando é o da "
               "lista, sem outra fonte",
    "2011/12": "o Umayya desistiu depois de um jogo (anulado), e o Al-Karama e o Al-Wathba desistiram da fase do título; o "
               "Hottin, o Al-Nawair e o Teshrin caíram na tabela, mas ficaram na 1ª divisão de 2013, porque o Al-Foutoua e "
               "o Al-Horriya não entraram por causa da guerra (RSSSF)",
    "2013": "todos os jogos em Damasco (\"all matches in Damascus\"): o mando da lista da RSSSF é só o da ordem dos clubes "
            "(22 pares com o mesmo clube na frente nos dois jogos); o jogo Musfat Baniyas x Umayya da 4ª rodada, abandonado "
            "aos 80 minutos com 0-0, foi completado em 20/03/2013 (\"remaining 10'\", 2-0), o mesmo dia do Umayya x "
            "Al-Ittihad adiado da 1ª rodada",
    "2014": "todos os jogos da primeira fase em Damasco (\"all matches in Damascus\"): o mando da lista da RSSSF é só o da "
            "ordem dos clubes; o grupo 1 tem jogos que não foram feitos (a tabela tem de 14 a 16 jogos por clube); "
            "Al-Jaish e Al-Wahda empataram no topo da fase final (12 pontos com o bônus) e o Al-Wahda ganhou o desempate "
            "do título (1-0, 08/08/2014)",
    "2022/23": "o Al-Jazira desistiu e todos os jogos dele foram anulados (RSSSF: \"withdrew; all results annulled\"); sai "
               "da tabela",
    "2025/26": "a RSSSF e a Wikipédia só têm a tabela final (o ogol não tem a edição): sem os jogos",
}


def PE(pv: int | None) -> int:
    """Pontos do empate: 2 no sistema de 4 pontos por vitória (1978/79, 1983/84, 1993/94), 1 nos outros."""
    return 2 if pv == 4 else 1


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
            x["pontos"] += pv if gp > gc else PE(pv) if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3, 4):
        if linhas and sum(x["pontos"] == pv * x["v"] + PE(pv) * x["e"] for x in linhas) >= 0.6 * len(linhas):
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
    if tp in MANUAL:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                "pontos": pt, "obs": ob, "secao": "Reported Final Table" if tp == "1978/79" else "Final Table"}
               for k, (n, jg, v, e, d, gp, gc, pt, ob) in enumerate(MANUAL[tp], 1)]
    if tp in ORDEM:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Final Standings" if k or tp != "1976/77" else
                "Other participants"} for k, n in ORDEM[tp]]
    if tp in SO_CAMPEAO:
        tab = [{"pos": k, "nome": c, "clube": c, "jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                "pontos": None, "obs": "", "secao": "lista de campeões"}
               for k, c in enumerate((of["campeao"], of["vice"], of["terceiro"]), 1)]
        r["fonte_tabela"] = "RSSSF (lista de campeões)"
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and \
            tp not in PARTICIPANTES and tp not in MANUAL and tp not in ORDEM and tp not in SO_CAMPEAO:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    for nome_, ob_ in F.EXCLUIDOS.get(tp, []):
        r["obs"].append(f"fora da tabela: {nome_} (RSSSF: \"{ob_.strip()}\")" if ob_.strip() else f"fora da tabela: {nome_}")
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    if tp in MEIO_TURNO:   # 1988/89: a tabela do meio do turno só em tabelas_publicadas; a classificação, só o campeão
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
    # (a linha com 0 jogos seria a de um clube com os jogos anulados; no Bahrein os que desistiram saem da tabela)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS and tp not in MANUAL:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (ela fecha a tabela final em todas as temporadas completas e o ogol não); o
    # ogol fica para conferir e para 2025/26 (a RSSSF só com a tabela)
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
    elif F.wiki_resultados(tp):   # 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    # a data e a rodada do Soccerway nos jogos da matriz da Wikipédia (2010/11; pendência de fonte de 30/12/2026): o
    # jogo do mesmo par com o mesmo placar
    sw = F.soccerway(tp) if r["fonte_jogos"] == "Wikipédia" else []
    n_sw, usados_sw = 0, set()
    for direto in (True, False):   # primeiro o jogo do mesmo mando; depois o do mando trocado no Soccerway
        for j in liga if sw else []:
            if j["data"]:
                continue
            x = next((x for x in sw if id(x) not in usados_sw and (
                (x["mandante"], x["visitante"], x["gm"], x["gv"]) == (j["mandante"], j["visitante"], j["gm"], j["gv"]) if direto
                else (x["visitante"], x["mandante"], x["gv"], x["gm"]) == (j["mandante"], j["visitante"], j["gm"], j["gv"]))), None)
            if not x:
                continue
            usados_sw.add(id(x))
            j.update(data=x["data"], rodada=j.get("rodada") or x["rodada"], ordem_sem_data=True)
            j["obs"] = [o.replace(" (sem a data)", "") for o in j["obs"]]
            j["obs"].append(f"data e rodada do Soccerway ({x['rodada']}ª rodada; a RSSSF e a matriz da Wikipédia não dão a data)"
                            + ("" if direto else f"; o Soccerway dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} "
                                                 f"{x['visitante']}): fica o mando da matriz da Wikipédia"))
            n_sw += 1
    for j in liga if sw else []:
        if not j["data"] and j["fase"] == "Liga":
            j["obs"].append("o Soccerway não tem o jogo com este placar: sem a data")
    if n_sw:
        r["obs"].append(f"{n_sw} jogo(s) com a data e a rodada do Soccerway (página de resultados da Premier League "
                        f"{tp.replace('/', '-20')}, guardada em 30/12/2026)")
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
    # (2025/26 não tem os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par: a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, ou os dois virados; 2022/23: 9 jogos):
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
            # mandos: não é pulado)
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
                        jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                        jg["obs"].append(f"mando pela matriz de resultados da Wikipédia{com_ogol} (a lista da RSSSF não diz o "
                                         "mando)")
                        viradas += 1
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


def _sem_minuto(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """2003/04: os autores sem o minuto ("[Hamad Abdulla, Da'aej Nasser, Ali Amer]", "[Salim Khalifa (2); Muhannad
    Zaidan]", "Yousif Zowaid (pen)"), com o minuto em parte ("Salim Khalifa 13, Hamad Al-Khozami"). Autor desconhecido
    ("?") ou um lado sem nome: None (o texto fica em gols_texto)."""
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
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + PE(pv) * x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + PE(pv) * x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if tp in PARTICIPANTES or (tp in ORDEM and x.get("pos") is None):
            obs_linha[x["clube"]] = "participante, posição não conhecida (a RSSSF só tem a lista dos outros clubes)"
        elif tp in ORDEM and sum(1 for y in ordem if y.get("pos") == x["pos"]) > 1:
            obs_linha[x["clube"]] = f"empatado em {x['pos']}º (RSSSF)"
        elif tp in SO_CAMPEAO:
            obs_linha[x["clube"]] = ("campeão" if i == 1 else "vice" if i == 2 else "3º") + " pela lista de campeões da RSSSF"
        elif tp in MANUAL and x.get("obs") and x["obs"].startswith("saldo"):
            obs_linha[x["clube"]] = f"RSSSF: {x['obs']}"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp and tp not in SO_CAMPEAO else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        ida_volta = any(j.get("perna") for j in jogos if j["fase"] == f)
        saida.append((f, "mata_mata", "ida_volta" if ida_volta else "jogo_unico", ""))   # o desempate do título
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return f"pontos corridos, {r['n']} clubes (só os jogos e os pontos da tabela final)"
    if tp in SO_CAMPEAO:
        return "fase regular e quadrangular final dos 4 primeiros (só o campeão; o vice e o 3º da lista de campeões)"
    if tp in ORDEM:
        return f"pontos corridos, {r['n']} clubes (só a ordem final, sem os números)" if tp != "1976/77" else \
            f"pontos corridos, {r['n']} clubes (só os 3 primeiros e os outros participantes)"
    if tp == "1978/79":
        return f"pontos corridos, {r['n']} clubes (tabela incompleta: só os pontos da maioria)"
    if tp == "1984/85":
        return f"pontos corridos, {r['n']} clubes (só a tabela, sem os gols)"
    if tp in MEIO_TURNO:
        return f"pontos corridos, {r['n']} clubes (só a tabela do meio do turno e o campeão)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada na 15ª rodada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if any(j["fase"] == "Desempate do 5º lugar" for j in r["jogos"]):
        s += " e do 5º lugar"
    if any(j["fase"] == FINAL_AFC for j in r["jogos"]):
        s += ", e a final pela vaga na Copa da AFC (ida e volta)"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def _tipografia(nome: str) -> str:
    """A grafia sem as diferenças de tipografia: maiúsculas, acentos, hífen ou espaço, apóstrofo, hífen dobrado."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'\-]+", " ", n).strip()


def juntar_grafias(res: list[dict]) -> None:
    """O mesmo jogador escrito de jeitos que só diferem na tipografia ("Tamer al-Lawz" e "Tamer Al-Lawz", "Mohamed
    Shaherli" e "Mohamed Shahérli", "Mohannad Al--Boushi"), no mesmo clube: fica a grafia mais usada na liga (parecer da
    revisão de 30/12/2026). Grafias com outra letra ou sem o artigo ("Ussama" e "Oussama", "Akram Ali" e "Akram Al-Ali")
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


def _chave_grafia(nome: str) -> str:
    """A chave das grafias do mesmo jogador (regra comum de 02/01/2027): sem acento, apóstrofo, hífen, espaço e o "Al-",
    com a letra dobrada simples e "Ahmad" = "Ahmed"."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().replace("'", "")
    ps = [{"ahmad": "ahmed"}.get(p, p) for p in re.split(r"[\s\-]+", n) if p and p not in ("al", "el")]
    return re.sub(r"(.)\1+", r"\1", "".join(ps))


def juntar_grafias_temporada(res: list[dict]) -> None:
    """As grafias do mesmo jogador no mesmo clube e na mesma temporada (regra comum de 02/01/2027, D-313; SYR1-008): as
    que só diferem no apóstrofo, no "Al-", no hífen, na letra dobrada (_chave_grafia) e as de letra trocada da lista
    conferida (explicacoes.GRAFIAS). Fica a grafia mais usada na temporada (no empate, a mais usada no clube na liga)."""
    no_clube = Counter((g["clube"], g["jogador"]) for r in res for j in r["jogos"] for g in j["gols"])
    for r in res:
        alias = {(c, a): b for (t, c), m in GRAFIAS.items() if t == r["tp"] for a, b in m.items()}
        gs = [g for j in r["jogos"] for g in j["gols"] if g["jogador"]]
        grupo = defaultdict(Counter)
        for g in gs:
            grupo[(g["clube"], _chave_grafia(alias.get((g["clube"], g["jogador"]), g["jogador"])))][g["jogador"]] += 1
        canon = {}
        for (c, _), cont in grupo.items():
            if len(cont) > 1:
                melhor = sorted(cont, key=lambda n: (-cont[n], -no_clube[(c, n)], n))[0]
                canon.update({(c, n): melhor for n in cont})
        for g in gs:
            g["jogador"] = canon.get((g["clube"], g["jogador"]), g["jogador"])


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # "Syrian League" na RSSSF dos anos 60 a 80 ("Syrian League 1966/67"); "Syrian Premier League" nos artigos da
    # Wikipédia de 2006/07 em diante
    if tp >= "2006/07" or tp in ("2013", "2014"):
        return f"Syrian Premier League {tp}"
    return f"Syrian League {tp}"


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
    for r in res:   # o rebaixamento que a tabela não marca ou que a página desfaz (explicacoes.REBAIXAMENTO)
        for c, (caiu, nota) in REBAIXAMENTO.get(r["tp"], {}).items():
            linha = next((x for x in r["clf"] if x["clube"] == c), None)
            if linha is None:
                if not caiu:
                    continue
                # sem a posição (nenhum número inventado; regra (e) de 02/01/2027)
                linha = {"posicao": None, "clube": c, "jogos": None, "vitorias": None, "empates": None,
                         "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                         "situacao": "", "fonte": "RSSSF (a nota da página)", "observacao": ""}
                r["clf"].append(linha)
            if linha["situacao"] != "campeao":
                linha["situacao"] = "rebaixado" if caiu else ""
            linha["observacao"] = "; ".join(x for x in (linha["observacao"], nota) if x)
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        for (t, m, v), (m2, v2, motivo) in WIKI_CORRIGE.items():   # a casa da matriz da Wikipédia com o clube trocado
            if t != r["tp"]:
                continue
            r["obs"].append(f"correção na matriz da Wikipédia ({m2} x {v2}, que ela põe como {m} x {v}): {motivo}")
            for j in r["jogos"]:
                if (j["mandante"], j["visitante"]) == (m2, v2) and j["fonte"] == "Wikipédia":
                    j["obs"].append(f"a matriz da Wikipédia põe o jogo como {m} x {v} (explicacoes.WIKI_CORRIGE)")
    juntar_grafias(res)
    juntar_grafias_temporada(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("co_campeao")) if c}   # o campeão das edições só com o campeão
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": "" if tp in SO_CAMPEAO else r["n"] or "", "pontos_vitoria": r["pv"] or "",
                     "pontos_empate": PE(r["pv"]) if r["pv"] else "", "pontos_derrota": 0 if r["pv"] else "",
                     "formato": r["formato"],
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
        F.datas_finais(r["jogos"])   # D-259 e D-246 (a data de antes fica em data_ordem: os ids não mudam)
        # (o jogo que ganhou a data e a rodada depois, ordem_sem_data: 2010/11 pelo Soccerway, fica na ordem de antes)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"]) + (("", 0) if j.get("ordem_sem_data") else (
            j.get("data_ordem") or j["data"] or "", j.get("rodada") or 0)))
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
            for a0, a1, cid, prova in CIDADE_EPOCA.get(c["clube"], []):   # a cidade da época (D-29 a; regra (g))
                if a0 <= ini <= a1:
                    c["observacao"] = "; ".join(x for x in (c["observacao"], f"cidade da época: {cid} ({prova})") if x)
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        if tp in ARTILHEIRO_RSSSF:   # o publicado na página da RSSSF, com a 2ª fonte que confere (D-75; SYR1-003)
            w = ARTILHEIRO_WIKI_RSSSF.get(tp)
            for jog, cl_, n_ in ARTILHEIRO_RSSSF[tp]:
                fid = F.ler_rsssf.ARQUIVO[tp][:-5]
                if w and w[1] == n_:
                    usados.add(cl_)
                    ar_l.append({"temporada": tp, "jogador": jog, "clube": cl_, "gols": n_,
                                 "fonte": f"RSSSF ({fid}: Topscorer) e Wikipédia en (List of Syrian Premier League top "
                                          f"scorers: {w[0]}, {w[1]}) (D-75)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(x for x in (ed_l[-1]["observacao"], (
                        f"artilheiro: a RSSSF ({fid}: Topscorer) dá {jog} ({cl_}), {n_} gols"
                        + (f", e a Wikipédia en (List of Syrian Premier League top scorers), {w[0]}, {w[1]}" if w
                           else ", e não há segunda fonte")
                        + "; sem duas fontes iguais, fica de fora (D-75)")) if x)
        elif gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:   # D-75: só quando a lista de artilheiros da Wikipédia en dá o mesmo jogador e os mesmos gols
                topo = max(sum(c.values()) for c in por.values())
                lideres = sorted(p_ for p_, c in por.items() if sum(c.values()) == topo)
                w = ARTILHEIRO_WIKI.get(tp)
                if w and [_chave_grafia(w[0])] == [_chave_grafia(x) for x in lideres] and w[1] == topo:   # o nome pela chave das grafias
                    ar_l.append({"temporada": tp, "jogador": lideres[0], "clube": por[lideres[0]].most_common(1)[0][0],
                                 "gols": topo, "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}) e Wikipédia "
                                                        "en (List of Syrian Premier League top scorers) (D-75)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(x for x in (ed_l[-1]["observacao"], (
                        f"artilheiro: a soma dos gols com autor ({autores_ed} de {gols_ed}) dá {', '.join(lideres)} ({topo})"
                        + (f" e a Wikipédia en, {w[0]} ({w[1]})" if w else " e não há segunda fonte")
                        + "; sem duas fontes iguais, fica de fora (D-75)")) if x)
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"] or not (DADOS / "ogol" / f"{e['id']}.json").exists():
            continue
        rot = {v: k for k, v in F.OGOL_ROTULO.items()}.get(e["rotulo"], e["rotulo"])
        tp = rot if any(x["temporada"] == rot for x in lista()) else None   # o rótulo é a temporada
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
        "slug": "syr-1", "nome": "Campeonato Sírio", "nome_curto": "Sírio", "tipo": "liga", "nivel": 1,
        "pais": "SYR", "pais_nome": "Síria", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Sírio",
        "menu_painel": "Síria · 1ª divisão", "do_painel": "do Campeonato Sírio", "o_painel": "o Campeonato Sírio",
        "observacao": "liga nacional desde 1966/67 (Syrian League; First Division; Syrian Premier League); sem liga em "
                      "1970/71, 1971/72, 1973/74, 1977/78 e 1980/81; 2013 e 2014 em ano civil; 2010/11 sem campeão "
                      "(abandonada pela guerra civil); dos anos 60 e 70 só as tabelas ou a ordem final"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "SYR", "nome": "Síria", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao",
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
