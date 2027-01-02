"""Monta o pacote do Campeonato Iemenita (yem-1) em data/coleta/yem-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga unificada, de 1990/91 a 2023/24, as 26
  edições da lista de campeões da RSSSF, yemenchamp.html: os 25 campeões e 2014/15, abandonada, sem campeão, com a
  tabela do abandono). Ficam de fora a 2025/26 (suspensa desde 04/10/2026), as ligas do Norte e do Sul (de 1970/71 a
  1989/90; os títulos na observação da competição), Áden colonial, as copas, as ligas regionais e a repescagem.
  Campeão: a lista da RSSSF (campeoes.py); vice e 3º: a tabela final (nas temporadas de tabela única) ou o mata-mata
  (nas em fases), conferidos com a lista de campeões da Wikipédia. Rótulos da RSSSF ("2002", "2005", "2006", "2007",
  "2019/20", "2021"), com o da Wikipédia na observação.
  - só a tabela (com 1 ou 2 resultados soltos): 1991/92, 1993/94, 1994/95, 1996/97 e 2010/11; 1997/98 com 7 jogos;
  - com os jogos (parte deles sem a data, só o intervalo dos dias da rodada): 1998/99, 2000/01 (119 dos 240) e 2002 a
    2014/15; autores dos gols em 2002/03, 2003/04 e 2005; 2011/12 só com a tabela e o desempate do título;
  - em fases (parte2.py): 1990/91, 1999/00, 2019/20, 2021 e 2023/24.
- Jogos: da RSSSF (as rodadas, com a data quando há); o ogol confere (2021 e 2023/24).
- Classificação: a tabela final da RSSSF, com o campeão em cima; 2014/15, a tabela do abandono.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares.

Uso: python coleta/yem-1/importar.py [temporada ...]   (ex.: 1998/99 2021)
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
from clubes_yem import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_CONFERE, ARTILHEIRO_FORA, ARTILHEIRO_RSSSF, AWD, AWD_SEM_GOLS,  # noqa: E402
                         CONSERTA_TEXTO, JOGO_CORRIGE, NOME_JOGADOR, TABELA_RSSSF, VICE, WIKI_CORRIGE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "yem-1"
PACOTE = DADOS / "pacote"
FINAL_AFC = "Final pela vaga na Copa da AFC"
ORDEM_FASE = {"Liga": 0, "Desempate do 2º lugar": 1, "Desempate do título": 2, FINAL_AFC: 3}
# pontos por vitória quando a tabela não deixa ver (2 até 1993/94; "introduction of 3 points/win" em 1994/95)
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases pela RSSSF (parte2.py)
PARTE_2 = {"1990/91", "1999/00", "2019/20", "2021", "2023/24"}
# resultados sem placar da RSSSF ("bt": vitória do 1º; "lt": do 2º; "drw": empate), código comum (a) de 02/01/2027:
# entram com o resultado_especial vit_m / vit_v / emp e os gols vazios, no fim da temporada (os ids de antes não mudam):
# temporada -> [(mandante, visitante, código, rodada, a linha da RSSSF)]. Só 1997/98 tem na liga (yemen98, 19ª rodada); os
# outros "bt"/"drw" das páginas são das copas e das ligas de baixo, fora
SEM_PLACAR: dict = {
    "1997/98": [("Al-Wahda de Sanaa", "Al-Zohra", "vit_m", 19, "Al-Wahda            bt  Al-Zohra"),
                ("Al-Ahli de Sanaa", "Al-Sha'ab Hadramaut", "emp", 19, "Al-Ahli             drw Al-Shaab Hadramaut")],
}
# rebaixados fora da tabela (os excluídos, que a RSSSF lista com "-." sem posição): a linha entra no fim, com a marca e a
# nota, sem posição e sem números (RC5-675)
# (código comum (e), 02/01/2027): temporada -> {clube: a prova}. Os três clubes de Áden de 2021 ("excluded after two
# no-shows") não entram: saíram para formar a liga de Áden ("all Aden clubs withdrew from the official championship to
# form an independent league", RSSSF yemen2022), não foram para a 2ª divisão
_EXCL_1011 = ("excluído (RSSSF yemen2011: \"excluded\", sem números); a liga de 2011/12 tem os 10 que ficaram e os 4 que "
              "subiram (\"Promoted: Al-Wahda (Aden), Shula (Aden), Najim Sabaa (Damar) and Taliya (Taizz)\"): a vaga dele "
              "foi para a 2ª divisão, com o Al-Wahda de Sanaa (\"Relegated\")")
REBAIXADOS_FORA: dict = {
    "2010/11": {"Al-Rasheed de Taiz": _EXCL_1011 + "; jogou a 2ª divisão de 2011/12 e voltou a subir (\"Promoted: ... "
                                                   "Al-Rasheed (Taizz)\", RSSSF yemen2012)",
                "Al-Saqr": _EXCL_1011 + "; jogou a 2ª divisão de 2011/12 e voltou a subir (\"Promoted: ... Al-Saqr "
                                        "(Taizz)\", RSSSF yemen2012)",
                "Hassan Abyan": _EXCL_1011 + "; não joga a 1ª divisão de 2011/12 nem a de 2013"},
    "2023/24": {c: "excluído depois de faltar a dois jogos (RSSSF yemen2024: \"excluded after two no-shows\"; os jogos dele "
                   "foram anulados); a liga seguinte (2025/26, suspensa e fora do pacote pela D-320; RSSSF yemen2026) tem "
                   "os 10 que ficaram e os 4 que subiram (\"[P]\"): a vaga dele foi para a 2ª divisão, com o Al-Sha'ab de "
                   "Ibb e o Al-Samoon (\"Relegated\")" for c in ("Al-Saqr", "Al-Taliya de Taiz")},
}
# rebaixados que a tabela não marca (a repescagem, "Relegation Playoff", fora do pacote): temporada -> {clube: a prova}
REBAIXADOS: dict = {
    "2005": {"Al-Wahda de Sanaa": "perdeu a repescagem (\"Relegation Playoff [Aug 19]: Yarmuk 3-1 Wahda S\", RSSSF yemen05) "
                                  "e jogou a 2ª divisão de 2006 (subiu como 1º do grupo A: \"Al-Wahda (Sanaa) ... "
                                  "Promoted\", RSSSF yemen06)"},
    "2007": {"Al-Tilal": "perdeu a repescagem nos pênaltis (\"Tilal 1-1 Wahda S [aet, 1-3 pen]\"; \"NB: Al-Tilal "
                         "relegated\", RSSSF yemen07) e jogou a 2ª divisão de 2007/08 (subiu como 1º do grupo B: "
                         "\"Al-Tilal (Aden) ... Promoted\", RSSSF yemen08)"},
}
PARTE_2_PENDENTE: set = set()
SEM_WIKI: set = set()
SO_PONTOS: dict = {}
MANUAL: dict = {}
ORDEM: dict = {}
SO_CAMPEAO: set = set()
MEIO_TURNO: set = set()
PARTICIPANTES: dict = {}
TABELA_WIKI: set = set()
SEM_JOGOS_RSSSF: set = set()
TEXTO_TEMPORADA = {
    "1990/91": "primeira liga do Iêmen unificado: 16 clubes do Norte e 16 do Sul em 4 grupos de 8 (4 de cada lado em cada "
               "grupo; jogados de 01/11/1990 a 15/03/1991; a RSSSF só tem as tabelas), os campeões dos grupos nas "
               "semifinais, a disputa do 3º lugar e a final em ida e volta; os 4 primeiros de cada grupo formaram a 1ª "
               "divisão de 1991/92",
    "1991/92": "a RSSSF só tem a tabela final e um resultado solto (\"Tilal Aden 9-1 Samoun\", a maior goleada); "
               "temporada de 14/11/1991 a 25/09/1992; 2 pontos por vitória",
    "1993/94": "a RSSSF só tem a tabela final e um resultado solto (\"Shamsan Aden 7-0 Al-Shaab Sanaa\", a maior goleada); "
               "temporada de 26/08/1993 a 12/11/1994; 2 pontos por vitória; não houve liga em 1992/93",
    "1994/95": "a RSSSF só tem a tabela final e dois resultados soltos; primeira temporada com 3 pontos por vitória "
               "(\"introduction of 3 points/win\"); de 13/04/1995 a 30/09/1995",
    "1996/97": "a RSSSF só tem a tabela final e dois jogos da última rodada (\"Final Round\"); de 05/09/1996 a 14/03/1997; "
               "não houve liga em 1995/96 (só a copa)",
    "1997/98": "a RSSSF só tem a tabela final e 9 jogos (a abertura, um jogo de fevereiro, os 5 da 18ª rodada e 2 da 19ª); "
               "os da 19ª vêm só com o resultado (\"bt\", \"drw\"), sem o placar: entram como vitória ou empate sem "
               "placar (código comum (a), 02/01/2027)",
    "1998/99": "a RSSSF tem todas as rodadas, mas 31 jogos vêm sem o resultado (\"-\" e \"ppd\", da 14ª rodada em diante); "
               "a maior parte das rodadas só com o intervalo dos dias (\"[Dec 4,5]\"), sem a data de cada jogo",
    "2000/01": "a RSSSF tem as rodadas 1 a 15 (com jogos adiados, \"ppd\") e jogos soltos das rodadas 16 a 18 e 24: 119 dos "
               "240 jogos; o Al-Wahda de Sanaa perdeu 4 pontos (\"[-4]\" na tabela)",
    "2002": "a RSSSF tem todas as rodadas, mas 15 jogos vêm sem o resultado (\"-\")",
    "2005": "o 10º e o 11º (Al-Wahda de Sanaa e Al-Yarmuk Al-Rawda) jogaram a repescagem (\"Relegation Playoff\", "
            "19/08/2005: Al-Yarmuk Al-Rawda 3-1 Al-Wahda de Sanaa), que fica de fora; o Al-Wahda de Sanaa caiu",
    "2006": "os 4 jogos da 1ª rodada em que um dos clubes não compareceu (\"dns\") foram dados (3-0 ou 0-3); o Al-Taawun "
            "x Shabab Al-Jeel tinha sido dado como 1-3 (\"earlier reported 1-3\")",
    "2007": "o 10º e o 11º (Al-Tilal e Al-Wahda de Sanaa) jogaram a repescagem (\"Relegation Playoff\", 04/08/2007: 1-1 "
            "e 1-3 nos pênaltis para o Al-Wahda de Sanaa), que fica de fora; o Al-Tilal caiu (\"NB: Al-Tilal relegated\")",
    "2010/11": "o Al-Rasheed de Taiz, o Al-Saqr e o Hassan Abyan foram excluídos (\"excluded\"): ficam no fim da "
               "classificação, sem posição e sem números, como rebaixados (não "
               "jogaram a 1ª divisão de 2011/12: o Al-Saqr e o Al-Rasheed de Taiz voltaram a subir da 2ª divisão no fim "
               "dela, \"Promoted\" na RSSSF yemen2012); a RSSSF só tem a tabela final, sem os jogos",
    "2011/12": "a RSSSF só tem a tabela final e o desempate do título entre o Al-Sha'ab de Ibb e o Al-Ittihad de Ibb (48 "
               "pontos), em 25/07/2012: 3-2 para o Al-Sha'ab; não houve liga em 2012 (a seguinte é a de 2013)",
    "2013": "primeira temporada de ano civil depois da 2011/12",
    "1999/00": "os 2 últimos de cada grupo jogaram a repescagem (\"Relegation Playoffs\", 23/04/2000: Hassan Abyan 2-1 "
               "Shamsan e Al-Sharara 0-3 Al-Sha'ab de Sanaa), que fica de fora; o Al-Sharara e o Shamsan caíram; a maior "
               "parte das rodadas só com o intervalo dos dias, sem a data de cada jogo",
    "2019/20": "YFA Tournament, o primeiro torneio nacional desde o começo da guerra civil (decisão do Guilherme de "
               "23/12/2026: oficial, em duas fases); a fase classificatória regional (de 11/07 a 01/10/2019) só com as "
               "tabelas (com menos jogos que o turno completo em alguns grupos) e os 3 desempates do 1º lugar, sem a data; "
               "a fase final no Estádio Olímpico de Seiyun (12 a 26/01/2020): os grupos só com as tabelas, as semifinais "
               "e a final (0-0 na prorrogação, 3-2 nos pênaltis; público de 40.000); o ogol só tem a final",
    "2021": "a liga voltou com os 14 clubes de 2014/15, em dois grupos (em Seiyun e em Ataq), de 15/09 a 17/11/2021; os três "
            "clubes de Áden (Al-Tilal, Al-Shula e Al-Wahda de Áden) faltaram aos dois primeiros jogos, foram excluídos e "
            "formaram uma liga local: os jogos deles (\"n/p\", anulados) ficam de fora (decisão do Guilherme); a "
            "repescagem Shabab Al-Jeel 2-2 Al-Sha'ab de Ibb (3-4 nos pênaltis, 11/11) fica de fora; o Fahman foi campeão "
            "nos pênaltis (0-0, 4-2) sobre o Al-Wahda de Sanaa; a página da RSSSF se chama 2021/22 e o ogol, 2020/21",
    "2023/24": "dois grupos (jogos em Sanaa e em Seiyun) de outubro de 2023 a janeiro de 2024; o Al-Saqr (grupo 1) e o "
               "Al-Taliya de Taiz (grupo 2) foram excluídos depois de faltar a dois jogos (\"excluded after two "
               "no-shows\"): os jogos deles (\"n/p\", anulados) ficam de fora (decisão do Guilherme), e eles ficam no "
               "fim da classificação, sem posição e sem números, como rebaixados; o \"Golden "
               "Square\" (Al-Murabae al-Dhahabi) dos 2 primeiros de cada grupo, em Mukalla e Sanaa, de 27/01 a "
               "11/02/2024",
    "2014/15": "a liga parou em janeiro de 2015 pela guerra civil (\"league interrupted in Jan 2015 due to civil unrest and "
               "subsequently abandoned\"); a tabela é a do abandono (de 14 a 17 jogos por clube); de 2015 a 2019 não "
               "houve liga",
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
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "#")]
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
        r["obs"].append(f"fora da tabela: {nome_} (RSSSF: \"{ob_.strip()}\"; os jogos dele foram anulados)")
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
    mesmo_mando(liga, r)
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
        n_wiki, n_rsssf = sum(x["jogos"] for x in wt.values()), sum(x["jogos"] for x in tab0.values())
        if wt and n_wiki != n_rsssf:   # a tabela parcial da Wikipédia (1998-99, 2000-01, 2002): só a nota
            r["obs"].append(f"a tabela da Wikipédia é parcial ({n_wiki // 2} jogos; a da RSSSF tem {n_rsssf // 2}): não confere")
            wt = {}
        r["conf"]["tabela da Wikipédia"] = (sum(1 for c, x in tab0.items() if c in wt and (wt[c]["jogos"], wt[c]["v"], wt[c]["e"],
                                                wt[c]["d"], wt[c]["gp"], wt[c]["gc"]) == (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])),
                                            sum(1 for c, x in tab0.items() if c in wt and (wt[c]["jogos"], wt[c]["v"], wt[c]["e"],
                                                wt[c]["d"], wt[c]["gp"], wt[c]["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])))
        if not wt:
            r["conf"].pop("tabela da Wikipédia")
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


def mesmo_mando(jogos: list[dict], r: dict, fase: str = "Liga") -> None:
    """Os pares com o mesmo mandante nos dois jogos de turno e returno (a lista da RSSSF erra o mando de um deles; sem
    outra fonte, fica a lista): a nota no jogo e na edição."""
    por = defaultdict(list)
    for j in jogos:
        if j["fase"] == fase:
            por[(j["mandante"], j["visitante"], j.get("grupo", ""))].append(j)
    n = 0
    for (m, v, _g), js in por.items():
        if len(js) > 1 and not any(x["mandante"] == v and x["visitante"] == m for x in jogos if x["fase"] == fase):
            n += 1
            for j in js:
                j["obs"].append(f"a lista da RSSSF põe o {m} como mandante nos dois jogos contra o {v} (o mando de um deles "
                                "está trocado; sem outra fonte, fica o da lista)")
    if n:
        r["obs"].append(f"{n} par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista)")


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
            # o minuto solto depois de outro do mesmo autor ("Younas 29, 53", 2005): o autor de antes
            sol = re.fullmatch(r"(\d+)(?:\+(\d*))?\s*(pen|og)?", item)
            if sol and gols:
                tipo_s = "contra" if sol.group(3) == "og" else "penalti" if sol.group(3) == "pen" else "normal"
                gols.append((gols[-1][0], int(sol.group(1)) + int(sol.group(2) or 0), tipo_s))
                continue
            item = re.sub(r"([a-z])(\d)", r"\1 \2", item)   # "Muhammad Ramadan38"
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
    if re.fullmatch(r"\[?\s*(tba|\?)\s*\]?", j["autores"] or "", flags=re.I):   # "[tba]" (2014/15): autores a anunciar
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    lados = (j["mandante"], j["visitante"])
    if not a or sum(len(x) for x in a) != j["gm"] + j["gv"]:
        a = _sem_minuto(j["autores"], j["gm"], j["gv"]) or a
    if not a:
        return [], j["autores"].strip("[] ")
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    for g in gols:   # duas grafias do mesmo jogador (explicacoes.NOME_JOGADOR)
        g["jogador"] = NOME_JOGADOR.get((g["clube"], g["jogador"]), g["jogador"])
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["jogador"].lower() in ("og", "o.g", "own goal"):   # "[...; og]" (2003/04): gol contra sem o autor
            g["jogador"], g["tipo"] = "", "contra"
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
        caiu = (re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)) or x["clube"] in REBAIXADOS.get(tp, {})
        if x["clube"] in REBAIXADOS.get(tp, {}):
            obs_linha[x["clube"]] = "rebaixado: " + REBAIXADOS[tp][x["clube"]]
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
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if r["of"].get("sem_campeao"):
        s += " (abandonada: a tabela do abandono)"
    elif not n_liga:
        s += " (sem jogos: só a tabela final)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if any(j["fase"] == "Desempate do 2º lugar" for j in r["jogos"]):
        s += ", com desempate do 2º lugar"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += f" ({n_liga} dos {r['esperados']} jogos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # "Yemeni League" na Wikipédia; a RSSSF chama a de 1998/99 de "Excellent League", a de 2009/10 em diante de "Yemen
    # League Division One" e a de 2019/20 de "YFA Tournament"
    if tp == "2019/20":
        return "YFA Tournament 2019/20"
    return f"Yemeni League {tp}"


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
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
        if o["temporada"] not in PARTE_2:   # na tabela única, o vice e o 3º são os da tabela (a Wikipédia confere)
            o["wiki_vice"], o["wiki_terceiro"] = o["vice"], o["terceiro"]
            o["vice"] = o["terceiro"] = None
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        of_ = r["of"]
        if of_.get("rotulo_wiki"):
            r["obs"].append(f"a Wikipédia chama a temporada de {of_['rotulo_wiki']}")
        for k, nome_k, pos_k in (("wiki_vice", "vice", 1), ("wiki_terceiro", "3º", 2)):
            if of_.get(k) and len(r["clf"]) > pos_k and r["clf"][pos_k]["clube"] != of_[k]:
                r["obs"].append(f"a lista de campeões da Wikipédia põe o {of_[k]} como {nome_k}; a tabela da RSSSF dá o "
                                f"{r['clf'][pos_k]['clube']} ({pos_k + 1}º)")
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        if of_.get("artilheiro_wiki"):   # D-75: o artilheiro da Wikipédia só entra conferido por outra fonte
            assert (r["tp"] in ARTILHEIRO_CONFERE) != (r["tp"] in ARTILHEIRO_FORA), r["tp"]
            if r["tp"] in ARTILHEIRO_FORA:
                r["obs"].append(ARTILHEIRO_FORA[r["tp"]])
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
        for m_, v_, esp_, rod_, lin_ in SEM_PLACAR.get(tp, []):   # no fim da temporada (_fim), sem mudar os ids de antes
            txt_ = (f"empate sem placar conhecido (a RSSSF diz só \"drw\": \"{lin_}\")" if esp_ == "emp" else
                    f"vitória do {m_ if esp_ == 'vit_m' else v_} sem placar conhecido (a RSSSF diz só "
                    f"\"{'bt' if esp_ == 'vit_m' else 'lt'}\": \"{lin_}\")")
            r["jogos"].append(F._novo(m_, v_, None, None, None, "RSSSF", F.ler_rsssf.ARQUIVO[tp][:-5], rodada=rod_,
                                      esp=esp_, _fim=1, obs=[txt_, "sem a data (a RSSSF não dá a data do jogo)"]))
        jogos = sorted(r["jogos"], key=lambda j: (j.get("_fim", 0), ordem_fase[j["fase"]], j["grupo"], j["data"] or "",
                                                   j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = j.get("esp", "")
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
        for c_, nota_ in REBAIXADOS_FORA.get(tp, {}).items():   # código comum (e): o excluído, no fim, sem posição e sem números
            assert all(x["clube"] != c_ for x in r["clf"]), (tp, c_)
            r["clf"].append({"posicao": None, "clube": c_, "jogos": None, "vitorias": None, "empates": None,
                             "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                             "situacao": "rebaixado", "fonte": "RSSSF (fora da tabela: excluído)", "observacao": nota_})
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        if tp in ARTILHEIRO_RSSSF:   # o publicado na página da RSSSF
            for jog, cl_, n_ in ARTILHEIRO_RSSSF[tp]:
                usados.add(cl_)
                ar_l.append({"temporada": tp, "jogador": jog, "clube": cl_, "gols": n_,
                             "fonte": f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: Topscorer)"})
        elif of.get("artilheiro_wiki") and tp in ARTILHEIRO_CONFERE:   # a lista de campeões da Wikipédia, conferida (D-75)
            jog, cl_, n_ = of["artilheiro_wiki"]
            usados.add(cl_)
            ar_l.append({"temporada": tp, "jogador": jog, "clube": cl_, "gols": n_,
                         "fonte": f"Wikipédia (lista de campeões do artigo \"Yemeni League\") e {ARTILHEIRO_CONFERE[tp]}"})
        # a soma dos gols com autor de uma fonte só não dá o artilheiro (D-75: duas fontes que se conferem)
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
        "slug": "yem-1", "nome": "Campeonato Iemenita", "nome_curto": "Iemenita", "tipo": "liga", "nivel": 1,
        "pais": "YEM", "pais_nome": "Iêmen", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Iemenita",
        "menu_painel": "Iêmen · 1ª divisão", "do_painel": "do Campeonato Iemenita", "o_painel": "o Campeonato Iemenita",
        "observacao": "liga do Iêmen unificado desde 1990/91 (Yemeni League; Excellent League; Yemen League Division One); "
                      "sem liga em 1992/93, 1995/96, de 2015 a 2019 (guerra civil), em 2020/21, 2022/23 e 2024/25; 2014/15 "
                      "abandonada (sem campeão); 2019/20 é o YFA Tournament; 2025/26 suspensa desde 04/10/2026 (fora). "
                      "Antes da unificação (fora do pacote), pela lista da RSSSF: Iêmen do Norte (1978/79 a 1989/90) — "
                      "Al-Wahda de Sanaa 1978/79, Al-Zohra 1979/80, Al-Ahli de Sanaa 1980/81, 1982/83, 1983/84 e 1987/88, "
                      "Al-Sha'ab de Sanaa 1981/82, Al-Ahli de Taiz 1985/86 (a Wikipédia dá o Al-Shorta de Sanaa), Al-Yarmuk "
                      "Al-Rawda (Al-Yarmouk) 1988/89 e 1989/90; Iêmen do Sul (1970/71 a 1989/90) — Al-Tilal 1970/71, "
                      "1976/77, 1979/80, 1981/82, 1982/83 e 1986/87, Shabab Al-Jeel 1974/75, Al-Wahda de Áden 1975/76, "
                      "1987/88 e 1988/89, Shabab Al-Jeel e Al-Ahli de Hodeida divididos em 1978/79, Al-Shorta de Áden "
                      "1983/84, Al-Shula 1989/90 (a RSSSF põe os clubes de Hodeida, do Norte, na coluna do Sul em 1974/75 e "
                      "1978/79; a Wikipédia deixa em branco)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "YEM", "nome": "Iêmen", "confederacao": "AFC"}])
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
