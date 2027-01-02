"""Monta o pacote da Primeira Divisão de Timor-Leste (tls-1) em data/coleta/tls-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga nacional atual, a Primeira Divisão da
  Liga Futebol Amadora, depois Liga Futebol Timor-Leste, de 2016 a 2026: 2016, 2017, 2018, 2019, 2021, 2023, 2025 e
  2026, as 8 edições da contagem "Number of Wins (8, since 2015)" da RSSSF e da Wikipédia). Decisões do Guilherme: a
  Faze Apuramentu (qualificação de dezembro de 2015 a janeiro de 2016) fica fora, citada na observação, e a edição se
  chama "2016"; a Copa FFTL de 2020 e 2024 fica fora (copa), e 2020, 2022 e 2024 ficam sem edição; os campeonatos da
  colônia (1973 e 1974) ficam fora. Também fora: a 2ª divisão, as copas (Taça 12 de Novembro, Supertaça, Taça da Liga)
  e a temporada seguinte. Campeão: a lista da RSSSF (campeoes.py); vice: a tabela.
- Formato: pontos corridos em todas (turno e returno de 2016 a 2019; turno único de 2021 em diante).
- Jogos: da RSSSF (todos, com a data e a rodada); o ogol confere (tem todas as 8 temporadas completas); a matriz de
  resultados da Wikipédia confere 2016 (incompleta), 2017, 2018, 2019, 2021 e 2025.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
  contra o ogol e contra a matriz da Wikipédia.
- Artilheiro: o da tabela "Top scorers" do artigo da Primeira Divisão na Wikipédia (wiki.artilheiros), só onde uma
  segunda fonte confere (D-75: TOPS_RSSSF ou a soma dos autores da RSSSF); o clube que a coluna não dá (2021) vem dos
  autores da RSSSF.
- Rebaixado: o "Relegated" da tabela final da RSSSF, menos REBAIXADO_SEM_PROVA (conferência de 30/12/2026).

Uso: python coleta/tls-1/importar.py [temporada ...]   (ex.: 2016 2023)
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
from clubes_tls import CLUBES, PAISES, clube  # noqa: E402
from explicacoes import DIVERGENCIA, OGOL_CORRIGE, TABELA_RSSSF, TEXTO_TEMPORADA  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "tls-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
# punições de pontos da tabela, com o motivo (temporada, clube) -> motivo
PUNICAO = {
    ("2023", "Benfica Laulara"): "3 pontos a menos por não ir ao jogo da 9ª rodada contra o Karketu Dili (dado 0-5; RSSSF: "
                                 "\"Benfica had 3 points deducted for their no show in round 9\"); o rebaixamento, "
                                 "punição a mais, foi revogado depois",
}
# a observação da linha da classificação: (temporada, clube) -> texto
OBS_LINHA = {
    ("2025", "DIT"): "empatado com o Coração e o AS Marca em 10 pontos; desempate pelo confronto direto (RSSSF: "
                     "\"[2 0 2 0 1-1 2]\")",
    ("2025", "Coração"): "empatado com o DIT e o AS Marca em 10 pontos; desempate pelo confronto direto (RSSSF: "
                         "\"[2 0 2 0 1-1 2]\")",
    ("2025", "AS Marca"): "empatado com o DIT e o Coração em 10 pontos; desempate pelo confronto direto (RSSSF: "
                          "\"[2 0 2 0 0-0 2]\")",
    ("2025", "Benfica Laulara"): "empatado com a Académica de Dili e o Ponta Leste em 9 pontos; desempate pelo confronto "
                                 "direto (RSSSF: \"[2 2 0 0 5-1 6]\")",
    ("2025", "Académica de Dili"): "empatado com o Benfica Laulara e o Ponta Leste em 9 pontos; desempate pelo confronto "
                                   "direto (RSSSF: \"[2 1 0 1 2-2 3]\")",
    ("2025", "Ponta Leste"): "empatado com o Benfica Laulara e a Académica de Dili em 9 pontos; desempate pelo confronto "
                             "direto (RSSSF: \"[2 0 0 2 1-5 0]\")",
}
# artilheiro só onde duas fontes se conferem (D-75; conferência de 30/12/2026): a tabela "Top scorers" da Wikipédia e a
# linha "Topscorer" da RSSSF ou o artigo da temporada na Wikipédia de (TOPS_RSSSF) ou a soma dos autores da RSSSF (temporada com 90% ou mais dos gols com autor).
# Ficam de fora, por serem só da Wikipédia en (o artigo da liga e o da temporada copiam um ao outro; a fonte citada é uma
# postagem da LFA no Facebook, que não abre; a de dá o Wanggai em 2016, mas sem o número de gols): 2016 Patrich Wanggai 10,
# 2019 Daniel Adade 12, 2023 Edit Savio 7 e 2025 José Santos 7 (a nota vai na observação da edição: ARTILHEIRO_FORA).
# Entraram em 02/01/2027: 2026 Ítalo Pimentel 8 (a Rafa FM, SEGUNDA_FONTE; TLS1-002) e 2021 Hasan Costa 5 (com o "Husen
# Costa" juntado, a soma dos autores da RSSSF dá 5; TLS1-003). 2017: a Wikipédia en e a de batem (13) e divergem nas
# outras temporadas (a de sem artilheiro em 2019, 2021, 2023 e 2025): duas fontes pela D-312.
# Procurados em 30/12/2026, sem achar: ogol (jogos sem eventos), bola.com, Tatoli, globalsportsarchive, Wikipédia de e fr
# (wikipedia/outras_linguas/: o artilheiro vazio em 2019, 2021, 2023 e 2025).
TOPS_RSSSF = {"2018": ("Fábio Christian", 17),   # "Topscorer: 17 Fabio Cristian (Atlético Ultramar)"
              "2017": ("Tingga", 13)}            # não é da RSSSF: a Wikipédia de (ARTILHEIRO_NOTA de 2017)
# grafias do mesmo jogador nos autores da RSSSF (só com prova; conferência de 30/12/2026): nome na página -> nome que fica.
# "Jose Almeida" (DIT 1-3 Assalam, 28/11/2021) e "José Almeida" (DIT 1-1 Lalenok, 17/12/2021): só o acento muda, o mesmo
# clube e a mesma temporada. "Augustu da Costa" x "Augusto da Costa" e "Husen Costa" x "Hasan Costa" (Assalam, 2021)
# passaram a se juntar pelo código comum (d) de 02/01/2027 (TLS1-003: uma letra, o mesmo clube e a mesma temporada).
GRAFIA = {"Jose Almeida": "José Almeida",
          # código comum (d) (02/01/2027, TLS1-003): o mesmo clube e a mesma temporada, uma letra; com o "Husen", o Hasan
          # Costa soma 5, como a Wikipédia en (Top scorers de 2021), e a soma dos autores (52 de 52) confere com ela
          "Husen Costa": "Hasan Costa", "Augustu da Costa": "Augusto da Costa"}
# a segunda fonte do artilheiro fora da RSSSF (D-75): temporada -> (jogador, gols, nota da fonte)
SEGUNDA_FONTE = {
    "2026": ("Ítalo Pimentel", 8, "; a Rafa FM (imprensa de Timor, 23/07/2026, rafa.tl/italo-soares-pimental-sai-mellor-"
             "markador-ho-golu-ualu/) dá o mesmo: \"Italo Soares Pimental sai hanesan mellór markador ho golu ualu\" (8 "
             "gols, jogo a jogo: 1 Porto Taibesse, 2 DIT, 2 Karketu Dili, 1 Emmanuel, 1 Coração, 1 Aitana), pelo AD SLB "
             "Laulara; o artigo da temporada na Wikipédia en dá 7 (TLS1-002)"),
}
# a nota do artilheiro fora (só a Wikipédia en): temporada -> o que as outras fontes dizem
ARTILHEIRO_FORA = {
    "2016": "a Wikipédia de dá o Patrich Wanggai sem o número de gols, e a RSSSF não tem a lista",
    "2019": "a Wikipédia de e a fr não dão o artilheiro, e a RSSSF não tem a lista",
    "2023": "a Wikipédia de não dá o artilheiro, e a RSSSF não tem a lista",
    "2025": "a Wikipédia de e a fr não dão o artilheiro, e a RSSSF não tem a lista",
}
# nota do artilheiro: temporada ou (temporada, jogador) -> texto (com o "; " na frente)
ARTILHEIRO_NOTA = {
    "2017": "; a Wikipédia de dá o mesmo (\"Henrique Conceição (Karketu Dili; 13 Tore)\", com a postagem da LFA de "
            "16/09/2017: \"Henrique Conceição Melhor Marcador Ho 13 Golus\"); a en e a de batem em 2017 e divergem nas "
            "outras temporadas: duas fontes (D-312)",
    "2018": "; a RSSSF dá o mesmo (\"Topscorer: 17 Fabio Cristian (Atlético Ultramar)\"), e a Wikipédia de também (17); a "
            "fr dá \"Fabio Cristian (13)\"",
    ("2021", "Francyatma Kefi"): "; a RSSSF escreve \"Francyatma Ima Kefi\"",
}
# "Relegated" da RSSSF que outra fonte contradiz e a temporada seguinte ainda não confirma: (temporada, clube) -> nota.
# Não ficam rebaixados (só quem a página e uma segunda fonte provam; conferência de 30/12/2026).
_NOTA_2026 = ("a RSSSF dá \"Relegated\" (o 7º ao 10º, e só 2 sobem da Segunda); a Wikipédia en (\"relegated = AS Marca, "
              "Aitana\") e a fr (\"relégué fin = Marca FC, FC Aitana\") dão só o 9º e o 10º; a temporada 2027 decide: "
              "não fica rebaixado (a confirmar)")
REBAIXADO_SEM_PROVA = {("2026", "Coração"): _NOTA_2026, ("2026", "Assalam"): _NOTA_2026}
# os clubes que desistiram antes de jogar (RSSSF: "-. ... withdrew", sem números): fora da classificação
DESISTENTES = {"2021": ["Boavista Timor-Leste"], "2023": ["Lalenok United"]}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    """Tabela dos jogos."""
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
    for j in base:   # os jogos dados: só tiram o jogo do ogol da conta (o ogol pode dar o placar de campo ou nenhum)
        if j.get("awd"):
            x = next((x for x in outra if id(x) not in usados and (x["mandante"], x["visitante"]) == (j["mandante"], j["visitante"])
                      and perto(j, x)), None)
            if x is not None:
                usados.add(id(x))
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
    Wikipédia tem o placar invertido no mando contrário e não tem o da RSSSF (a regra do phi-1; 2025: o Ponta Leste x
    DIT da 4ª rodada)."""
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
    """Os placares contra a matriz de resultados da Wikipédia (o mesmo par com o mesmo placar)."""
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
    if set(calc) - {x["clube"] for x in tab}:
        r["difs"].append(f"tabela, {rotulo}: clubes nos jogos e fora da tabela: {sorted(set(calc) - {x['clube'] for x in tab})}")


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
    gols = [{"clube": lados[i], "jogador": GRAFIA.get(re.sub(r"\s+", " ", nome).strip(" .,'"),
                                                   re.sub(r"\s+", " ", nome).strip(" .,'")), "minuto": mi, "acrescimo": ac,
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
    og = F.ogol(tp)
    mando_ogol_wiki(r, liga, og, tp)
    conferir(liga, og, "ogol", r)
    if not og:
        r["obs"].append("o ogol não tem os jogos da temporada")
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
    ordem = sorted(tab, key=lambda x: (x["clube"] != camp, x["pos"] is None))   # o campeão em cima
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        obs = []
        if pv and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]))
            obs.append(f"{ajuste:+d} pontos: {motivo}" if motivo else f"{ajuste:+d} ponto(s) na tabela da RSSSF")
            r["obs"].append(f"{x['clube']}: {ajuste:+d} pontos" + (f" ({motivo})" if motivo else " (punição ou bônus)"))
        if (tp, x["clube"]) in OBS_LINHA:
            obs.append(OBS_LINHA[(tp, x["clube"])])
        caiu = bool(re.search(r"(?i)relegated", x.get("obs_bruta") or "")) and x["clube"] != camp
        if caiu and (tp, x["clube"]) in REBAIXADO_SEM_PROVA:
            caiu = False
            obs.append(REBAIXADO_SEM_PROVA[(tp, x["clube"])])
        elif caiu:   # a linha da tabela da RSSSF diz "Relegated" (conferido com a temporada seguinte, 30/12/2026)
            obs.append("rebaixado (RSSSF: \"Relegated\" na tabela final)")
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste,
                    "situacao": "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (a tabela final" + (", com o campeão em cima)" if camp else ")"),
                    "observacao": "; ".join(obs)})
    if camp and ordem and ordem[0]["pos"] != 1:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela da RSSSF")
    for c in DESISTENTES.get(tp, []):
        r["obs"].append(f"{c} desistiu antes de jogar (RSSSF: \"withdrew\"): fora da classificação")
    return clf, pub


def formato(tp: str, r: dict, tab: list) -> str:
    turnos = "turno e returno" if int(tp) <= 2019 else "turno único"
    return f"pontos corridos em {turnos}, {len(tab)} clubes"


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    """LFA (Liga Futebol Amadora) até 2019; LFTL (Liga Futebol Timor-Leste) desde 15/08/2020 (RSSSF 2019: "on Aug 15,
    2020 the LFA ... changed name to LFTL"; o artigo de 2026 é "the fourth season under the title of the Liga Futebol
    Timor-Leste", isto é, 2021, 2023, 2025 e 2026)."""
    return f"Liga Futebol {'Amadora' if int(tp) <= 2019 else 'Timor-Leste'} Primeira Divisão {tp}"


# os nomes de cada época dos clubes que mudaram de nome (D-29 a: o mesmo clube), para clubes.csv
OBS_CLUBE = {
    "Boavista Timor-Leste": "Carsae FC em 2016 e 2017; Boavista FC Timor-Leste desde 2018 (RSSSF: \"Carsae FC were renamed "
                            "Boavista FC Timor-Leste\"); desistiu antes da temporada de 2021",
    "Coração": "Atlético Ultramar (Manatuto) em 2018 e 2019; Atlético Ultramar/Coração FC em 2023; Coração FC desde 2025 "
               "(RSSSF: as duas trocas de nome)",
    "Benfica Laulara": "Associação Desportiva e Sport Laulara e Benfica (SLB Laulara), de Laulara (Aileu); não é o Sport Dili "
                       "e Benfica (\"Benfica Dili\"), da 2ª divisão",
    "Académica de Dili": "CF Académica / AS Académica (\"Académica e Sporting de Timor\"); não é o Sporting Clube de Timor, "
                         "da 2ª divisão",
    "DIT": "Dili Institute of Technology FC",
    "Lalenok United": "desistiu antes da temporada de 2023",
}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    usadas_div: set = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        ini = fim = int(tp)
        vice = r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""
        usados |= {c for c in (of["campeao"], vice) if c}
        if r.get("datas_ogol"):
            r["obs"].append(f"{len(r['datas_ogol'])} jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol "
                            "põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da "
                            "RSSSF)")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice, "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF); jogos: RSSSF; tabela: RSSSF; conferência: ogol e Wikipédia",
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if int(tp) <= 2023 else
                         "pontos, confronto direto, saldo de gols, gols pró"})
        gols_ed = autores_ed = 0
        # a hora (TLS1-007, 02/01/2027): só onde a Wikipédia pt e o transfermarkt dão a mesma (fontes.horas, D-251)
        h_ok, h_dif = F.horas(tp)
        if h_ok or h_dif:
            n_h = 0
            for j in r["jogos"]:
                h = h_ok.get((j["data"], frozenset((j["mandante"], j["visitante"]))))
                if h:
                    j["hora"], n_h = h, n_h + 1
            ed_l[-1]["observacao"] += (f"; a hora de {n_h} jogos (na hora de Timor-Leste, UTC+9) onde a Wikipédia pt e o "
                                       "transfermarkt dão a mesma (como a D-251); sem hora nos outros "
                                       f"{len(r['jogos']) - n_h} (as duas divergem ou falta uma; TLS1-007)")
        elif tp == "2025":
            ed_l[-1]["observacao"] += ("; sem a hora: a Wikipédia pt dá a hora dos jogos, mas o transfermarkt não tem a "
                                       "temporada, e a hora de uma fonte só não entra (como a D-251; TLS1-007)")
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["grupo"],
                                                   (j["data_ordem"] if "data_ordem" in j else j["data"]) or "",
                                                   j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp}-{k:04d}"
            obs = list(j["obs"])
            if (tp, j["data"], j["mandante"], j["visitante"]) in DIVERGENCIA:
                obs.append(DIVERGENCIA[(tp, j["data"], j["mandante"], j["visitante"])])
                usadas_div.add((tp, j["data"], j["mandante"], j["visitante"]))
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
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        if of.get("nome_campeao") and of.get("campeao"):   # a lista de campeões
            nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s*\(.*?\)", "", of["nome_campeao"]), ini))
        for w in F.wiki_tabela(tp):
            nomes_fonte[w["clube"]]["wikipedia"].add((w["nome"].replace("–", "-"), ini))
        # o artilheiro: a tabela "Top scorers" da Wikipédia; o clube que falta (2021) e a conferência pelos autores da RSSSF
        por = defaultdict(Counter)
        for j in jogos:
            for g in j["gols"]:
                if g["tipo"] != "contra":
                    por[g["jogador"]][g["clube"]] += 1
        art_w = F.wiki.artilheiros(tp)
        cobertura = gols_ed and autores_ed >= 0.9 * gols_ed
        for jog, c, gols in art_w:
            nota = ARTILHEIRO_NOTA.get((tp, jog), ARTILHEIRO_NOTA.get(tp, ""))
            confere = TOPS_RSSSF.get(tp) == (jog, gols)   # a segunda fonte (D-75): a linha "Topscorer" da RSSSF
            if cobertura:
                soma = next((v for k_, v in por.items() if k_.lower().split()[-1] == jog.lower().split()[-1]
                             and k_.lower().split()[0][:4] == jog.lower().split()[0][:4]), None)
                if soma:
                    c_rsssf = soma.most_common(1)[0][0]
                    if c is None:
                        c = c_rsssf
                        nota += f"; o clube vem dos autores da RSSSF (a coluna da Wikipédia só dá o de {art_w[0][0]})"
                    nota += f"; os autores da RSSSF ({autores_ed} de {gols_ed} gols) dão {sum(soma.values())}"
                    confere = confere or sum(soma.values()) == gols   # ou a soma dos autores da RSSSF (D-75)
            if SEGUNDA_FONTE.get(tp, (None, None))[:2] == (jog, gols):   # a imprensa de Timor (TLS1-002)
                confere = True
                nota += SEGUNDA_FONTE[tp][2]
            if not confere:   # só a Wikipédia: fica de fora (D-75, 30/12/2026), com a nota na observação da edição
                fora = (f"sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia en "
                        f"(artigo da Primeira Divisão, \"Top scorers\") dá {jog}" + (f" ({c})" if c else "")
                        + f" com {gols} gols; {ARTILHEIRO_FORA.get(tp, 'nenhuma outra fonte dá o artilheiro')}")
                if fora not in ed_l[-1]["observacao"]:
                    ed_l[-1]["observacao"] += ("; " if ed_l[-1]["observacao"] else "") + fora
                continue
            ar_l.append({"temporada": tp, "jogador": jog, "clube": c, "gols": gols,
                         "fonte": "Wikipédia (artigo da Primeira Divisão, \"Top scorers\")" + nota})
        conferida = bool(r["pub"]) and bool(r["esperados"]) and len(jogos) >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados_total"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        rot = F.OGOL_ROTULO.get(e["rotulo"], e["rotulo"])
        tp = rot if any(r["tp"] == rot for r in res) else None
        if not tp:
            continue
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                c = OGOL_CORRIGE.get((tp, nm), {}).get("clube") or clube(nm, tp)
                if c:
                    nomes_fonte[c]["ogol"].add((nm.replace("–", "-"), int(tp)))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por_nome = defaultdict(set)
            for nm, a in s:
                por_nome[nm].add(a)
            for nm, anos_ in sorted(por_nome.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes),
                     "observacao": OBS_CLUBE.get(c, "")})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "tls-1", "nome": "Campeonato Timorense", "nome_curto": "Timorense", "tipo": "liga", "nivel": 1,
        "pais": "TLS", "pais_nome": "Timor-Leste", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Timorense",
        "menu_painel": "Timor-Leste · 1ª divisão", "do_painel": "do Campeonato Timorense",
        "o_painel": "o Campeonato Timorense",
        "observacao": "Primeira Divisão da Liga Futebol Amadora (LFA, até 2019) e da Liga Futebol Timor-Leste (LFTL, desde "
                      "2020), a liga nacional, desde 2016 (8 edições até 2026; 2020, 2022 e 2024 não houve); a Faze "
                      "Apuramentu de 2015/16, a Copa FFTL (2020 e 2024), os campeonatos da colônia (1973 e 1974), os "
                      "nacionais sem campeão conhecido (2001 a 2006) e as copas não entram"},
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
    sobra = {k for k in DIVERGENCIA if not so or k[0] in so} - usadas_div
    assert not sobra, f"explicacoes.DIVERGENCIA sem o jogo: {sobra}"
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:6])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
