"""Monta o pacote do Campeonato Taiwanês (tpe-1, a 1ª divisão de Taipé Chinesa) em data/coleta/tpe-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1983 a 2025/26, as 41 da lista de campeões da
  RSSSF, taiwanchamp.html: National Football League 1983 a 2005, Fubon Enterprise Football League 2006 a 2008,
  Intercity Football League / City A-League / National Urban League 2009 a 2015/16 e Taiwan Football Premier League de
  2017 em diante). Campeão, vice, 3º e 4º: a lista (campeoes.py). Fora: 1967/68 (Wah Kiu Yat Po), a Intercity de 2007 e
  2008 (corria ao lado da Enterprise), os classificatórios, a repescagem, a 2ª divisão, as copas e 2026/27. A 2016/17 da
  RSSSF se chama "2017" (decisão do Guilherme).
  - só os quatro primeiros (SO_TOP4): 1984, 1998, 1999, 2001/02, 2002/03 e 2004 (a lista; nenhuma fonte tem a tabela);
  - os quatro primeiros e os outros participantes, sem números (PARTICIPANTES): 1983, 1986 a 1993, 1995 e 1996;
  - só a tabela: 1985, 1997 e 2000/01; 1994 com a tabela da RSSSF (o Ta Tung em 1º, depois desclassificado) só em
    tabelas_publicadas e a classificação pela lista (decisão do Guilherme);
  - com jogos: 2005 a 2025/26; em fases (parte2.py): 2010, 2014, 2015/16 e 2017.
- Jogos: da RSSSF (as rodadas, com a data). Conferem: o ogol (2009, 2011 a 2014, 2017), a matriz de resultados da
  Wikipédia (nas temporadas de dois turnos) e as caixas de jogo da Wikipédia de 2005 a 2007, que dão também os autores dos
  gols (só nos jogos em que os gols dos dois lados estão todos lá), os cartões e o estádio.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; o top-4 da lista
  contra a tabela; RSSSF x ogol nos placares.

Uso: python coleta/tpe-1/importar.py [temporada ...]   (ex.: 2009 2017)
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
from clubes_tpe import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_CONFERE, CIDADE_EPOCA, CONSERTA_TEXTO, DATA_CORRIGE, OGOL_CORRIGE,  # noqa: E402
                         GRAFIA_AUTOR, ROMANIZA, TABELA_RSSSF, rebaixamento)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "tpe-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
SO_TOP4 = {"1984", "1998", "1999", "2001/02", "2002/03", "2004"}
PARTICIPANTES = {"1983", "1986", "1987", "1988", "1989", "1990", "1991", "1992", "1993", "1995", "1996"}
# a tabela da RSSSF só em tabelas_publicadas; a classificação pela lista (decisão do Guilherme de 23/12/2026)
TABELA_SO_PUBLICADA = {"1994"}
# temporadas de dois turnos (a matriz de resultados da Wikipédia tem um jogo por mando); nas de três turnos não confere
DOIS_TURNOS = {"2008", "2011", "2012", "2013"}
# os times da seleção sub-23 (olímpica) com o nome de patrocinador (decisão do Guilherme de 23/12/2026: clubes com o nome
# da época, com a nota)
SUB23 = {"China Steel": "era a seleção sub-23 (olímpica) de Taipé Chinesa, com o nome do patrocinador (Wikipédia)",
         "Fubon Financial": "era a seleção sub-23 (olímpica) de Taipé Chinesa, com o nome do patrocinador (RSSSF de 2008: "
                            "\"[Taiwan U-23]\"; Wikipédia)"}
TEXTO_TEMPORADA = {
    "1983": "a RSSSF tem os quatro primeiros (\"Top Final Table\") e os outros três participantes, sem a ordem nem os números "
            "(fonte: South China Morning Post); nenhum rebaixado",
    "1984": "só os quatro primeiros, pela lista de campeões da RSSSF (nenhuma fonte tem a tabela)",
    "1994": "a tabela da RSSSF (fonte: Sergei Makarov) tem o Ta Tung em 1º (12 jogos, 19 pontos), mas \"it would seem Ta Tung "
            "were later disqualified as the top-4 of the season eventually was: 1. Tai Power, 2. Taipei City Bank, 3. Flying "
            "Camel, 4. Lu Kuang\"; a lista de campeões dá o Taipower campeão (decisão do Guilherme de 23/12/2026: vale a "
            "lista). A tabela fica em tabelas_publicadas; a classificação tem os quatro da lista e depois os outros na ordem "
            "da tabela, sem os números (o Ta Tung por último, como desclassificado). O Ming Chuan e o Thunder Bird jogaram só "
            "7 jogos (\"Relegated\")",
    "2005": "depois da temporada a liga foi reorganizada (RSSSF: \"reduced to 4 clubs (Tatung and Taipower, and two new clubs, "
            "China Steel and Fubon Financial\")",
    "2006": "Fubon Enterprise Football League, com 4 clubes em três turnos; Tatung e Taipower empataram em 18 pontos: título "
            "do Tatung no confronto direto (RSSSF: \"[3 2 0 1 6-2 6]\" e \"[3 1 0 2 2-6 3]\"); o China Steel era a seleção "
            "sub-23 (olímpica) de Taipé Chinesa e o Fubon Financial, o time do National Sports Training Center (o antigo "
            "Lukuang), pelos artigos da Wikipédia",
    "2007": "4 clubes em dois turnos (o 1º em Fongshan em janeiro, o 2º em Taipei em abril, com a pausa para a seleção "
            "olímpica); o Chateau Kenting era o time do National Sports Training Center e o Fubon Financial, a seleção "
            "sub-23 (Wikipédia)",
    "2008": "o Fubon Financial era a seleção sub-23 de Taipé Chinesa (RSSSF: \"[Taiwan U-23]\"); Taipower e Tatung empataram "
            "em 35 pontos: título do Taipower pelo saldo (28 x 23)",
    "2009": "Intercity Football League, 1ª divisão pela primeira vez (Division A, 6 clubes em três turnos); o classificatório "
            "de janeiro, a repescagem e a Division B ficam fora; Kaohsiung Yaoti e Kaohsiung County Taipower empataram em 34 "
            "pontos: título do Yaoti (venceu dois dos três jogos entre eles)",
    "2010": "City A-League: primeira fase com 9 clubes (a \"Intermediate Round\" 1 e 2, de 1º e 8/5, no lugar da 4ª "
            "rodada) e a fase final dos 6 primeiros, com os números da primeira; o Ming Chuan, o I-Shou University e o NSTC "
            "voltaram à liga (RSSSF)",
    "2014": "National Urban League: o classificatório de maio (Air Source Utilities, Chiayi County, Royal Blues) fica fora; "
            "o Taipower ganhou as duas fases e foi campeão sem a final (\"As Taipower won both stages, they automatically "
            "are champions\")",
    "2015/16": "National Urban League, de setembro de 2015 a abril de 2016: o classificatório (maio e agosto de 2015) fica "
               "fora; o Air Source Utilities (o Hang Yuan) e o Taichung City terminaram nos dois últimos lugares e foram ao "
               "classificatório de 2016",
    "2017": "a 1ª Taiwan Football Premier League, a \"2016/17\" da RSSSF (os jogos de janeiro a novembro de 2017; decisão do "
            "Guilherme de 23/12/2026: fica \"2017\", como a Wikipédia e a liga); o classificatório de julho e agosto de 2016 "
            "e a \"Qualification Playoff\" de janeiro de 2018 ficam fora; o Taichung City não se inscreveu; a final: Tatung "
            "campeão pelo gol fora (1-1 em Kaohsiung, 0-0 em Taipei); o Fujen University (o Hang Yuan) em 3º",
    "2011": "Taipower e Tatung empataram em 30 pontos: título do Taipower pelo saldo (36 x 29); rodadas fora de ordem na RSSSF",
    "2012": "Taipower e Tatung empataram em 27 pontos: título do Taipower no confronto direto (RSSSF: \"[2 1 0 1 2-1 3]\" e "
            "\"[2 1 0 1 1-2 3]\"; os dois ganharam um jogo, e o Taipower fez 2-1 no saldo)",
    "2018": "o NSTC não se apresentou na 14ª rodada (Royal Blues 5-0, \"NSTC dns\") e deixou a liga depois da temporada",
    "2022": "o CPC desistiu antes do começo (RSSSF: \"withdrew\"): 7 clubes, cada um com 3 rodadas de folga",
}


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


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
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


def casar(a: list[dict], b: list[dict], mando: bool = True) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes (com o mesmo mando, ou sem olhar o mando) com a data mais
    perto; cada jogo de b casa uma vez só."""
    chave = (lambda x: (x["mandante"], x["visitante"])) if mando else (lambda x: frozenset((x["mandante"], x["visitante"])))
    por_par = defaultdict(list)
    for x in b:
        por_par[chave(x)].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get(chave(j), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_tabela(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int | None, base: dict | None = None) -> None:
    """A tabela calculada dos jogos js (mais a tabela `base`, a do começo da fase com os pontos levados) contra a tab."""
    if not pv or not tab:
        return
    calc = tabela(js, pv)
    for x in tab:
        cc = dict(calc.get(x["clube"]) or {})
        if base:
            b = base.get(x["clube"]) or {}
            for k, q in (("jogos", "jogos"), ("vitorias", "v"), ("empates", "e"), ("derrotas", "d"), ("gols_pro", "gp"),
                         ("gols_contra", "gc")):
                cc[k] = cc.get(k, 0) + (b.get(q) or 0)
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela{', ' + rotulo if rotulo else ''}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def _pares(a: list[dict], b: list[dict]) -> list[tuple[dict, dict, bool]]:
    """Casa cada jogo de a (RSSSF) com um de b (outra fonte) do mesmo par de clubes, cada um uma vez só: primeiro o mesmo
    mando e o mesmo placar (o mais perto na data), depois o mando trocado com o placar trocado, depois o mesmo mando com
    outro placar e por fim o mando trocado com outro placar. [(jogo de a, jogo de b, mando trocado)]."""
    def dist(j, x):
        return abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j.get("data") and x.get("data") else 999
    usados_a, usados_b, saida = set(), set(), []
    etapas = ((False, True), (True, True), (False, False), (True, False))
    for trocado, mesmo_placar in etapas:
        cands = []
        for k, j in enumerate(a):
            if id(j) in usados_a:
                continue
            for i, x in enumerate(b):
                if id(x) in usados_b:
                    continue
                par = (x["visitante"], x["mandante"]) if trocado else (x["mandante"], x["visitante"])
                if par != (j["mandante"], j["visitante"]):
                    continue
                pl = (x["gv"], x["gm"]) if trocado else (x["gm"], x["gv"])
                if (pl == (j["gm"], j["gv"])) != mesmo_placar:
                    continue
                cands.append((dist(j, x), k, i, j, x))
        for _, _, _, j, x in sorted(cands, key=lambda t: t[:3]):
            if id(j) not in usados_a and id(x) not in usados_b:
                usados_a.add(id(j))
                usados_b.add(id(x))
                saida.append((j, x, trocado))
    return saida


def conferir_ogol(r: dict, tp: str, jogos: list[dict]) -> None:
    """RSSSF x ogol (_pares). Mesmo placar: a hora do ogol, quando a data é a mesma (ou a um dia), e a data dele quando a
    RSSSF não tem a data; placar diferente: na lista de diferenças. O mando trocado conta à parte (fica o da RSSSF)."""
    og = F.ogol(tp)
    if not og:
        return
    liga = [j for j in jogos if not j.get("awd")]
    ok = dif = trocado = datas = 0
    for j, x, troca in _pares(liga, og):
        pl = (x["gv"], x["gm"]) if troca else (x["gm"], x["gv"])
        trocado += troca
        if pl == (j["gm"], j["gv"]):
            ok += 1
            perto = x["data"] and j["data"] and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1
            if perto:
                j["hora"] = j.get("hora") or x.get("hora")
            if not j["data"] and x["data"]:
                j["data"] = x["data"]
                j["obs"].append("data do ogol (a RSSSF não dá a data)")
            elif not perto and x["data"]:
                datas += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol "
                             + (f"com o mando trocado, {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" if troca else
                                f"{x['gm']}-{x['gv']}") + f", {x['data']})")
    r["conf"]["ogol"] = (ok, dif)
    if trocado:
        r["obs"].append(f"{trocado} jogo(s) com o mando trocado no ogol (fica o da RSSSF)")
    falta = len(liga) - ok - dif
    if falta > 0:
        r["obs"].append(f"o ogol não tem {falta} dos {len(liga)} jogos")
    if datas:
        r["obs"].append(f"{datas} data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF)")


def conferir_tm(r: dict, tp: str, jogos: list[dict]) -> None:
    """RSSSF x calendário do transfermarkt (de 2017 em diante; pendências de 30/12/2026), só para conferir: o placar e o
    mando (_pares); nada muda nos jogos."""
    tm = F.transfermarkt(tp)
    if not tm:
        return
    liga = [j for j in jogos if not j.get("awd")]
    ok = dif = trocado = 0
    for j, x, troca in _pares(liga, tm):
        pl = (x["gv"], x["gm"]) if troca else (x["gm"], x["gv"])
        trocado += troca
        if pl == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt "
                             + (f"com o mando trocado, {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" if troca else
                                f"{x['gm']}-{x['gv']}") + f", {x['data']})")
    r["conf"]["transfermarkt"] = (ok, dif)
    r["obs"].append(f"o calendário do transfermarkt confere {ok} jogo(s) com o mesmo placar"
                    + (f", {trocado} com o mando trocado (fica o da RSSSF)" if trocado else ", todos com o mesmo mando"))


def conferir_matriz(r: dict, tp: str, jogos: list[dict]) -> None:
    """RSSSF x a matriz de resultados da Wikipédia (_pares; nos três turnos, as casas "match1_", "match2_"...)."""
    wr = [{"mandante": m, "visitante": v, "gm": gm, "gv": gv, "data": None} for m, v, gm, gv in F.wiki_resultados_todos(tp)]
    if not wr:
        return
    liga = [j for j in jogos if not j.get("awd")]
    ok = dif = trocado = 0
    for j, x, troca in _pares(liga, wr):
        pl = (x["gv"], x["gm"]) if troca else (x["gm"], x["gv"])
        trocado += troca
        if pl == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (matriz da Wikipédia "
                             + (f"com o mando trocado, {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" if troca else
                                f"{x['gm']}-{x['gv']}") + ")")
    r["conf"]["Wikipédia (matriz)"] = (ok, dif)
    if trocado:
        r["obs"].append(f"{trocado} jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF)")


def caixas_wiki(r: dict, tp: str, jogos: list[dict]) -> None:
    """As caixas de jogo da Wikipédia (2005 a 2007): autores dos gols (quando os de cada lado somam o placar), cartões e
    estádio; o placar e a data conferem."""
    # só 2005 a 2007 têm as caixas da liga inteira; nas outras, as caixas são da repescagem ou do classificatório
    cx = F.wiki_caixas(tp) if tp in ("2005", "2006", "2007") else []
    if not cx:
        return
    for x in cx:
        if not x["mandante"] or not x["visitante"]:
            raise SystemExit(f"clube sem regra nas caixas da Wikipédia: {x['team1']!r} x {x['team2']!r} ({tp})")
    idx = casar(jogos, cx)
    # a caixa com o mando trocado e o placar trocado (2005: três jogos em que a RSSSF põe o mesmo clube na frente nos dois
    # jogos do par e a caixa, não): fica o mando da caixa, que alterna o par (os jogos eram em sede fixa por rodada)
    usados = {id(x) for x in idx.values()}
    resto = casar([j for j in jogos if id(j) not in idx], [x for x in cx if id(x) not in usados], mando=False)
    for j in jogos:
        x = resto.get(id(j))
        if x and (x["mandante"], x["visitante"], x["gm"], x["gv"]) == (j["visitante"], j["mandante"], j["gv"], j["gm"]):
            j["obs"].append(f"mando da caixa de jogo da Wikipédia (a RSSSF dá {j['mandante']} {j['gm']}-{j['gv']} "
                            f"{j['visitante']}, com o mesmo clube na frente nos dois jogos do par)")
            j.update(mandante=x["mandante"], visitante=x["visitante"], gm=x["gm"], gv=x["gv"], nome_m=j["nome_v"],
                     nome_v=j["nome_m"])
            idx[id(j)] = x
            r["mando_caixa"] = r.get("mando_caixa", 0) + 1
    if r.get("mando_caixa"):
        r["obs"].append(f"{r['mando_caixa']} jogo(s) com o mando da caixa de jogo da Wikipédia (a RSSSF põe o mesmo clube na "
                        "frente nos dois jogos do par)")
    ok = dif = completos = 0
    for j in jogos:
        x = idx.get(id(j))
        if x is None:
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (caixa da Wikipédia "
                             f"{x['gm']}-{x['gv']})")
            continue
        ok += 1
        if x["data"] and j["data"] and x["data"] != j["data"]:
            j["obs"].append(f"a Wikipédia dá a data {x['data']}")
        if x["estadio"] and not j.get("estadio"):
            j["estadio"] = x["estadio"]
        lados = (j["mandante"], j["visitante"])
        if [sum(1 for g in x["gols"] if g["lado"] == k) for k in (0, 1)] == [j["gm"], j["gv"]] and j["gm"] + j["gv"]:
            j["gols"] = [{"clube": lados[g["lado"]], "jogador": g["jogador"], "minuto": g["minuto"],
                          "acrescimo": g["acrescimo"], "tipo": g["tipo"], "fonte": "Wikipédia"} for g in x["gols"]]
            completos += 1
        elif x["gols"]:
            j["gols_texto"] = "; ".join(f"{g['jogador']} {g['minuto'] or '?'}" + (" (contra)" if g["tipo"] == "contra" else
                                        " (pên.)" if g["tipo"] == "penalti" else "") + f" [{lados[g['lado']]}]"
                                        for g in x["gols"])
            j["obs"].append(f"autores incompletos na Wikipédia ({len(x['gols'])} de {j['gm'] + j['gv']} gols)")
        j["cartoes"] = [{"clube": lados[c["lado"]], "jogador": c["jogador"], "minuto": c["minuto"], "acrescimo": c["acrescimo"],
                         "cor": c["cor"], "fonte": "Wikipédia"} for c in x["cartoes"]]
    r["conf"]["Wikipédia (caixas)"] = (ok, dif)
    r["obs"].append(f"caixas de jogo da Wikipédia: {ok} jogos casados; autores dos gols completos em {completos}; os nomes "
                    "dos jogadores como o artigo os escreve (muitos em caracteres chineses)")


def placar_outro(r: dict) -> None:
    """A nota das diferenças de placar com o ogol, a matriz ou as caixas da Wikipédia que ficam com a RSSSF (quando os jogos
    da RSSSF fecham a tabela final dela)."""
    outros = [d for d in r["difs"] if not d.startswith("tabela") and "esperados" not in d and "top-4" not in d
              and "campeão" not in d]
    if outros and not any(d.startswith("tabela,") for d in r["difs"]):
        r["obs"].append(f"{len(outros)} placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos "
                        "jogos fecham a tabela final dela" + (" (igual à da Wikipédia)" if r["conf"].get("Wikipédia (tabela)")
                                                              and not r["conf"]["Wikipédia (tabela)"][1] else ""))


def mando_repetido(r: dict, jogos: list[dict]) -> None:
    """Os pares em que a RSSSF põe o mesmo clube na frente em mais jogos que a metade (os dois jogos de um par de dois
    turnos, ou os três de um par de três): a ordem é a da lista da RSSSF (e do ogol), que nas temporadas antigas era a de
    jogos em sede fixa por rodada; fica como está, com a nota."""
    por = defaultdict(Counter)
    for j in jogos:
        por[frozenset((j["mandante"], j["visitante"]))][j["mandante"]] += 1
    n = sum(1 for c in por.values() if max(c.values()) > (sum(c.values()) + 1) // 2)
    if n:
        r["obs"].append(f"em {n} dos {len(por)} pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando "
                        "é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)")


def _so_lista(tp: str, of: dict, r: dict, n: int = 4) -> list[dict]:
    nomes = ("campeao", "vice", "terceiro", "quarto")[:n]
    return [{"posicao": k, "clube": of[c], "jogos": None, "vitorias": None, "empates": None, "derrotas": None,
             "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
             "situacao": "campeao" if k == 1 else "", "fonte": "RSSSF (lista de campeões, os quatro primeiros)",
             "observacao": ""} for k, c in enumerate(nomes, 1)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    if tp in SO_TOP4:
        r["clf"] = _so_lista(tp, of, r)
        r["fonte_tabela"] = "lista"
        r["formato"] = "pontos corridos (só os quatro primeiros, sem a tabela)"
        r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
        return r
    if tp in PARTICIPANTES:
        ps = F.participantes(tp)
        top = [x["clube"] for x in ps if x["pos"]]
        if top != [of["campeao"], of["vice"], of["terceiro"], of["quarto"]]:
            r["difs"].append(f"os quatro primeiros da página ({top}) não são os da lista")
        r["clf"] = _so_lista(tp, of, r)
        r["nomes_fonte"] = [(x["clube"], x["nome"]) for x in ps]
        for k, x in enumerate([x for x in ps if not x["pos"]], 5):
            caiu, nota_reb = rebaixamento(tp, x["clube"], bool(x["rebaixado"]))   # (a nota de prova: TPE1-002)
            r["clf"].append({"posicao": k, "clube": x["clube"], "jogos": None, "vitorias": None, "empates": None,
                             "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                             "situacao": "rebaixado" if caiu else "",
                             "fonte": f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: \"Other participants\")",
                             "observacao": "; ".join(["outro participante, sem a ordem (a RSSSF só tem a lista)"] + nota_reb)})
        r["n"] = len(r["clf"])
        r["fonte_tabela"] = "RSSSF (participantes)"
        r["formato"] = f"pontos corridos, {r['n']} clubes (só os quatro primeiros e a lista dos outros, sem números)"
        r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
        return r
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    r["n"] = len(tab)
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    fid = F.ler_rsssf.ARQUIVO[tp][:-5]
    r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                 "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                 "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {x['secao'][:40]})"} for x in tab]
    # tabela da RSSSF x tabela da Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    n_wiki = 0
    for x in tab:
        w = wt.get(x["clube"])
        if w:
            n_wiki += 1
            if (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if wt:
        r["conf"]["Wikipédia (tabela)"] = (n_wiki - sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x")),
                                           sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x")))
    if tp in TABELA_SO_PUBLICADA:
        r["clf"] = _so_lista(tp, of, r)
        resto = [x for x in tab if x["clube"] not in {c["clube"] for c in r["clf"]}]
        desc = [x for x in resto if x["pos"] == 1]
        for k, x in enumerate([x for x in resto if x not in desc] + desc, 5):
            caiu, nota_reb = rebaixamento(tp, x["clube"], bool(re.search(r"(?i)relegat", x["obs_bruta"])))   # (TPE1-002)
            r["clf"].append({"posicao": k, "clube": x["clube"], "jogos": None, "vitorias": None, "empates": None,
                             "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                             "situacao": "rebaixado" if caiu else "",
                             "fonte": "RSSSF (a ordem da tabela, sem o Ta Tung; números em tabelas_publicadas)",
                             "observacao": "; ".join([("desclassificado (1º na tabela da RSSSF: \"it would seem Ta Tung "
                                                       "were later disqualified\")") if x in desc else
                                                      "a ordem da tabela da RSSSF"] + nota_reb)})
        r["formato"] = f"pontos corridos, {r['n']} clubes (só a tabela, que fica em tabelas_publicadas; o 1º foi desclassificado)"
        r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
        return r
    if all(x["jogos"] is not None for x in tab) and tab:
        r["esperados"] = r["esperados_total"] = sum(x["jogos"] for x in tab) // 2
    jogos = F.rsssf_jogos(tp)
    for j in jogos:
        c = DATA_CORRIGE.get((tp, j["mandante"], j["visitante"]))
        if c:
            j["obs"].append(f"data corrigida (a RSSSF dá {j['data']}): {c[1]}")
            j["data"] = c[0]
    r["jogos"] = jogos
    if jogos:
        r["fonte_jogos"] = "RSSSF"
        conferir_tabela(r, "", tab, jogos, pv)
        if r["esperados"] and len(jogos) != r["esperados"]:
            r["difs"].append(f"{len(jogos)} jogos para {r['esperados']} esperados")
        conferir_ogol(r, tp, jogos)
        conferir_tm(r, tp, jogos)
        conferir_matriz(r, tp, jogos)
        caixas_wiki(r, tp, jogos)
    mando_repetido(r, jogos)
    placar_outro(r)
    r["clf"] = classificacao(tp, of, tab, r)
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    r["formato"] = f"pontos corridos, {r['n']} clubes" + ("" if jogos else " (sem jogos: só a tabela final)")
    return r


def classificacao(tp: str, of: dict, tab: list, r: dict) -> list[dict]:
    camp = of["campeao"]
    top = [x["clube"] for x in tab[:4]]
    if len(tab) >= 4 and top != [of["campeao"], of["vice"], of["terceiro"], of["quarto"]]:
        r["difs"].append(f"o top-4 da lista ({of['campeao']}, {of['vice']}, {of['terceiro']}, {of['quarto']}) não é o da "
                         f"tabela ({', '.join(top)})")
    ordem = sorted(tab, key=lambda x: 0 if x["clube"] == camp else 1)
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if r["pv"] and x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)\brelegated\b", x["obs_bruta"]) and not re.search(r"(?i)playoff", x["obs_bruta"])
        caiu, nota_reb = rebaixamento(tp, x["clube"], bool(caiu))
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (tabela final)", "observacao": "; ".join(nota_reb)})
    return clf


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    if tp <= "2005":
        return f"National Football League {tp}"
    if tp <= "2008":
        return f"Fubon Enterprise Football League {tp}"
    if tp == "2009":
        return "Intercity Football League 2009"
    if tp <= "2013":
        return f"City A-League {tp}"
    if tp <= "2015/16":
        return f"National Urban League {tp}"
    return f"Taiwan Football Premier League {tp}"


def romanizado(nome: str) -> tuple[str, str]:
    """O nome em letras latinas e os caracteres chineses que ele tinha na fonte ("" se não tinha): "陳啟峰" -> ("Chen
    Chi-feng", "陳啟峰") por explicacoes.ROMANIZA; "Huang Tzu-jung (黃子榮)" -> ("Huang Tzu-jung", "黃子榮")."""
    m = re.fullmatch(r"(.*?\S)\s*\(([一-鿿]+)\)", nome)
    if m:
        return m.group(1), m.group(2)
    if re.search(r"[一-鿿]", nome):
        if nome not in ROMANIZA:
            raise SystemExit(f"nome em caracteres chineses sem romanização: {nome!r} (explicacoes.ROMANIZA)")
        return ROMANIZA[nome], nome
    return nome, ""


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) if o["temporada"] not in parte2.FASES else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        r["obs"] += [f"ogol: {c['motivo']}" for (t, _), c in OGOL_CORRIGE.items() if t == r["tp"]]
    ed_l, fa_l, pa_l, go_l, ca_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        sumulas_tm(r, tp, r["jogos"])
        ini, fim = anos(tp)
        usados.add(of["campeao"])
        for k, nm in zip(("campeao", "vice", "terceiro", "quarto"), of["nomes"]):
            nomes_fonte[of[k]]["rsssf"].add((nm, ini))
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"], "vice": of["vice"], "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, gols fora, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        F.datas_finais(r["jogos"])   # D-259 e D-246 (a data de antes fica em data_ordem: os ids não mudam)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            chars = []   # os nomes em caracteres chineses da fonte, romanizados (TPE1-003)
            for x in list(j["gols"]) + list(j.get("cartoes") or []):
                nome, hz = romanizado(x["jogador"])
                if hz:
                    chars.append(f"{nome} = {hz}")
                    x["jogador"] = nome
                x["jogador"] = GRAFIA_AUTOR.get((tp, x["clube"], x["jogador"]), x["jogador"])   # D-313
            if chars:
                obs.append("nomes em caracteres chineses na Wikipédia, romanizados em Wade-Giles: "
                           + ", ".join(dict.fromkeys(chars)))
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: \"{j['obs_fonte']}\")" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": j.get("estadio"), "cidade": j.get("cidade") or "",
                         "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for c in j.get("cartoes", []):
                ca_l.append(dict(c, partida_id=pid))
        for c, nm in r.get("nomes_fonte", []):
            nomes_fonte[c]["rsssf"].add((nm, ini))
        for c in r["clf"]:
            if c["clube"] in SUB23 and not c["observacao"]:
                c["observacao"] = SUB23[c["clube"]]
            for de, ate, cidade, prova in CIDADE_EPOCA.get(c["clube"], []):   # D-29 a 1
                if de <= ini <= ate:
                    c["observacao"] = "; ".join(x for x in (c["observacao"], f"cidade do clube nesta temporada: {cidade} "
                                                                             f"({prova})") if x)
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        for j in jogos:
            if j["fonte"] == "RSSSF":
                for nm, c in ((j.get("nome_m"), j["mandante"]), (j.get("nome_v"), j["visitante"])):
                    if nm:
                        nomes_fonte[c]["rsssf"].add((nm, ini))
        if gols_ed and autores_ed >= 0.95 * gols_ed and tp in ARTILHEIRO_CONFERE:   # D-75: só com a segunda fonte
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
        n_liga = r.get("n_conf", len(jogos))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if jogos else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") or d.startswith("tabela ") and "RSSSF x" not in d
                                                     for d in r["difs"]) else 0,
                     "gols": gols_ed, "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes do ogol e da Wikipédia de cada clube
    for r in res:
        tp = r["tp"]
        ini = anos(tp)[0]
        for o in F._ogol_bruto(tp):
            for nm in (o["mandante"], o["visitante"]):
                c = OGOL_CORRIGE.get((tp, nm), {}).get("clube") or clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm, ini))
        for x in F.wiki_tabela(tp):
            nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "tpe-1", "nome": "Campeonato Taiwanês", "nome_curto": "Taiwanês", "tipo": "liga", "nivel": 1,
        "pais": "TPE", "pais_nome": "Taipé Chinesa", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Taiwanês",
        "menu_painel": "Taipé Chinesa · 1ª divisão", "do_painel": "do Campeonato Taiwanês", "o_painel": "o Campeonato Taiwanês",
        "observacao": "1ª divisão de Taipé Chinesa (Taiwan) desde 1983: National Football League (1983-2005), Fubon "
                      "Enterprise Football League (2006-2008), Intercity Football League / City A-League / National Urban "
                      "League (2009-2015/16) e Taiwan Football Premier League (2017 em diante); de 1983 a 2004 só os quatro "
                      "primeiros, a lista dos participantes ou a tabela final"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "TPE", "nome": "Taipé Chinesa", "confederacao": "AFC"}])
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
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(ca_l)} cartões, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:3])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
