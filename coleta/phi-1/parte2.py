"""Temporadas da PFL em fases, pela página da RSSSF. Cópia adaptada do coleta/cam-1/parte2.py (o mesmo mecanismo: o
trecho de cada fase, do título "ini" até o título "fim", lido com ler_rsssf.pagina(tp, linhas)); aqui os títulos são
procurados só dentro do trecho da PFL (ler_rsssf.trecho).

Dois tipos:
- FASES (edicao): 2017, a fase regular ("Primeira fase", em quatro turnos, 8 clubes) e a Final Series dos 4 primeiros
  (semifinais em ida e volta, disputa do 3º lugar e final, em jogo único). O campeão é o da final (o Ceres-Negros, hoje
  United City; escopo de 23/12/2026). Classificação: final, 3º lugar e depois a fase regular, pela posição; os números
  são os da fase regular (sem o playoff). O 1º da fase regular (o Meralco Manila, hoje Loyola) vai na observação;
- ACUMULADAS (edicao_acumulada): 2025/26, a fase regular (turno e returno, 11 clubes) e depois os 6 primeiros na
  Final Series ("Grupo do título") e os 5 últimos no grupo de classificação ("Grupo de classificação"), cada um em
  turno único, com os pontos da fase regular (a tabela final de cada grupo da RSSSF soma as duas fases: 25 e 24
  jogos). Classificação: a tabela final do grupo do título (1º ao 6º) e a do grupo de classificação (7º ao 11º). Os
  jogos dos grupos foram todos no Rizal Memorial Stadium ("all matches at Rizal Memorial Stadium, Manila City").

Uso: chamado pelo importar.py (edicao(of, I) e edicao_acumulada(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402

PF, SF, TL, FI = "Primeira fase", "Semifinais", "Disputa do 3º lugar", "Final"
SEG = "Segunda fase"
FASES: dict[str, list[dict]] = {
    "2017": [{"fase": PF, "tipo": "liga", "ini": "Regular Stage", "fim": "Knockout Stage"},
             {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
             {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
             {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": None}],
}
ACUMULADAS: dict[str, list[dict]] = {
    "2025/26": [{"fase": PF, "grupo": "", "ini": "Regular Stage", "fim": "Final Series"},
                {"fase": SEG, "grupo": "Grupo do título", "ini": "Final Series", "fim": "Classification Group",
                 "nome_fonte": "Final Series"},
                {"fase": SEG, "grupo": "Grupo de classificação", "ini": "Classification Group", "fim": None,
                 "nome_fonte": "Classification Group"}],
}
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _trechos(tp: str, fases_: list[dict]) -> list[tuple[dict, list[str]]]:
    linhas = L.trecho(tp)
    saida, de = [], 0
    for f in fases_:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"])) if f["fim"] else len(linhas)
        saida.append((f, linhas[i:j]))
        de = j
    return saida


def _final(tp: str, p: dict) -> list[dict]:
    """A última tabela do trecho (a final; a RSSSF repete a tabela no começo e no fim)."""
    blocos = F.rsssf_tabelas(tp, p)
    return blocos[-1] if blocos else []


def _local_do_trecho(js: list[dict], trecho: list[str]) -> None:
    """O estádio da nota da fase ("NB: ... all matches at Rizal Memorial Stadium, Manila City") nos jogos sem ele."""
    m = re.search(r"all matches at ([^,\n]+),\s*([A-Za-z ]+?)(?:\s+City)?\s*$", " ".join(l.strip() for l in trecho[:6]), re.M)
    if not m:
        return
    for j in js:
        if not j["estadio"]:
            j["estadio"], j["cidade"] = m.group(1).strip(), m.group(2).strip()


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for j in F.rsssf_jogos(tp, p):
        txt = f"{j['obs_fonte']} {j['autores']}"
        perna = 1 if re.match(r"(?i)^first legs?", j["secao"]) else 2 if re.match(r"(?i)^second legs?", j["secao"]) else None
        pen = PEN.search(txt)
        j.update(fase=f["fase"], perna=perna, rodada=None, prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", txt)))
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        saida.append(j)
    return saida


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "#")]
    fid = L.ARQUIVO[tp][:-5]
    liga_f, tab = None, []
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp, FASES[tp])):
        p = L.pagina(tp, trecho)
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        liga_f = f
        tab = _final(tp, p)
        clubes = {x["clube"] for x in tab}
        for j in F.rsssf_jogos(tp, p):
            if not {j["mandante"], j["visitante"]} <= clubes:
                r["difs"].append(f"{f['fase']}: jogo de clube fora da tabela {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo="")
            r["jogos"].append(j)
        pv = I.pontos_vitoria(tab) or 3
        r["pv"] = pv
        esp = sum(x["jogos"] for x in tab) // 2
        js = [j for j in r["jogos"] if j["fase"] == f["fase"]]
        esperados += esp
        n_conf += min(len(js), esp)
        if len(js) != esp:
            r["difs"].append(f"{f['fase']}: {len(js)} jogos para {esp} esperados")
        I.confere_tabela(r, f["fase"], tab, js, pv)
    r["esperados"], r["n_conf"] = esperados or None, n_conf
    r["esperados_total"] = (esperados + sum(1 for j in r["jogos"] if j["fase"] != liga_f["fase"])) if esperados else None
    I.mando_ogol_wiki(r, r["jogos"], F.ogol(tp), tp)
    I.conferir(r["jogos"], F.ogol(tp), "ogol", r)
    I.conferir(r["jogos"], F.transfermarkt(tp), "transfermarkt", r)
    I.conf_wiki(r, r["jogos"], tp)
    I.conf_tabela_wiki(r, tab, F.wiki_tabela(tp))
    I.autores_todos(r["jogos"])
    r["clf"], r["pub"] = classificacao(tp, of, liga_f, tab, r, I)
    r["n"] = len(r["clf"])
    r["fases"] = fases(tp, r["jogos"])
    r["formato"] = (f"primeira fase em quatro turnos ({len(tab)} clubes) e Final Series dos 4 primeiros (semifinais em "
                    "ida e volta, disputa do 3º lugar e final)")
    return r


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado e
    pelos pênaltis da volta."""
    if not js:
        return None
    js = sorted(js, key=lambda j: (j.get("perna") or 0, j["data"] or ""))
    a, b = js[0]["mandante"], js[0]["visitante"]
    if len(js) == 1:
        v = I.vencedor(js[0])
        return (v, b if v == a else a) if v else None
    ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["mandante"] == a else j["gm"] for j in js)
    if ga != gb:
        return (a, b) if ga > gb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None:
        v = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
        return v, b if v == a else a
    return None


def classificacao(tp: str, of: dict, liga_f: dict, tab: list[dict], r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}
    pos_liga = {x["clube"]: k for k, x in enumerate(tab)}

    def series(fase: str) -> list[list[dict]]:
        por = defaultdict(list)
        for j in jogos:
            if j["fase"] == fase:
                por[frozenset((j["mandante"], j["visitante"]))].append(j)
        return list(por.values())

    for fase, nomes in ((FI, ("campeão (venceu a final)", "vice (perdeu a final)")),
                        (TL, ("3º lugar (venceu a disputa do 3º lugar)", "4º lugar (perdeu a disputa do 3º lugar)"))):
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res:
                for c, nome in zip(res, nomes):
                    if c not in topo:
                        topo.append(c)
                        notas[c] = nome
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
    fonte_pub = f"RSSSF ({L.ARQUIVO[tp][:-5]}: Regular Stage, Final Table)"
    pub = [{"fase": liga_f["fase"], "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub} for x in tab]
    ordem = list(topo) + [x["clube"] for x in sorted(tab, key=lambda x: pos_liga[x["clube"]]) if x["clube"] not in topo]
    linha = {x["clube"]: x for x in tab}
    clf = []
    for i, c in enumerate(ordem, 1):
        x = linha[c]
        ajuste = ""
        pv = r["pv"]
        if pv and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        obs = [notas[c]] if c in notas else []
        obs.append(f"{x['pos']}º na primeira fase")
        clf.append({"posicao": i, "clube": c, "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": "campeao" if camp and c == camp else "",
                    "fonte": "RSSSF (a ordem pela Final Series e pela primeira fase; os números da primeira fase)",
                    "observacao": "; ".join(obs)})
    lider = tab[0]["clube"] if tab else None
    r["obs"].append("classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, "
                    "pela posição; os números são os da primeira fase (sem a Final Series)" +
                    (f"; o 1º da primeira fase foi o {lider}" if lider and lider != camp else ""))
    return clf, pub


def fases(tp: str, jogos: list) -> list[tuple]:
    saida = []
    for f in FASES[tp]:
        js = [j for j in jogos if j["fase"] == f["fase"]]
        if f["tipo"] == "liga":
            saida.append((f["fase"], "liga", "pontos_corridos", ""))
        elif js:
            saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


def edicao_acumulada(of: dict, I) -> dict:
    """ACUMULADAS: a fase regular e a segunda fase em dois grupos com os pontos acumulados. Classificação: a tabela
    final do grupo do título e a do grupo de classificação, com os números das tabelas da RSSSF (somam as duas fases).
    Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {PF: 0, SEG: 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "#")]
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        finais.append((f, _final(tp, p)))
        js = F.rsssf_jogos(tp, p)
        _local_do_trecho(js, trecho)
        for j in js:
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == PF or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == PF]
        clubes = {x["clube"] for x in tab}
        js = [j for j in js if {j["mandante"], j["visitante"]} & clubes]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        I.confere_tabela(r, f"{f['fase']} {f['grupo']}".strip(), tab, js, pv)
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f.get('nome_fonte') or 'Regular Stage'}, Final Table)"})
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    I.mando_ogol_wiki(r, r["jogos"], F.ogol(tp), tp)
    I.conferir(r["jogos"], F.ogol(tp), "ogol", r)
    I.conferir(r["jogos"], F.transfermarkt(tp), "transfermarkt", r)
    I.conf_wiki(r, r["jogos"], tp)
    # as tabelas da Wikipédia (a fase regular e as finais dos dois grupos) x a tabela da RSSSF do mesmo clube com o mesmo
    # número de jogos
    linhas_de = defaultdict(list)
    for f, tab in finais:
        for x in tab:
            linhas_de[x["clube"]].append((f, x))
    n_wiki = n_dif = 0
    for wt in F.wiki_tabelas(tp):
        for w in wt:
            par = next(((f, x) for f, x in linhas_de.get(w["clube"], []) if x["jogos"] == w["jogos"]), None)
            if not par:
                continue
            f, x = par
            n_wiki += 1
            if (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                n_dif += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia ({f['grupo'].lower() or 'fase regular'}), {x['clube']}: "
                                 f"{x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x {w['jogos']} "
                                 f"{w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if n_wiki:
        r["conf"]["tabela da Wikipédia"] = (n_wiki - n_dif, n_dif)
    I.autores_todos(r["jogos"])
    camp = of["campeao"]
    linhas = [(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)]
    for i, (f, x) in enumerate(linhas, 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": f["grupo"].lower() + f" ({regular_pos(finais, x['clube'])}º na fase regular)"})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o de classificação ({n1 + 1}º ao {n1 + n2}º), pelas "
                    "tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [(PF, "liga", "pontos_corridos", ""), (SEG, "grupos", "pontos_corridos", 2)]
    r["formato"] = (f"primeira fase em turno e returno ({len(finais[0][1])} clubes), segunda fase em dois grupos em turno "
                    f"único (título, {n1} clubes; classificação, {n2}) com os pontos da primeira")
    return r


def regular_pos(finais: list, c: str) -> int | str:
    return next((x["pos"] for x in finais[0][1] if x["clube"] == c), "?")
