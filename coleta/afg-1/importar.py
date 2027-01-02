"""Monta o pacote do Campeonato Afegão (afg-1) em data/coleta/afg-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 37 edições), pela lista de campeões da RSSSF
  (campeoes.py):
  - a liga de Cabul ("Kabul City League", a 1ª divisão de fato até 2011): os 22 anos com campeão conhecido de 1946 a
    2011. Só o campeão em 18 (1946 a 1955, 1983, 1995, 1997/98, 2003 a 2005, 2009 e 2011); só o pódio em 1984
    (PODIO); o campeão e 1 jogo em 2006; a tabela final sem os jogos em 2007 (a Kabul Premier League, 12 clubes); o
    campeão e 2 jogos em 2010;
  - a Afghan Premier League (2012 a 2020): as 8 franquias regionais em dois grupos de 4 (turno único) e o mata-mata
    (semifinais em jogo único em 2012 e de 2018 a 2020, em ida e volta de 2013 a 2017; disputa do 3º lugar até 2017;
    final), todos os jogos no estádio da federação, em Cabul;
  - a Afghanistan Champions League (2021 em diante): turno único (2022 a 2025) ou dois turnos (2026); 2021 só com os
    participantes, o campeão, o vice (Wikipédia) e 5 placares; 2023 não houve.
- Jogos: da RSSSF (com a data); os anulados ficam fora (2013: Shaheen 3-1 Oqaban, jogado de novo; 2024/25: os 9 do MGM
  Khadim, excluído depois da 9ª rodada). O ogol confere de 2012 a 2020 e 2022; as caixas de jogo da Wikipédia conferem
  os placares e dão os autores dos gols quando têm todos (2012, 2014, 2015, 2020 e 2024).
- Classificação: a tabela final da RSSSF (2007 e a ACL); na APL, o mata-mata (campeão e vice pela final, 3º e 4º pela
  disputa do 3º lugar ou, sem ela, pela campanha toda, a fase de grupos e a semifinal: D-295, 02/01/2027) e depois os eliminados na fase de grupos (os 3ºs e os 4ºs,
  juntos, pelos pontos, saldo e gols pró da fase; D-263, 30/12/2026: antes os 3ºs e depois os 4ºs), com os números da
  fase de grupos.
- Regras comuns (30/12/2026): D-246 (o dia com "?" da RSSSF fica, com "data incerta (a página: 25/03?)"; 2021). Sem
  caso de D-228, D-258 e D-259 no trecho da liga.
- Recado da revisão de 02/01/2027: os rebaixados de 2021 sem posição (explicacoes.REBAIXADO_FORA, AFG1-001); as grafias
  do mesmo autor no mesmo clube e temporada juntas (explicacoes.NOME_JOGADOR); os semifinalistas sem disputa do 3º pela
  campanha toda (D-295; a ordem de 2018 a 2020 não muda).

Uso: python coleta/afg-1/importar.py [temporada ...]   (ex.: 2013 2024/25)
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
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_afg import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, CONSERTA_TEXTO, JOGO_CORRIGE, NOME_JOGADOR, REBAIXADO, REBAIXADO_FORA,  # noqa: E402
                         SEM_ARTILHEIRO, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "afg-1"
PACOTE = DADOS / "pacote"
FASE_APL = {"Group Stage": "Primeira fase", "Semifinals": "Semifinais", "Third Place Match": "Disputa do 3º lugar",
            "Final": "Final"}
ORDEM_FASE = {"Liga": 0, "Primeira fase": 0, "Semifinais": 1, "Disputa do 3º lugar": 2, "Final": 3}
# 1984: os 3 primeiros ("Placings", afgh84.html); 13 clubes
PODIO = {"1984": [("National Guard", "campeão (\"[champions]\")"), ("Shiwa", ""), ("Pas", "")]}
N_CLUBES = {"1984": 13, "2021": 12}
# as edições da liga de Cabul com alguma coisa além do campeão
CABUL_JOGOS = {"2006", "2010"}
CABUL_TABELA = {"2007"}
TEXTO_TEMPORADA = {
    "1946": "a liga da cidade de Cabul (\"Kabul City League\", 12 clubes), criada em 1946, a primeira liga de clubes do "
            "país; só o campeão (lista da RSSSF, de fonte secundária: [Grü 07])",
    "1955": "só o campeão; de 1956 a 1982 não há campeão conhecido (\"temporarily no championship played but resumed in "
            "1970/71\", RSSSF) e não há edição",
    "1983": "só o campeão (lista da RSSSF)",
    "1984": "\"1984 Championship\", no estádio nacional, de 27 de maio ao fim de junho, com 13 clubes (\"a mixture of state "
            "organizations and 'free' clubs\"); a RSSSF só tem os 3 primeiros (fonte: Kabul New Times); de 1985 a 1994 "
            "não há campeão conhecido e não há edição",
    "1995": "só o campeão (\"Champions 1995: Karlappan\", RSSSF); 1996 não tem campeão conhecido e não tem edição",
    "1997/98": "só o campeão: o Maiwand CSC (\"1376 (1997/98) Maiwand CSC won Kabul City League\", RSSSF, dos dados do "
               "próprio clube)",
    "2003": "só o campeão: o \"Red Crescent Society\" da RSSSF é o Seramiasht (o clube do Crescente Vermelho afegão; "
            "\"In 2003, the team won the Kabul A Division Football League\", Wikipédia)",
    "2004": "só o campeão (lista da RSSSF; o artigo do Ordu na Wikipédia conta os títulos de 2004, 2005 e 2006)",
    "2005": "só o campeão; a página da RSSSF de 2005 só tem o \"Kabul Tournament\", um torneio de seleção (\"trials for "
            "picking a new Kabul football team\"), que não entra",
    "2006": "a \"Kabul League\" em dois grupos; a RSSSF só tem um jogo do grupo B e o topo dos grupos em 25 de junho (grupo "
            "A: Urdo, Sanayi, Shoa; grupo B: Kabul Bank, Maiwand, Solh) e o campeão (\"Champions: Ordu (presumably "
            "identical to Urdo)\")",
    "2007": "a Kabul Premier League, criada pela federação com os 12 melhores clubes da A-Division de Cabul; início em 7 "
            "de junho, todos os jogos no Ghazi Stadium; a RSSSF tem a tabela final (fonte: AFF), sem os jogos; ela anota "
            "\"2 more losses than wins; apparently one match awarded against both clubs\" (47 vitórias e 49 derrotas); "
            "2008 não foi disputada e não tem edição",
    "2009": "só o campeão; a RSSSF só tem o topo da tabela em 8 de julho (Kabul Bank FC: 5 jogos, 5 vitórias, 15 pontos)",
    "2010": "o Kabul \"A\" League; a RSSSF só tem 2 jogos do campeão (rodadas 1 e 2); a lista de campeões dá \"Feruzi FC "
            "[formerly Kabul Bank FC]\"",
    "2011": "só o campeão; a página da RSSSF de 2011 não tem a liga de Cabul (só o Inter-zone Soccer Trophy e torneios "
            "regionais); de 2012 em diante a liga de Cabul é regional e fica fora (a 1ª divisão é a Afghan Premier League)",
    "2012": "primeira Afghan Premier League (\"Roshan Afghan Premier League\"), com as 8 franquias regionais criadas para "
            "ela (os jogadores escolhidos num programa de televisão, \"Maidan-e-Sabz\"); todos os jogos no estádio da "
            "federação, em Cabul",
    "2013": "o Shaheen Asmayee 3-1 Oqaban Hindukush de 23/08 foi anulado (\"annulled as both clubs fielded ineligible "
            "players\") e jogado de novo em 23/09 (1-1): fica só o jogo de novo",
    "2016": "grupo A: De Maiwand Atalan, Shaheen Asmayee e Toofan Harirod com 6 pontos; \"De Maiwand Atalan second thanks to "
            "head-to-head tie-breaker\" (RSSSF)",
    "2020": "a última Afghan Premier League (\"discontinued after 2020\", RSSSF)",
    "2021": "primeira Afghanistan Champions League, de 23 de março a 20 de agosto, em Cabul, Balkh e Herat, com 12 clubes de "
            "6 zonas (Atalan Club, Jabal Siraj, Jawanan, Istiqlal, Sorkh Poshan, Esmat Laghmani, Abu Muslim, Mawj Sahel, "
            "Aino Mina, Khadim FC, Wahidy, Khurasan FC); a RSSSF só tem 8 jogos (5 com placar) e o campeão (Sorkh Poshan, "
            "\"aka Red Army\"); o vice (Istiqlal) é o da lista da Wikipédia; rebaixados: Jabal Siraj e Jawanan "
            "(Laghman); a classificação só tem o campeão e o vice",
    "2022": "o Esmat Laghmani de 2021 joga como Maiwand FC (\"apparently renamed\", RSSSF)",
    "2024/25": "de 6 de dezembro de 2024 a 7 de janeiro de 2025; o MGM Khadim foi excluído depois da 9ª rodada (\"failing "
               "to show for their match in round 10\") e todos os seus resultados foram anulados (RSSSF: \"all their "
               "results were annulled\"): os 9 jogos dele ficam fora e a tabela tem 11 clubes com 10 jogos cada; o "
               "Khadim tinha 9 jogos, 0-4-5, 8-20, 4 pontos; a Wikipédia conta que o Attack Energy acusou o Abu Muslim de "
               "combinar o 8-0 contra o Adalat (os dois clubes do mesmo dono), a federação manteve o título e o Attack "
               "Energy se dissolveu em janeiro de 2025",
    "2025": "todos os jogos em Cabul, de 22 de novembro a 18 de dezembro de 2025 (a \"2025–26\" da Wikipédia); \"Arman FC "
            "were admitted for unknown reasons, whereas three clubs which had qualified to enter did not: Attack Energy "
            "FC (Herat), Mawj Sahel (Takhar) and promoted side Piruzi (Kunduz)\" (RSSSF)",
    "2026": "dois turnos, de 10 de setembro a 16 de novembro, no estádio da federação, em Cabul; o Sarrafan joga como "
            "Toofan Herat (\"Sarrafan were renamed Toofan Herat\", RSSSF)",
}


def tabela(jogos: list[dict], pv: int = 3) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0,
                             "pontos": 0})
    for j in jogos:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def _dist(a: str | None, b: str | None) -> int:
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days) if a and b else 999


def casar(a: list[dict], b: list[dict], virado: bool = False, limite: int = 40) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até `limite`
    dias); cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    pares = sorted(((_dist(j["data"], x["data"]), k, i, j, x) for k, j in enumerate(a)
                    for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))), key=lambda t: t[:3])
    saida, usados = {}, set()
    for d, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= limite or d == 999):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, jogos: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte."""
    idx = casar(jogos, og, limite=7)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    vir = casar([j for j in jogos if id(j) not in idx], resto, virado=True, limite=7)
    ok = dif = datas = trocado = 0
    for j in jogos:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]):
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            continue
        if x is None:
            continue
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if x["data"] != j["data"]:
            datas += 1
            if j["data"]:
                j["obs"].append(f"o ogol dá a data {x['data']}")
        j["hora"] = j.get("hora") or x.get("hora")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(jogos) - len(idx) - len(vir), "jogos_ogol": len(og)}


def caixas_wiki(r: dict, jogos: list[dict]) -> None:
    """As caixas de jogo da Wikipédia: o placar de cada jogo (casado pelo par de clubes, nos dois mandos, e pela data
    mais perto, até 3 dias) e os autores dos gols quando a caixa tem todos e o placar é o mesmo."""
    tp = r["tp"]
    cx = wiki.caixas(tp)
    if not cx:
        return
    trocar = lambda x: dict(x, mandante=x["visitante"], visitante=x["mandante"], gm=x["gv"], gv=x["gm"],
                            gols1=x["gols2"], gols2=x["gols1"], trocada=True)
    idx = casar(jogos, cx, limite=3)
    resto = [x for x in cx if id(x) not in {id(y) for y in idx.values()}]
    for j, x in casar([j for j in jogos if id(j) not in idx], resto, virado=True, limite=3).items():
        idx[j] = trocar(x)
    iguais = dif = n_gols = n_jogos = 0
    for j in jogos:
        x = idx.get(id(j))
        if x is None:
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (caixa da Wikipédia "
                             f"{x['gm']}-{x['gv']})")
            j["obs"].append(f"a caixa de jogo da Wikipédia dá {x['gm']}-{x['gv']}")
            continue
        iguais += 1
        if x.get("trocada"):
            j["obs"].append("a caixa de jogo da Wikipédia dá o mando trocado")
        if x.get("hora"):   # a hora local da caixa vale sobre a do ogol (fontes.FUSO)
            if j.get("hora") and j["hora"] != x["hora"]:
                j["obs"].append(f"hora da caixa de jogo da Wikipédia (o ogol dá {j['hora']})")
            j["hora"] = x["hora"]
        if not j["gols"] and x["gols1"] is not None and x["gols2"] is not None and \
                (len(x["gols1"]), len(x["gols2"])) == (j["gm"], j["gv"]) and (j["gm"] or j["gv"]):
            j["gols"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia"}
                         for c, lado in ((j["mandante"], x["gols1"]), (j["visitante"], x["gols2"]))
                         for nome, mi, ac, tipo in lado]
            for g in j["gols"]:   # "92" vira 90 + 2 (sem prorrogação)
                if g["acrescimo"] is None and g["minuto"] is not None and g["minuto"] > 90 and not j["prorrogacao"]:
                    g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
            n_gols += len(j["gols"])
            n_jogos += 1
    r["conf"]["caixas da Wikipédia"] = (iguais, dif)
    if n_gols:
        r["obs"].append(f"autores dos gols de {n_jogos} jogo(s) pelas caixas de jogo da Wikipédia ({n_gols} gols)")


def autores_rsssf(j: dict) -> list[dict]:
    """Os autores da linha de baixo do jogo na RSSSF (finais de 2018 e 2020: um gol só)."""
    lados = ler_rsssf.autores(j["autores"])
    if len(lados) == 1:   # sem ";": todos do lado que fez gol
        lados = [lados[0], []] if j["gm"] and not j["gv"] else [[], lados[0]] if j["gv"] and not j["gm"] else []
    if len(lados) != 2 or (len(lados[0]), len(lados[1])) != (j["gm"], j["gv"]):
        return []
    gols = []
    for i, lado in enumerate(lados):
        for nome, mi, tipo in lado:
            ac = None
            if mi is not None and mi > 90 and not j["prorrogacao"]:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[i], "jogador": nome, "minuto": mi, "acrescimo": ac,
                         "tipo": tipo, "fonte": "RSSSF"})
    return gols


def corrigir(r: dict, jogos: list[dict]) -> None:
    for j in jogos:   # correções com prova (explicacoes.JOGO_CORRIGE)
        c = JOGO_CORRIGE.get((r["tp"], j["data"], j["mandante"], j["visitante"]))
        if c:
            j.update({k: v for k, v in c.items() if k in ("gm", "gv", "mandante", "visitante")})
            j["obs"].append("corrigido: " + c["motivo"])


def _novo_r(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "pv": 3, "esperados": None, "formato": "", "n": None, "vice": of.get("vice")}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if of.get("nota"):
        r["obs"].append(of["nota"])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    return r


def _linha(x: dict, pos: int, sit: str, fonte: str, obs: str = "", pv: int = 3) -> dict:
    ajuste = ""
    if x.get("v") is not None and x["pontos"] != pv * x["v"] + x["e"]:
        ajuste = x["pontos"] - (pv * x["v"] + x["e"])
    return {"posicao": pos, "clube": x["clube"], "jogos": x.get("jogos"), "vitorias": x.get("v"), "empates": x.get("e"),
            "derrotas": x.get("d"), "gols_pro": x.get("gp"), "gols_contra": x.get("gc"), "pontos": x.get("pontos"),
            "ajuste_pontos": ajuste, "situacao": sit, "fonte": fonte, "observacao": obs}


def _pub(x: dict, fase: str, grupo: str, fonte: str) -> dict:
    return {"fase": fase, "grupo": grupo, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte}


def conferir_tabela(r: dict, tab: list[dict], jogos: list[dict], rotulo: str = "") -> None:
    """A tabela calculada dos jogos x a da RSSSF."""
    calc = tabela(jogos)
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela{', ' + rotulo if rotulo else ''}, {x['clube']}: RSSSF {pub}, jogos "
                             f"{ {k: cc.get(k) for k in pub} }")


def conferir_wiki_tabelas(r: dict, tabs: list[list[dict]]) -> None:
    """As tabelas da RSSSF x as da Wikipédia (a de mesmos clubes); o clube sem jogos na Wikipédia (o Khadim excluído em
    2024/25) não conta."""
    wts = [[x for x in t if x["jogos"]] for t in wiki.tabelas(r["tp"])]
    iguais = difs = 0
    for t in tabs:
        cl = {x["clube"] for x in t}
        w = next((w for w in wts if {x["clube"] for x in w} == cl), None)
        if not w:
            continue
        wd = {x["clube"]: x for x in w}
        for x in t:
            y = wd[x["clube"]]
            a, b = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]), (y["jogos"], y["v"], y["e"], y["d"], y["gp"], y["gc"])
            if a != b:
                difs += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {a} x {b}")
            else:
                iguais += 1
    if iguais or difs:
        r["conf"]["tabela da Wikipédia"] = (iguais, difs)


def empates_na_tabela(r: dict, tab: list[dict], rotulo: str = "") -> None:
    """Os clubes com os mesmos pontos, com a nota do desempate da RSSSF ("[3-1]", o confronto direto, em 2025; "[2 1 0 1
    3-3 3]", a mini-tabela do confronto direto, em 2026). Em 2024/25 os colchetes são os resultados anulados contra o
    MGM Khadim ("annulled results against MGM Khadim between square brackets") e não contam."""
    for a, b in zip(tab, tab[1:]):
        if a["pontos"] != b["pontos"]:
            continue
        notas = [re.findall(r"\[(\d+-\d+|\d+ \d+ \d+ \d+ \d+-\d+ \d+)\]", x["obs"]) for x in (a, b)]
        if r["tp"] == "2024/25":
            notas = [[], []]
        txt = f"{a['clube']} à frente de {b['clube']} com " + ("1 ponto cada" if a["pontos"] == 1 else
                                                              f"os mesmos {a['pontos']} pontos")
        saldo = a["gp"] - a["gc"] != b["gp"] - b["gc"]
        if notas[0] and notas[1] and notas[0][0] == notas[1][0]:
            txt += (f" (o confronto direto empatado, RSSSF: \"[{notas[0][0]}]\" para os dois"
                    + (", e à frente pelo saldo de gols)" if saldo else ")"))
        elif notas[0] and notas[1]:
            txt += f" (pelo confronto direto, RSSSF: \"[{notas[0][0]}]\" e \"[{notas[1][0]}]\")"
        elif saldo:
            txt += " (pelo saldo de gols)"
        elif a["gp"] != b["gp"]:
            txt += " (pelos gols pró)"
        r["obs"].append((rotulo + ": " if rotulo else "") + txt)


def edicao_cabul(of: dict) -> dict:
    tp = of["temporada"]
    r = _novo_r(of)
    r["pv"] = None
    if tp in PODIO:
        nomes = [(clube(n, tp), nota) for n, nota in PODIO[tp]]
        r["clf"] = [_linha({"clube": c, "pontos": None}, k, "campeao" if k == 1 else "vice" if k == 2 else "",
                           "RSSSF (afgh84: \"Placings\")", nota) for k, (c, nota) in enumerate(nomes, 1)]
        r["n"] = N_CLUBES.get(tp)
        r["vice"] = nomes[1][0]
        r["formato"] = f"pontos corridos, {r['n']} clubes (só os 3 primeiros)"
        return r
    if tp in CABUL_TABELA:
        tab = F.rsssf_tabelas(tp)[0]
        r["n"], r["pv"] = len(tab), 3
        r["pub"] = [_pub(x, "Liga", "", f"RSSSF (afgh07: {x['titulo']})") for x in tab]
        for k, x in enumerate(tab, 1):
            r["clf"].append(_linha(x, k, "campeao" if k == 1 else "vice" if k == 2 else "", "RSSSF (tabela final)"))
        r["vice"] = tab[1]["clube"]
        conferir_wiki_tabelas(r, [tab])
        r["fases"] = []   # sem jogos, sem fase (a tabela publicada leva o nome "Liga")
        r["formato"] = f"pontos corridos, {len(tab)} clubes, turno único (só a tabela final, sem os jogos)"
        return r
    if tp in CABUL_JOGOS:
        jogos = F.rsssf_jogos(tp)
        for j in jogos:
            if tp == "2006":
                j["fase"], j["grupo"] = "Primeira fase", "Grupo B"
        r["jogos"], r["fonte_jogos"] = jogos, "RSSSF"
        r["fases"] = [("Primeira fase", "grupos", "pontos_corridos", 2)] if tp == "2006" else \
            [("Liga", "liga", "pontos_corridos", "")]
        r["formato"] = "primeira fase em 2 grupos (só o campeão e 1 jogo)" if tp == "2006" else \
            "pontos corridos (só o campeão e 2 jogos)"
    else:
        r["formato"] = "pontos corridos (sem a tabela: só o campeão)"
    r["clf"] = [_linha({"clube": of["campeao"], "pontos": None}, 1, "campeao", "RSSSF (lista de campeões)")]
    return r


def edicao_apl(of: dict) -> dict:
    tp = of["temporada"]
    r = _novo_r(of)
    todos = F.rsssf_jogos(tp)
    jogos = [j for j in todos if not j["anulado"]]
    for j in jogos:
        j["fase"] = FASE_APL[j["secao"]]
        j["grupo"] = re.sub(r"(?i)^group ", "Grupo ", j["grupo"]) if j["fase"] == "Primeira fase" else ""
        if j["perna"]:
            j["obs"].append("jogo de ida" if j["perna"] == "first" else "jogo de volta")
        if j["autores"]:
            j["gols"] = autores_rsssf(j)
            if not j["gols"]:
                j["gols_texto"] = j["autores"].strip("[] ")
    corrigir(r, jogos)
    r["jogos"], r["fonte_jogos"] = jogos, "RSSSF"
    # as tabelas dos grupos; o grupo de cada jogo pelo grupo dos clubes (em 2012 a RSSSF lista as rodadas com os jogos dos
    # dois grupos juntos)
    tabs = F.rsssf_tabelas(tp)
    assert len(tabs) == 2, (tp, len(tabs))
    grupos = []
    grupo_de = {}
    for t in tabs:
        g = re.sub(r"(?i)^group ", "Grupo ", t[0]["grupo"])
        grupo_de.update({x["clube"]: g for x in t})
    for j in jogos:
        if j["fase"] == "Primeira fase":
            assert grupo_de[j["mandante"]] == grupo_de[j["visitante"]] and j["grupo"] in ("", grupo_de[j["mandante"]]), (tp, j)
            j["grupo"] = grupo_de[j["mandante"]]
    for t in tabs:
        g = grupo_de[t[0]["clube"]]
        grupos.append((g, t))
        r["pub"] += [_pub(x, "Primeira fase", g, f"RSSSF (afgh{tp}: {g.replace('Grupo', 'Group')}, {x['titulo']})")
                     for x in t]
        conferir_tabela(r, t, [j for j in jogos if j["fase"] == "Primeira fase" and j["grupo"] == g], g)
    conferir_wiki_tabelas(r, tabs)
    og = F.ogol(tp)
    if og:
        conferir_ogol(r, jogos, og)
    caixas_wiki(r, jogos)
    # classificação: o mata-mata, depois a fase de grupos
    linha = {x["clube"]: x for _, t in grupos for x in t}
    venc = lambda j: j["mandante"] if (j["gm"], j["pm"] or 0) > (j["gv"], j["pv"] or 0) else j["visitante"]
    perd = lambda j: j["visitante"] if venc(j) == j["mandante"] else j["mandante"]
    final = next(j for j in jogos if j["fase"] == "Final")
    assert venc(final) == of["campeao"] and perd(final) == of["vice"], (tp, final, of)
    semis = {c for j in jogos if j["fase"] == "Semifinais" for c in (j["mandante"], j["visitante"])}
    terc = next((j for j in jogos if j["fase"] == "Disputa do 3º lugar"), None)
    chave = lambda x: (-x["pontos"], -(x["gp"] - x["gc"]), -x["gp"])
    ordem = [(venc(final), "campeão (venceu a final)"), (perd(final), "vice (perdeu a final)")]
    if terc:
        ordem += [(venc(terc), "3º lugar (venceu a disputa do 3º lugar)"), (perd(terc), "4º lugar (perdeu a disputa do 3º lugar)")]
    else:
        # D-295 (02/01/2027): sem isento, a campanha toda (a fase de grupos e a semifinal; a decisão nos pênaltis conta
        # como empate), por jogo se o número de jogos difere; a ordem da fase de grupos só desempata
        def campanha(c):
            x = linha[c]
            n, pts, gp, gc = x["jogos"], x["pontos"], x["gp"], x["gc"]
            for j in jogos:
                if j["fase"] == "Semifinais" and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                    a, b = (j["gm"], j["gv"]) if c == j["mandante"] else (j["gv"], j["gm"])
                    n, gp, gc = n + 1, gp + a, gc + b
                    pts += 3 if a > b else 1 if a == b else 0
            return n, pts, gp, gc
        elim = sorted(semis - {venc(final), perd(final)}, key=lambda c: chave(linha[c]))
        cs = {c: campanha(c) for c in elim}
        pj = len({v[0] for v in cs.values()}) > 1
        semif = [linha[c] for c in sorted(elim, key=lambda c: tuple(-v / (cs[c][0] if pj else 1) for v in
                                                                       (cs[c][1], cs[c][2] - cs[c][3], cs[c][2])))]
        ordem += [(x["clube"], "semifinalista (sem disputa do 3º lugar: a ordem pela campanha toda, D-295)") for x in semif]
        r["obs"].append("sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase "
                        "de grupos e a semifinal; D-295: pontos, saldo, gols pró)")
    # os eliminados na fase de grupos (D-263, 30/12/2026; antes: os 3ºs e depois os 4ºs, a opção C recusada): pelos pontos
    # da fase de grupos, crus (os dois grupos têm 4 clubes; D-247 só para grupos de tamanhos diferentes), saldo e gols pró
    fora = [(x, pos_g) for _, t in grupos for pos_g, x in enumerate(t, 1) if pos_g >= 3]
    for x, pos_g in sorted(fora, key=lambda y: chave(y[0])):
        ordem.append((x["clube"], f"primeira fase, {pos_g}º no grupo"))
    assert [c for c, _ in ordem[:4]] and len(ordem) == 8, (tp, ordem)
    for k, (c, nota) in enumerate(ordem, 1):
        r["clf"].append(_linha(linha[c], k, "campeao" if k == 1 else "vice" if k == 2 else "",
                               "RSSSF (a ordem pelo mata-mata e pela fase alcançada; os números da fase de grupos)", nota))
    r["obs"].append("classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), "
                    "depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os "
                    "números são os da fase de grupos")
    for g, t in grupos:
        empates_na_tabela(r, [dict(x, obs=x["obs"]) for x in t], g)
    ida_volta = any(j["perna"] for j in jogos if j["fase"] == "Semifinais")
    r["fases"] = [("Primeira fase", "grupos", "pontos_corridos", 2),
                  ("Semifinais", "mata_mata", "ida_volta" if ida_volta else "jogo_unico", "")]
    if terc:
        r["fases"].append(("Disputa do 3º lugar", "mata_mata", "jogo_unico", ""))
    r["fases"].append(("Final", "mata_mata", "jogo_unico", ""))
    r["n"] = 8
    r["esperados"] = 12 + (4 if ida_volta else 2) + (1 if terc else 0) + 1
    anul = [j for j in todos if j["anulado"]]
    for j in anul:
        r["obs"].append(f"fora dos jogos (anulado): {j['data']} {clube(j['mandante'], tp)} {j['gm']}-{j['gv']} "
                        f"{clube(j['visitante'], tp)} (RSSSF: \"{j['obs_fonte'].strip('[] ')}\")")
    r["formato"] = ("primeira fase (2 grupos de 4, turno único), semifinais " + ("em ida e volta" if ida_volta else "em jogo único")
                    + (", disputa do 3º lugar" if terc else "") + ", final")
    return r


def edicao_acl(of: dict) -> dict:
    tp = of["temporada"]
    r = _novo_r(of)
    todos = F.rsssf_jogos(tp)
    jogos = [j for j in todos if not j["anulado"]]
    corrigir(r, jogos)
    r["jogos"], r["fonte_jogos"] = jogos, "RSSSF"
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    for x in F.rsssf_sem_placar(tp):
        r["obs"].append(f"sem placar na RSSSF, fora dos jogos: {x['mandante']} x {x['visitante']} ({x['data']})")
    anul = [j for j in todos if j["anulado"]]
    if anul:
        r["obs"].append(f"{len(anul)} jogos anulados fora dos jogos: " + "; ".join(
            f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" for j in anul))
    if tp == "2021":
        r["n"] = N_CLUBES[tp]
        r["clf"] = [_linha({"clube": of["campeao"], "pontos": None}, 1, "campeao", "RSSSF (\"Champions: Sorkh Poshan\")"),
                    _linha({"clube": of["vice"], "pontos": None}, 2, "vice", "Wikipédia (lista de campeões e vices)")]
        r["clf"] += [_linha({"clube": c, "pontos": None}, None, "rebaixado",   # código comum (e): sem posição
                            "RSSSF (rebaixado fora da classificação parcial)", nota) for c, nota in REBAIXADO_FORA[tp]]
        r["formato"] = "pontos corridos, 12 clubes (só o campeão, o vice e 5 jogos)"
        return r
    tabs = F.rsssf_tabelas(tp)
    assert len(tabs) == 1, (tp, len(tabs))
    tab = tabs[0]
    r["n"] = len(tab)
    r["esperados"] = sum(x["jogos"] for x in tab) // 2
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    r["pub"] = [_pub(x, "Liga", "", f"RSSSF ({fid}: {x['titulo']})") for x in tab]
    conferir_tabela(r, tab, jogos)
    conferir_wiki_tabelas(r, [tab])
    res = wiki.resultados(tp)
    if res:
        # a matriz de um turno só põe cada par numa casa só, nem sempre a do mandante: a casa invertida vale virada
        mapa = {(a, b): (gm, gv) for a, b, gm, gv in res}
        mapa.update({(b, a): (gv, gm) for a, b, gm, gv in res if (b, a) not in mapa})
        iguais = 0
        for j in jogos:
            w = mapa.get((j["mandante"], j["visitante"]))
            if w is None:
                continue
            if w == (j["gm"], j["gv"]):
                iguais += 1
            else:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (matriz da "
                                 f"Wikipédia {w[0]}-{w[1]})")
        r["conf"]["matriz da Wikipédia"] = (iguais, len(res))
    og = F.ogol(tp)
    if og:
        conferir_ogol(r, jogos, og)
    caixas_wiki(r, jogos)
    assert tab[0]["clube"] == of["campeao"], (tp, tab[0], of)
    r["vice"] = tab[1]["clube"]
    if of.get("vice_wiki") and clube(of["vice_wiki"], tp) != r["vice"]:
        r["obs"].append(f"a lista da Wikipédia dá o vice {of['vice_wiki']} (o 2º da tabela da RSSSF é o {r['vice']})")
    for k, x in enumerate(tab, 1):
        sit = "campeao" if k == 1 else "vice" if k == 2 else "rebaixado" if re.search(r"(?i)relegated", x["obs"]) else ""
        nota = []
        if "[N]" in x["obs"]:
            nota.append("novo na liga (RSSSF: \"[N]\")")
        if "[P]" in x["obs"]:
            nota.append("promovido (RSSSF: \"[P]\")")
        if "[C]" in x["obs"]:
            nota.append("campeão do ano anterior (RSSSF: \"[C]\")")
        r["clf"].append(_linha(x, k, sit, "RSSSF (tabela final)", "; ".join(nota)))
    empates_na_tabela(r, tab)
    r["formato"] = f"pontos corridos, {len(tab)} clubes, " + ("dois turnos" if tp == "2026" else "turno único")
    return r


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(of: dict) -> str:
    tp, liga = of["temporada"], of["liga"]
    if liga == "cabul":
        return f"Kabul Premier League {tp}" if tp in ("2007", "2009", "2010", "2011") else f"Kabul City League {tp}"
    if liga == "apl":
        return f"Afghan Premier League {tp}"
    return f"Afghanistan Champions League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    fazer = {"cabul": edicao_cabul, "apl": edicao_apl, "acl": edicao_acl}
    res = [fazer[o["liga"]](o) for o in lista() if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in SEM_ARTILHEIRO:   # D-75: sem duas fontes que se conferem
            r["obs"].append(f"sem artilheiro (não há duas fontes que se conferem, D-75): {SEM_ARTILHEIRO[r['tp']]}")
        for c in r["clf"]:   # a marca de rebaixado conferida com a página e a temporada seguinte (explicacoes.REBAIXADO)
            if (r["tp"], c["clube"]) in REBAIXADO:
                caiu, nota = REBAIXADO[(r["tp"], c["clube"])]
                c["situacao"] = "rebaixado" if caiu else ("" if c["situacao"] == "rebaixado" else c["situacao"])
                c["observacao"] = "; ".join(x for x in (c["observacao"], nota) if x)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], r["vice"]) if c}
        fontes_ed = "lista de campeões (RSSSF)"
        if tp == "2021":
            fontes_ed += "; vice: Wikipédia"
        if r["jogos"]:
            fontes_ed += f"; jogos: {r['fonte_jogos']}"
        if r["pub"]:
            fontes_ed += "; tabela: RSSSF"
        if tp in PODIO:
            fontes_ed += "; pódio: RSSSF"
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(of),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if (r["pub"] or r["jogos"]) and r["pv"] else "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": r["vice"] or "", "co_campeao": "",
                     "fontes": fontes_ed, "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        juntados: set = set()
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data"], "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": "", "estadio": None, "cidade": "Cabul"
                         if r["of"]["liga"] in ("apl", "cabul") or tp in ("2025", "2026") else "",
                         "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += j["gm"] + j["gv"]
            for g in j["gols"]:
                nome = NOME_JOGADOR.get((tp, g["clube"], g["jogador"]))   # código comum (d): a grafia única
                if nome:
                    juntados.add(f"{g['jogador']} = {nome} ({g['clube']})")
                go_l.append(dict(g, partida_id=pid, jogador=nome or g["jogador"]))
                autores_ed += 1
        if juntados:
            ed_l[-1]["observacao"] += ("; " if ed_l[-1]["observacao"] else "") + \
                "grafias do mesmo autor juntadas (mesmo clube e temporada): " + "; ".join(sorted(juntados))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        conferida = bool(r["pub"]) and bool(r["esperados"]) and len(jogos) >= (r["esperados"] or 0)
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
        # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos; ogol; Wikipédia: tabelas)
        if ler_rsssf.ARQUIVO.get(tp) and (r["jogos"] or r["pub"]):
            p = ler_rsssf.pagina(tp)
            for x in [y for t in p["tabelas"] for y in t] + p["jogos"] + p["sem_placar"]:
                for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                    c = clube(nm, tp)
                    if c:
                        nomes_fonte[c]["rsssf"].add((nm, ini))
        if tp in PODIO:
            for nm, _ in PODIO[tp]:
                nomes_fonte[clube(nm, tp)]["rsssf"].add((nm, ini))
        if r["of"]["liga"] == "cabul" and r["of"].get("texto"):
            nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s*\[[^\]]*\]", "", r["of"]["texto"]).strip(), ini))
        ed = F.OGOL_ID.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm in (o["mandante"], o["visitante"]):
                    c = F.OGOL_NOME.get((tp, nm)) or clube(nm, tp)
                    if c:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        for t in wiki.tabelas(tp):
            for x in t:
                if x["clube"]:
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
        "slug": "afg-1", "nome": "Campeonato Afegão", "nome_curto": "Afegão", "tipo": "liga", "nivel": 1,
        "pais": "AFG", "pais_nome": "Afeganistão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Afegão",
        "menu_painel": "Afeganistão · 1ª divisão", "do_painel": "do Campeonato Afegão", "o_painel": "o Campeonato Afegão",
        "observacao": "a liga da cidade de Cabul (1946 a 2011, a 1ª divisão de fato, só nos anos com campeão conhecido; "
                      "quase sempre só o campeão), a Afghan Premier League (2012 a 2020, as 8 franquias regionais, em "
                      "grupos e mata-mata) e a Afghanistan Champions League (2021 em diante; 2023 não houve)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "AFG", "nome": "Afeganistão", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante",
                          "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial",
                          "estadio", "cidade", "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas",
                                     "gols_pro", "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte",
                                     "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
              "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
