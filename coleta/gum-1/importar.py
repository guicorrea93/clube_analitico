"""Monta o pacote do Campeonato Guamês (gum-1) em data/coleta/gum-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 35 edições): a 1ª divisão de Guam (Guam Soccer
  League, Budweiser Guam Men's Soccer League, G-League; a Håya Division desde 2025), de 1990 a 2026, a lista oficial
  inteira da RSSSF e da Wikipédia (campeoes.py): 34 com campeão e 2019/20 sem campeão (abandonada, com a tabela do
  abandono); uma edição por ano. Fora: 2020/21 e 2021/22 (não houve), a 2026/27 (em andamento), a 2ª divisão (Division
  Two e Three, First Division de 2003 e 2004, Lagu Division), a GFA Cup, a Fall Classic de 2010/11 e o torneio de
  pré-temporada de 2022/23.
  - só o campeão: de 1990 a 1997 (a RSSSF não tem as páginas); 1998 e 1999 com o campeão e o vice (o campeão do outro
    torneio do ano, que perdeu a final geral; sem o placar);
  - em fases (parte2.py): de 2000 a 2006, a Spring League e a Fall League na mesma edição, com a final geral de 2000
    como fase à parte (decisão do Guilherme (3)); com o que houver: os jogos com placar e os W.O. com placar dado (o
    "quem ganhou, sem placar" entra como jogo sem gols, com vit_m/vit_v/emp ou wo_m/wo_v, no fim da temporada: código
    comum (a) de 02/01/2027, no lugar da observação da decisão (2)), as tabelas da RSSSF em tabelas_publicadas (decisão (2)); 2017/18 (fase
    regular e playoff: o Rovers campeão pelo playoff, a Isla de Ladrones 1ª da fase regular, decisão (4)), 2024 (três
    fases de grupos com os números levados e os playoffs) e 2025 (fase de grupo e playoff; os jogos da U16 National
    Academy anulados);
  - turno único com todos os jogos: 2007 (a Spring; não houve Fall) e de 2007/08 a 2016/17, 2018/19, 2019/20 (até o
    abandono), 2022/23 e 2026.
- Jogos: da RSSSF (com a data); o ogol confere de 2008/09 em diante (as edições com jogos, pelas datas); a tabela da
  Wikipédia confere a da RSSSF (2006 e de 2007 a 2019/20) e a matriz de resultados da Wikipédia os placares de 2016/17.
- Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, o mata-mata e depois as tabelas
  (parte2.py). Rebaixado só com prova: o "Relegated" da tabela da RSSSF ou explicacoes.REBAIXADOS (com a nota),
  conferido contra a temporada seguinte; o "presumably relegated" de 2004 não basta. Artilheiro só com duas fontes que
  se conferem (D-75, explicacoes.ARTILHEIRO; os outros na observação, ARTILHEIRO_FORA).

Uso: python coleta/gum-1/importar.py [temporada ...]   (ex.: 2007 2024)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista, wiki_lista  # noqa: E402
from clubes_gum import CLUBES, clube  # noqa: E402
from explicacoes import ARTILHEIRO, ARTILHEIRO_FORA, CONSERTA_TEXTO, JOGO_CORRIGE, JOGO_FORA, REBAIXADOS, TABELA_RSSSF  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "gum-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {L.LIGA: 0}
TEXTO_TEMPORADA = {
    "1990": "só o campeão (lista de campeões da RSSSF e da Wikipédia); de 1990 a 1997 uma temporada por ano",
    "1994": "só o campeão (lista de campeões da RSSSF: \"Tumon Taivon (Tamuning)\"; o artigo da Wikipédia da temporada "
            "só dá o campeão)",
    "1995": "só o campeão (lista de campeões da RSSSF: \"Continental Micronesia G-Force\", o Guam Shipyard)",
    "1996": "só o campeão (lista de campeões da RSSSF: \"Continental Micronesia G-Force\", o Guam Shipyard)",
    "1997": "só o campeão (lista de campeões da RSSSF: \"Tumon Soccer Club\", o Tumon Taivon de 1994)",
    "1998": "só o campeão e o vice: a Spring League foi do Andersen Soccer Club e a Fall League do Island Cargo; o "
            "Anderson Soccer Club ganhou a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a "
            "data); de 1998 a 2006 houve a Spring e a Fall, e a final geral quando os campeões eram diferentes",
    "1999": "só o campeão e o vice: a Spring League foi do Carpet One e a Fall League dos Coors Light Silver Bullets (o "
            "Guam Shipyard), que ganharam a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a "
            "data)",
    "2007": "só a Spring League, com 4 clubes em três turnos (não houve a Fall: a liga passou a ir do outono à "
            "primavera, em 2007/08); a seleção sub-19 jogou como clube (\"U19 National Team\")",
    "2010/11": "6 clubes em dois turnos, de fevereiro a maio de 2011 (antes, a Fall Classic, copa fora do pacote); a "
               "página da RSSSF dá 185 gols em 30 jogos",
    "2017/18": "",
    "2018/19": "8 clubes em quatro turnos; a Manhoben Lalåhi é o grupo de treino da seleção sub-19 (\"the Guam U-19 "
               "Training Squad\"), um clube à parte (decisão do Guilherme)",
    "2019/20": "abandonada, sem campeão: a liga parou em 16/03/2020 pela pandemia de covid-19 (\"league suspended as of "
               "Mar 16 due to Covid-19 pandemic and eventually abandoned\") e não voltou; a tabela é a do abandono "
               "(RSSSF); 2020/21 e 2021/22 não foram disputadas",
    "2022/23": "5 clubes em três turnos, de janeiro a novembro de 2023, com a parada pelo tufão Mawar (maio de 2023; "
               "\"rounds 9-12 played after rounds 13-15\"); o NAPA Rovers desistiu antes de jogar (\"withdrew\"); o torneio de "
               "pré-temporada (6 clubes, 15 jogos) fica fora (decisão do Guilherme (5)); a Wings representou Guam no "
               "Marianas Club Championship de 2023",
    "2026": "a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora) em turno único com 7 "
            "clubes; o Guam Shipyard desistiu antes do começo (\"withdrew before start season\")",
}


def tabela(jogos: list[dict], pv: int, fase: str | None = L.LIGA) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if (fase is not None and j["fase"] != fase):
            continue
        if j.get("ambos"):   # 2017/18: a derrota por 0-3 dada aos dois clubes
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
                t[c]["gols_contra"] += 3
            continue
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


def casar(a: list[dict], b: list[dict], virado: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até 40 dias);
    cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for d, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= 40 or d == 999):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, jogos: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte. A hora do ogol não entra: a
    data dele vem um dia antes em quase todos os jogos de 2008/09 e 2009/10 (o fuso de Guam, UTC+10), e a hora não é
    a de Guam."""
    idx = casar(jogos, og)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    sem = [j for j in jogos if id(j) not in idx]
    vir = casar(sem, resto, virado=True)
    ok = dif = datas = trocado = 0
    for j in jogos:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]) and not j["awd"]:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            continue
        if x is None or j["awd"]:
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
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(jogos) - len(idx) - len(vir), "jogos_ogol": len(og)}


def conferir_matriz(r: dict, jogos: list[dict]) -> None:
    """Placares x a matriz de resultados da Wikipédia (2016/17), pelo mandante e pelo visitante."""
    wr = F.wiki.resultados(r["tp"])
    if not wr:
        return
    livres = defaultdict(list)
    for j in jogos:
        livres[(j["mandante"], j["visitante"])].append(j)
    ok = dif = 0
    for m, v, x, y in wr:
        js = livres.get((m, v), [])
        par = next((j for j in js if (j["campo"] or (j["gm"], j["gv"])) == (x, y)), None)
        if par is not None:
            ok += 1
            js.remove(par)
        else:
            dif += 1
            r["difs"].append(f"matriz da Wikipédia {m} {x}-{y} {v}, sem jogo com esse placar na RSSSF (jogos: "
                             + ", ".join(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" for j in js) + ")")
    r["conf"]["matriz da Wikipédia"] = {"iguais": ok, "diferentes": dif}


def notas_sem_placar(r: dict, sem: list[dict], fase: str = "") -> None:
    """Os jogos sem placar da RSSSF vão para a observação (decisão do Guilherme (2)): o "quem ganhou, sem placar"."""
    nome = {"bt": "ganhou de", "lt": "perdeu para", "drw": "empatou com", "w/o": "ganhou por W.O. de",
            "o/w": "perdeu por W.O. para", "n/p": "não jogou com", "ppd": "adiado contra", "abd": "abandonado contra",
            "-": "sem resultado contra", "awd": "jogo dado, sem o placar, contra", "lt (or drw)": "perdeu (ou empatou) para",
            "drw (or lt)": "empatou com (ou perdeu para)"}
    grupos = defaultdict(list)
    for x in sem:
        if x["tipo"] == "-" and not x["obs"]:
            grupos["-"].append(x)
            continue
        grupos["outros"].append(x)
    pre = f"{fase}: " if fase else ""
    for x in grupos["outros"]:
        r["obs"].append(f"{pre}{x['mandante']} {nome.get(x['tipo'], x['tipo'])} {x['visitante']}"
                        + (f" ({x['data']})" if x["data"] else "") + (f" [{x['obs'].strip('[] ')}]" if x["obs"] else "")
                        + " (RSSSF, sem placar)")
    if grupos["-"]:
        r["obs"].append(f"{pre}{len(grupos['-'])} jogo(s) da lista da RSSSF sem resultado (\"-\"): "
                        + "; ".join(f"{x['mandante']} x {x['visitante']}" + (f" ({x['data']})" if x["data"] else "")
                                    for x in grupos["-"]))


def corrigir(r: dict, jogos: list[dict]) -> None:
    """As correções com prova (explicacoes.JOGO_CORRIGE)."""
    for j in jogos:
        c = JOGO_CORRIGE.get((r["tp"], j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "mandante", "visitante")}
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da final (2017/18: "[Mark Chargualaf 15, Fook Liao 31, 39, Matthew Robles 90; Gideon Tyquiengco 23,
    Jan Flores 44, 55]"; 2024: "[Simeon Packer, Yaw Boateng, Yvan Tcheugoue; Keyth Ordonez, Michael Castaneda]", sem
    os minutos): os lados separados por ";"; sem fechar com o placar, o texto fica em gols_texto."""
    s = re.sub(r"\s+", " ", j["autores"].strip().strip("[]"))
    lados = s.split(";")
    if len(lados) != 2:
        return [], s
    saida = []
    for clube_, lado, n in ((j["mandante"], lados[0], j["gm"]), (j["visitante"], lados[1], j["gv"])):
        gols, nome = [], None
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z'.\- ]*?[A-Za-z.])?\s*(\d{1,3})?", item)
            if not m or not (m.group(1) or nome):
                return [], s
            nome = m.group(1) or nome
            gols.append({"clube": clube_, "jogador": nome, "minuto": int(m.group(2)) if m.group(2) else None,
                         "acrescimo": None, "tipo": "normal", "fonte": "RSSSF"})
        if len(gols) != n:
            return [], s
        saida += gols
    return saida, ""


def nomes(d: dict) -> list[tuple[str, str]]:
    """(grafia da RSSSF, clube) dos jogos, dos jogos sem placar e das tabelas do trecho (para o nomes_fonte)."""
    s = [(j["nome_m"], j["mandante"]) for j in d["jogos"] + d["anulados"]]
    s += [(j["nome_v"], j["visitante"]) for j in d["jogos"] + d["anulados"]]
    s += [(x["nome"], x["clube"]) for t in d["tabelas"] for x in t]
    return s


def tabela_final(d: dict) -> list[dict]:
    """A tabela final da fase: a última com os números completos e o maior número de clubes."""
    tabs = [t for t in d["tabelas"] if any(x["v"] is not None for x in t)]
    if not tabs:
        return []
    n = max(len(t) for t in tabs)
    return [t for t in tabs if len(t) == n][-1]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0, "art": []}
    if tp in TEXTO_TEMPORADA and TEXTO_TEMPORADA[tp]:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp not in L.FASES:
        if tp not in TEXTO_TEMPORADA:
            r["obs"].append("só o campeão (lista de campeões da RSSSF e da Wikipédia)")
        r["formato"] = "sem a tabela: só o campeão" + (" e o vice" if of.get("vice") else "")
        r["fonte_tabela"] = ""
        r["pv"] = None
        return r
    f, linhas = L.trechos(tp)[0]
    d = F.rsssf_fase(tp, f, linhas)
    jogos = d["jogos"]
    corrigir(r, jogos)
    notas_sem_placar(r, d["sem_placar"])
    if jogos:
        r["fonte_jogos"] = "RSSSF"
    tab = tabela_final(d)
    fora = [x for x in tab if x["fora"]]
    tab = [x for x in tab if not x["fora"]]
    r["n"] = len(tab)
    r["esperados"] = sum(x["jogos"] for x in tab) // 2
    if len(jogos) != r["esperados"]:
        r["difs"].append(f"{len(jogos)} jogos para {r['esperados']} esperados")
    # ogol
    datas = sorted(j["data"] for j in jogos if j["data"])
    og = F.ogol(tp, {j["mandante"] for j in jogos} | {j["visitante"] for j in jogos}, (datas[0], datas[-1]) if datas else None)
    if og:
        conferir_ogol(r, jogos, og)
    # tabela calculada x RSSSF
    calc = tabela(jogos, r["pv"])
    for x in tab:
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        cc = calc.get(x["clube"], {})
        if any(cc.get(k) != v for k, v in pub.items() if v is not None):
            r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    # RSSSF x Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp, {x["clube"] for x in tab})}
    if wt:
        ok = 0
        for x in tab:
            w = wt.get(x["clube"])
            if not w or w["v"] is None:
                continue
            a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
            b = (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"])
            if a != b:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {a} x {b}")
            else:
                ok += 1
        r["conf"]["Wikipédia"] = ok
    conferir_matriz(r, jogos)
    for j in jogos:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    r["jogos"] = jogos
    r["nomes"] = nomes(d)
    r["nomes_ogol"] = [(x[k], x[c]) for x in og for k, c in (("nome_m", "mandante"), ("nome_v", "visitante"))]
    r["clf"], r["pub"] = classificacao(tp, of, tab, r, fora)
    r["fases"] = [(L.LIGA, "liga", "pontos_corridos", "")]
    jg = tab[0]["jogos"] if tab else 0
    turnos = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos", 5: "cinco turnos"}.get(jg // max(r["n"] - 1, 1)) \
        if jg % max(r["n"] - 1, 1) == 0 else ""
    r["formato"] = f"pontos corridos, {r['n']} clubes" + (f", {turnos}" if turnos else "") + \
        (" (abandonada)" if of["sem_campeao"] else "")
    return r


def classificacao(tp: str, of: dict, tab: list, r: dict, fora: list) -> tuple[list, list]:
    camp = of["campeao"]
    fid = L.ARQUIVO[tp][:-5]
    pub = [{"fase": L.LIGA, "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"],
            "fonte": f"RSSSF ({fid}: {x['titulo'] or 'tabela'}" + (f"; \"{x['obs']}\"" if x["fora"] else "") + ")"}
           for x in tab + fora]
    ordem = sorted(tab, key=lambda x: (x["clube"] != camp,))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        caiu = bool(re.search(r"(?i)relegat", x.get("obs") or "")) or x["clube"] in REBAIXADOS.get(tp, {})
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF" + (" (a tabela do abandono)" if of["sem_campeao"] else ""),
                    "observacao": REBAIXADOS.get(tp, {}).get(x["clube"], "")})
    # o clube que desistiu e tem jogos (a RSSSF o põe fora da tabela, "-.NAPA Rovers FC withdrew"): no fim, sem números
    jogaram = {c for j in r["jogos"] for c in (j["mandante"], j["visitante"])}
    for x in fora:
        if x["clube"] in jogaram and x["clube"] not in {c["clube"] for c in clf}:
            clf.append({"posicao": len(clf) + 1, "clube": x["clube"], "situacao": "", "fonte": "RSSSF",
                        "observacao": f"desistiu (RSSSF: \"{x['obs']}\"); fora da tabela"})
    if camp:
        assert clf[0]["clube"] == camp, (tp, clf[0]["clube"], camp)
    return clf, pub


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    """O nome da época (sem o patrocínio): Guam Men's Soccer League até 2012/13 (Budweiser Guam Men's Soccer League de
    2007/08 a 2011/12), Guam Soccer League (Budweiser Soccer League) de 2012/13 a 2019/20, Men's Premier League em
    2022/23, G-League em 2024 e G-League Håya Division de 2025 em diante."""
    if tp >= "2025":
        return f"G-League Håya Division {tp}"
    if tp == "2024":
        return "G-League 2024"
    if tp == "2022/23":
        return "Guam Men's Premier League 2022/23"
    if tp >= "2012/13":
        return f"Guam Soccer League {tp}"
    return f"Guam Men's Soccer League {tp}"


WIKI = wiki_lista()


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [parte2.edicao(o, sys.modules[__name__]) if len(L.FASES.get(o["temporada"], [])) > 1 else edicao(o)
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in ARTILHEIRO_FORA:
            r["obs"].append(f"sem artilheiro (D-75: só com duas fontes que se conferem): {ARTILHEIRO_FORA[r['tp']]}")
        w = WIKI.get(r["tp"])
        if w and clube(w, r["tp"]) != r["of"]["campeao"]:
            r["difs"].append(f"campeão RSSSF x Wikipédia: {r['of']['campeao']} x {w}")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = L.anos(tp)
        if of["campeao"]:
            usados.add(of["campeao"])
        vice = r.get("vice", r["clf"][1]["clube"] if len(r["clf"]) >= 2 else (of.get("vice") or ""))
        if not of["campeao"]:   # 2019/20, abandonada: sem campeão e sem vice
            vice = ""
        if vice:
            usados.add(vice)
        fontes_ed = "lista de campeões (RSSSF)"
        if r["pub"]:
            fontes_ed += "; tabela: RSSSF"
        if r["jogos"]:
            fontes_ed += f"; jogos: {r['fonte_jogos']}"
        if r["conf"].get("ogol"):
            fontes_ed += "; conferência: ogol"
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if (r["jogos"] or r["n"]) and r["pv"] else "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": vice, "co_campeao": "",
                     "fontes": fontes_ed, "observacao": "; ".join(r["obs"])})
        for o, (fn, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": fn, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, confronto direto, saldo de gols" if tipo != "mata_mata" else ""})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (j.get("_fim", 0), ordem_fase[j["fase"]],
                                                   (j["data_ordem"] if "data_ordem" in j else j["data"]) or "9999",
                                                   j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            esp = j.get("esp", "")   # o código do jogo sem placar (parte2.jogos_sem_placar, código comum (a))
            if j.get("ambos"):
                esp = "awd"
            elif j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(dict.fromkeys(obs))})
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
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        conferida = bool(r["pub"]) and bool(r["esperados"]) and len(jogos) >= (r["esperados"] or 0)
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": r.get("tabelas_conferidas", 1 if conferida else 0),
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos e o da lista de campeões; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for o in oficiais:
        if o["campeao"]:
            nomes_fonte[o["campeao"]]["rsssf"].add((o["nome_lista"].split("/")[0].strip(), L.anos(o["temporada"])[0]))
        for nm, c in o["nomes_torneios"]:
            if c in usados:
                nomes_fonte[c]["rsssf"].add((nm, L.anos(o["temporada"])[0]))
    for r in res:
        tp = r["tp"]
        ini = L.anos(tp)[0]
        for nm, c in r.get("nomes", []):
            if c in usados:
                nomes_fonte[c]["rsssf"].add((nm, ini))
        for nm, c in r.get("nomes_ogol", []):
            if c in usados:
                nomes_fonte[c]["ogol"].add((nm, ini))
        for t in F.wiki.tabelas(tp):
            for x in t:
                if x["clube"] in usados:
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
        "slug": "gum-1", "nome": "Campeonato Guamês", "nome_curto": "Guamês", "tipo": "liga", "nivel": 1,
        "pais": "GUM", "pais_nome": "Guam", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Guamês",
        "menu_painel": "Guam · 1ª divisão", "do_painel": "do Campeonato Guamês", "o_painel": "o Campeonato Guamês",
        "observacao": "a Guam Soccer League (G-League; a Håya Division desde 2025), de 1990 a 2026: as 35 edições da lista "
                      "de campeões da RSSSF (34 títulos e 2019/20 abandonada); de 1990 a 1999 só o campeão; de 2000 a 2006 "
                      "a Spring League e a Fall League na mesma edição, com os dados que houver"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "GUM", "nome": "Guam", "confederacao": "AFC"}])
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
        if r["jogos"] or r["difs"] or r["pub"]:
            print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
                  "| difs", len(r["difs"]), r["difs"][:6])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
