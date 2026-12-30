"""Monta o pacote da Philippines Football League (phi-1) em data/coleta/phi-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a PFL, de 2017 a 2025/26, as 8 edições da
  contagem "Number of Wins PFL (8; since 2017)" da RSSSF: 2017, 2018, 2019, 2020, 2022/23, 2024, 2024/25 e 2025/26).
  Ficam de fora a UFL (2009/10 a 2016, liga de Manila), a lista "nacional" antiga (1911 a 2014/15), a Philippine
  Premier League de 2019 (abandonada depois de dois jogos), 2021 (não houve), a Final Series de 2024/25 (outra
  competição) e a 2026/27 (em andamento). Campeão: a lista da RSSSF (campeoes.py); vice: a final em 2017 e a tabela nas
  outras. A temporada é a da lista ("2017", "2022/23").
- Formatos: tabela única (2018, 2019, 2020, 2022/23, 2024, 2024/25: edicao); fase regular e Final Series dos 4
  primeiros (2017: parte2.edicao); fase regular e segunda fase em dois grupos com os pontos acumulados (2025/26:
  parte2.edicao_acumulada).
- Jogos: da RSSSF (todos, com a data e a rodada); o ogol confere (o calendário do ogol tem 2018, parte de 2019, 2020,
  2024, 2024/25, 2025/26 e só o mata-mata de 2017; a edição de 2022/23 está vazia); a matriz de resultados da Wikipédia
  confere todas.
- Classificação: a tabela final da RSSSF, com o campeão em cima; 2017 pela Final Series e pela fase regular; 2025/26
  pelos dois grupos.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
  contra o ogol e contra a matriz da Wikipédia.
- Artilheiro: o da tabela "Top goalscorers" do artigo da temporada na Wikipédia (wiki.artilheiros; a RSSSF só tem os
  autores da final de 2017 e o artilheiro de 2024, o mesmo).

Uso: python coleta/phi-1/importar.py [temporada ...]   (ex.: 2017 2022/23)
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
from clubes_phi import CLUBES, PAISES, clube  # noqa: E402
from explicacoes import DIVERGENCIA, OGOL_CORRIGE, TABELA_RSSSF, TEXTO_TEMPORADA  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "phi-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
# punições de pontos da tabela, com o motivo (temporada, clube) -> motivo
PUNICAO = {
    ("2018", "Stallion Laguna"): "3 pontos a menos por não cumprir a decisão nº 010318DC03 do comitê disciplinar da Liga "
                                 "Futbol Inc. (aviso da PFL de 12/04/2018, na tabela da Wikipédia)",
    ("2018", "JPV Marikina"): "3 pontos a menos por não cumprir a decisão nº 010318DC02 do comitê disciplinar da Liga "
                              "Futbol Inc. (aviso da PFL de 31/07/2018, na tabela da Wikipédia)",
}
# os clubes que a RSSSF põe fora da classificação ("-."): (temporada, clube) -> o motivo
FORA_CLASSIFICACAO = {
    ("2022/23", "Azkals Development Team"): "fora da classificação (RSSSF: \"-.\"): o time de base da federação saiu da "
                                            "liga em 23/05/2023 e os 6 jogos que faltavam foram dados 0-3 contra ele",
    ("2022/23", "United City"): "fora da classificação (RSSSF: \"-.\"): desistiu na metade da temporada, antes da volta "
                                "em fevereiro de 2023; os 12 jogos que fez valem para os adversários",
}
# a observação da linha da classificação: (temporada, clube) -> texto
OBS_LINHA: dict = {}
# nota do artilheiro da Wikipédia: temporada -> texto (com o "; " na frente)
ARTILHEIRO_NOTA = {
    "2024": "; a RSSSF dá o mesmo (\"Topscorers: 23 J. Gayoso (Kaya-Iloilo)\")",
}
# a temporada sem artilheiro por falta da segunda fonte (D-75): temporada -> o porquê (procurado em 30/12/2026)
_SEM_2A = ("a RSSSF não tem a lista de artilheiros, o ogol não tem os autores e as súmulas do transfermarkt dessa "
           "temporada vêm sem os gols")
ARTILHEIRO_SEM = {
    "2017": "a Wikipédia dá Bienvenido Marañón (United City) com 22, sem dizer se soma a Final Series; " + _SEM_2A,
    "2018": "a Wikipédia dá Robert Lopez Mendy (Kaya-Iloilo) com 18; " + _SEM_2A,
    "2019": "a Wikipédia dá Jordan Mintah (Kaya-Iloilo) com 31; " + _SEM_2A,
}


def _sobrenome(nome: str) -> str:
    """O último nome, sem acento e em minúsculas, para conferir o artilheiro entre duas fontes ("Bienvenido Marañón")."""
    import unicodedata
    t = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return (re.findall(r"[a-z]+", t) or [""])[-1]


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
    """Tabela dos jogos (todas as fases que vierem)."""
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
    na outra fonte; no resto, o jogo do mesmo par mais perto da data (casar). Escreve r["conf"][nome] = (iguais,
    diferentes) e, quando há, r["conf"][nome + " (mando trocado)"]; as datas diferentes (mais de 1 dia) vão para
    r["datas_" + nome]."""
    if not outra:
        return
    usados: set = set()

    def perto(j, x) -> bool:
        return bool(j["data"] and x["data"]) and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= 3

    trocados, resto, ok = 0, [], 0
    # primeiro os jogos dados (o ogol dá o mesmo placar dado, ou o de campo): só tiram o jogo do ogol da conta
    for j in base:
        if j.get("awd"):
            x = next((x for x in outra if id(x) not in usados and (x["mandante"], x["visitante"]) == (j["mandante"], j["visitante"])
                      and perto(j, x)), None)
            if x is not None:
                usados.add(id(x))
    # o mesmo par, o mesmo mando e o mesmo placar perto da data; depois, em qualquer data (nas temporadas de quatro e cinco
    # turnos o mesmo par joga duas ou três vezes com o mesmo mando, e o ogol às vezes põe o jogo em outra data)
    iguais = {}
    for qualquer in (False, True):
        for j in base:
            if j.get("awd") or id(j) in iguais:
                continue
            x = next((x for x in outra if id(x) not in usados and (x["mandante"], x["visitante"]) == (j["mandante"], j["visitante"])
                      and (qualquer or perto(j, x)) and (x["gm"], x["gv"]) == (j["gm"], j["gv"])), None)
            if x is not None:
                usados.add(id(x))
                iguais[id(j)] = x
    for j in base:
        if j.get("awd"):
            continue
        x = iguais.get(id(j))
        if x is None:
            y = next((y for y in outra if id(y) not in usados and (y["mandante"], y["visitante"]) == (j["visitante"], j["mandante"])
                      and perto(j, y) and (y["gm"], y["gv"]) == (j["gv"], j["gm"])), None)
            if y is not None:
                usados.add(id(y))
                trocados += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (mando trocado no {nome}: "
                                 f"{y['mandante']} {y['gm']}-{y['gv']} {y['visitante']})")
                continue
            resto.append(j)
            continue
        ok += 1
        if x["data"] != j["data"] and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 1:
            r.setdefault("datas_" + nome, []).append(f"{j['mandante']} x {j['visitante']}: RSSSF {j['data']}, {nome} {x['data']}")
    sobra = [x for x in outra if id(x) not in usados]
    outro = casar(resto, sobra)
    dif = 0
    for j in resto:
        x = outro.get(id(j))
        if x:
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({nome} {x['gm']}-{x['gv']}, "
                                 f"{x['data']})")
    r["conf"][nome] = (ok, dif)
    if trocados:
        r["conf"][nome + " (mando trocado)"] = (trocados, 0)


def mando_ogol_wiki(r: dict, jogos: list[dict], og: list[dict], tp: str) -> None:
    """O mando do ogol e da matriz de resultados da Wikipédia quando as duas concordam contra a RSSSF: o ogol tem o
    jogo com o par e o placar invertidos perto da data (até 3 dias) e não tem o jogo como a RSSSF dá, e a matriz da
    Wikipédia tem o placar invertido no mando contrário e não tem o da RSSSF (2024/25: três pares, seis jogos; nos
    três, a RSSSF dá os dois jogos do par com o mando ao contrário das outras duas). O estádio da RSSSF fica (o jogo foi
    lá; "Cebu hosted both matches against Laguna")."""
    wr = F.wiki_resultados(tp)
    if not og or not wr:
        return
    perto = lambda j, x: bool(j["data"] and x["data"]) and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= 3
    virados = []
    for j in jogos:
        if j.get("awd") or j["fonte"] != "RSSSF":
            continue
        m, v, gm, gv = j["mandante"], j["visitante"], j["gm"], j["gv"]
        igual = any((x["mandante"], x["visitante"], x["gm"], x["gv"]) == (m, v, gm, gv) and perto(j, x) for x in og)
        invertido = any((x["mandante"], x["visitante"], x["gm"], x["gv"]) == (v, m, gv, gm) and perto(j, x) for x in og)
        if igual or not invertido:
            continue
        if (gv, gm) in wr.get((v, m), []) and (gm, gv) not in wr.get((m, v), []):
            virados.append(j)
    for j in virados:
        m, v, gm, gv = j["mandante"], j["visitante"], j["gm"], j["gv"]
        j.update(mandante=v, visitante=m, gm=gv, gv=gm)
        j["obs"].append(f"mando do ogol e da matriz de resultados da Wikipédia (a RSSSF dá {m} {gm}-{gv} {v})")
    if virados:
        r["obs"].append(f"{len(virados)} jogo(s) com o mando do ogol e da Wikipédia, que concordam contra a RSSSF: "
                        + "; ".join(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" for j in virados))


def conf_wiki(r: dict, jogos: list[dict], tp: str) -> None:
    """Os placares contra as matrizes de resultados da Wikipédia: o mesmo par com o mesmo placar em alguma matriz (as de
    quatro ou cinco turnos têm o mesmo par em duas ou três matrizes; cada placar vale uma vez)."""
    wr = {k: list(v) for k, v in F.wiki_resultados(tp).items()}
    if not wr:
        return
    ok = dif = 0
    pendentes = []
    for j in jogos:
        w = wr.get((j["mandante"], j["visitante"]))
        if not w:
            continue
        if (j["gm"], j["gv"]) in w:
            w.remove((j["gm"], j["gv"]))
            ok += 1
        elif not j.get("awd"):
            pendentes.append(j)
    for j in pendentes:
        w = wr.get((j["mandante"], j["visitante"]))
        if w:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia "
                             f"{' ou '.join(f'{a}-{b}' for a, b in w)})")
    r["conf"]["Wikipédia"] = (ok, dif)


def confere_tabela(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int) -> None:
    """A tabela calculada dos jogos contra a da RSSSF (jogos, vitórias, empates, derrotas e gols)."""
    calc = tabela(js, pv)
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def conf_tabela_wiki(r: dict, tab: list[dict], wt: list[dict]) -> None:
    w_de = {x["clube"]: x for x in wt}
    n = dif = 0
    for x in tab:
        w = w_de.get(x["clube"])
        if not w:
            continue
        n += 1
        if (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            dif += 1
            r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                             f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if n:
        r["conf"]["tabela da Wikipédia"] = (n - dif, dif)


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:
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


def autores_todos(jogos: list[dict]) -> None:
    for j in jogos:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "#")]
    p = F.ler_rsssf.pagina(tp)
    blocos = F.rsssf_tabelas(tp, p)
    tab = blocos[-1] if blocos else []
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or 3
    r["pv"] = pv
    liga = F.rsssf_jogos(tp, p)
    r["esperados"] = r["esperados_total"] = sum(x["jogos"] for x in tab) // 2
    if len(liga) != r["esperados"]:
        r["difs"].append(f"{len(liga)} jogos para {r['esperados']} esperados")
    mando_ogol_wiki(r, liga, F.ogol(tp), tp)
    conferir(liga, F.ogol(tp), "ogol", r)
    conferir(liga, F.transfermarkt(tp), "transfermarkt", r)   # a terceira fonte (pendências de 30/12/2026)
    if not F.ogol(tp):
        r["obs"].append("o ogol não tem os jogos da temporada (a edição dele está vazia)")
    conf_wiki(r, liga, tp)
    autores_todos(liga)
    confere_tabela(r, "Liga", tab, liga, pv)
    conf_tabela_wiki(r, tab, F.wiki_tabela(tp))
    r["clf"], r["pub"] = classificacao(tp, of, tab, pv, r)
    r["jogos"] = liga
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    r["formato"] = formato(tp, r, tab)
    r["obs"] = [o for o in r["obs"] if o]
    return r


def classificacao(tp: str, of: dict, tab: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp = of["campeao"]
    fid = F.ler_rsssf.ARQUIVO[tp][:-5]
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: Final Table)"} for x in tab]
    ordem = sorted(tab, key=lambda x: (x["clube"] != camp, x["pos"] is None))   # o campeão em cima; o "-." embaixo
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        obs = []
        if pv and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]))
            obs.append(f"{ajuste:+d} pontos: {motivo}" if motivo else f"{ajuste:+d} ponto(s) na tabela da RSSSF")
            r["obs"].append(f"{x['clube']}: {ajuste:+d} pontos" + (f" ({motivo})" if motivo else " (punição ou bônus)"))
        if (tp, x["clube"]) in FORA_CLASSIFICACAO:
            obs.append(FORA_CLASSIFICACAO[(tp, x["clube"])])
        elif x["pos"] is None:
            obs.append("fora da classificação (RSSSF: \"-.\")")
        if re.search(r"(?i)not readmitted", x.get("obs_bruta") or ""):
            obs.append("não readmitido para a temporada seguinte (RSSSF: \"Not Readmitted\")")
        if (tp, x["clube"]) in OBS_LINHA:
            obs.append(OBS_LINHA[(tp, x["clube"])])
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if camp and x["clube"] == camp else "",
                    "fonte": "RSSSF (a tabela final" + (", com o campeão em cima)" if camp else ")"),
                    "observacao": "; ".join(obs)})
    if camp and ordem and ordem[0]["pos"] != 1:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela da RSSSF")
    return clf, pub


def formato(tp: str, r: dict, tab: list) -> str:
    n = len([x for x in tab if x["pos"] is not None or (tp, x["clube"]) in FORA_CLASSIFICACAO])
    turnos = {"2018": "cinco turnos", "2019": "quatro turnos", "2020": "turno único", "2022/23": "quatro turnos",
              "2024": "turno único"}.get(tp, "turno e returno")
    s = f"pontos corridos em {turnos}, {n} clubes"
    if tp == "2024/25":
        s += " (sem a Final Series, que é outra competição)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    return f"Philippines Football League {tp}"


# a cidade de cada época dos clubes que mudaram de sede (D-29 a: o mesmo clube), para clubes.csv
OBS_CLUBE = {
    "United City": "Ceres-Negros em Bacolod (Negros Occidental) de 2017 a 2019; United City, em Capas (Tarlac), desde 2020 "
                   "(o clube vendido com a história e o nome novo)",
    "Kaya-Iloilo": "Kaya FC Makati em Makati (Metro Manila) em 2017; em Iloilo desde 2018",
    "Loyola (Filipinas)": "Meralco Manila em Manila em 2017 (antes Loyola Meralco Sparks, na UFL); Loyola em Manila em 2024 "
                          "e em Victorias (Negros Occidental) em 2024/25",
    "Global Cebu": "o Global da UFL (Metro Manila) mudou para Cebu em 2017 como Global Cebu (\"Global Makati\" a partir de "
                   "2019)",
    "Aguilas-UMak": "Davao Aguilas em Tagum (Davao del Norte) em 2017 e 2018 e em Davao em 2024 e 2024/25; Aguilas-UMak em "
                    "Makati em 2025/26",
    "Maharlika": "Maharlika Manila em Manila (2020 a 2022/23), Maharlika Taguig em Taguig (2024 e 2024/25) e Maharlika "
                 "desde 2025/26",
    "Mendiola 1991": "Mendiola FC 1991 (Manila e Cavite) até 2024/25; Valenzuela PB-Mendiola em Valenzuela em 2025/26",
    "Stallion Laguna": "o Stallion da UFL (Barotac Nuevo, Iloilo) mudou para Biñan (Laguna) em 2016",
    "Azkals Development Team": "o time de base da federação (PFF), em 2020 e 2022/23",
    "Philippine Youth National Team": "a seleção de base da federação (PFF) na PFL de 2024/25, à parte do Azkals "
                                      "Development Team (o clube de 2020 a 2023; Wikipédia: \"similar to the previous "
                                      "Azkals Development Team\")",
}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else
           parte2.edicao(o, sys.modules[__name__]) if o["temporada"] in parte2.FASES else edicao(o)
           for o in oficiais if not so or o["temporada"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    usadas_div: set = set()
    ca_l: list[dict] = []
    for r in res:
        of, tp = r["of"], r["tp"]
        sumulas_tm(r, tp, r["jogos"])
        ini, fim = anos(tp)
        vice = of.get("vice") or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else "")
        usados |= {c for c in (of["campeao"], vice) if c}
        if r.get("datas_ogol"):
            r["obs"].append(f"{len(r['datas_ogol'])} jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe "
                            "todos os jogos da rodada no dia dela, e a RSSSF dá o dia em que o jogo remarcado foi jogado (fica "
                            "a da RSSSF)")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice, "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF); jogos: RSSSF; tabela: RSSSF; conferência: ogol, Wikipédia e "
                               "transfermarkt" + ("; autores dos gols e cartões: transfermarkt" if F.sumulas_tm(tp) else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j["data"] or "", j.get("rodada") or 0,
                                                  j.get("perna") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if (tp, j["data"], j["mandante"], j["visitante"]) in DIVERGENCIA:
                obs.append(DIVERGENCIA[(tp, j["data"], j["mandante"], j["visitante"])])
                usadas_div.add((tp, j["data"], j["mandante"], j["visitante"]))
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            if j.get("perna"):
                obs.append(f"{j['perna']}º jogo")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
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
            for c in j.get("cartoes") or []:
                ca_l.append(dict(c, partida_id=pid))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        for j in r["jogos"]:   # os nomes curtos das rodadas da RSSSF ficam fora (são abreviações)
            pass
        for chave_nome, chave_clube in (("nome_campeao", "campeao"), ("nome_vice", "vice")):   # a lista de campeões
            if of.get(chave_nome) and of.get(chave_clube):
                nomes_fonte[of[chave_clube]]["rsssf"].add((re.sub(r"\s*\(.*?\)", "", of[chave_nome]), ini))
        for w in F.wiki_tabela(tp) + [x for t in F.wiki_tabelas(tp) for x in t]:
            nomes_fonte[w["clube"]]["wikipedia"].add((w["nome"].replace("–", "-"), ini))
        # o artilheiro (D-75: só com duas fontes que se conferem): a tabela "Top goalscorers" do artigo da temporada na
        # Wikipédia, conferida com a RSSSF (ARTILHEIRO_NOTA, 2024) ou com a soma dos gols com autor das súmulas do
        # transfermarkt (ao menos 95% dos gols com autor); sem a segunda fonte, a temporada fica sem artilheiro
        art_w, upd = F.wiki.artilheiros(tp)
        por = defaultdict(Counter)
        gols_campo = sum((j["gm"] or 0) + (j["gv"] or 0) for j in jogos if not j.get("awd"))   # o jogo dado não tem autor
        if gols_campo and autores_ed >= 0.95 * gols_campo:
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
        topo = max((sum(c.values()) for c in por.values()), default=0)
        soma = {_sobrenome(p_): (p_, c, topo) for p_, c in por.items() if sum(c.values()) == topo} if topo else {}
        fonte_w = ("Wikipédia (artigo da temporada, \"Top goalscorers\"" + (f", atualizado em {upd}" if upd else "") + ")")
        if art_w and tp == "2024":   # a RSSSF confere (ARTILHEIRO_NOTA)
            for jog, c, g in art_w:
                ar_l.append({"temporada": tp, "jogador": jog, "clube": c, "gols": g, "fonte": fonte_w + ARTILHEIRO_NOTA[tp]})
        elif art_w and soma and all(_sobrenome(jog) in soma and g == topo for jog, c, g in art_w) and len(art_w) == len(soma):
            for jog, c, g in art_w:
                ar_l.append({"temporada": tp, "jogador": jog, "clube": c, "gols": g,
                             "fonte": f"{fonte_w}; confere com a soma dos gols com autor das súmulas do transfermarkt "
                                      f"({autores_ed} de {gols_campo}: {soma[_sobrenome(jog)][0]}, {g})"})
        elif art_w or soma:
            ed_l[-1]["observacao"] = "; ".join(x for x in (ed_l[-1]["observacao"], "sem artilheiro (D-75, duas fontes que "
                                               "se conferem): " + ARTILHEIRO_SEM.get(tp, (
                                                   f"a Wikipédia dá {', '.join(f'{a} ({g})' for a, _, g in art_w)}"
                                                   if art_w else "a Wikipédia não tem a tabela") + (
                                                   f" e a soma dos gols com autor do transfermarkt ({autores_ed} de "
                                                   f"{gols_campo}) dá {', '.join(f'{a} ({t})' for a, _, t in soma.values())}"
                                                   if soma else ", sem segunda fonte"))) if x)
        n_liga = r.get("n_conf", len(jogos))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados_total"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        rot = F.OGOL_ROTULO.get(e["rotulo"], e["rotulo"])
        tp = rot if any(x["temporada"] == rot for x in oficiais) else None
        if not tp:
            continue
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c = OGOL_CORRIGE.get((tp, nm), {}).get("clube") or clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm.replace("–", "-"), int(tp[:4])))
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
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes),
                     "observacao": OBS_CLUBE.get(c, "")})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "phi-1", "nome": "Campeonato Filipino", "nome_curto": "Filipino", "tipo": "liga", "nivel": 1,
        "pais": "PHI", "pais_nome": "Filipinas", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Filipino",
        "menu_painel": "Filipinas · 1ª divisão", "do_painel": "do Campeonato Filipino", "o_painel": "o Campeonato Filipino",
        "observacao": "Philippines Football League (PFL), a liga nacional profissional, desde 2017 (8 edições até 2025/26; "
                      "2021 não houve); a UFL (liga de Manila, 2009/10 a 2016), a lista antiga de campeões nacionais "
                      "(1911 a 2014/15) e as copas não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"],
             [{"codigo": p, "nome": PAISES[p][0], "confederacao": PAISES[p][1]} for p in sorted({CLUBES[c][2] for c in usados})])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte", "observacao"], cl_l)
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
    sobra = {k for k in DIVERGENCIA if not so or k[0] in so} - usadas_div
    assert not sobra, f"explicacoes.DIVERGENCIA sem o jogo: {sobra}"
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
