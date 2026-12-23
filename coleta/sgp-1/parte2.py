"""Temporadas da liga de Singapura em fases, pela página da RSSSF (mecanismo copiado do coleta/vie-1/parte2.py):

- 1996 (SERIES, edicao_series): duas séries em pontos corridos com ida e volta, a Tiger Beer Series (rodadas 1 a 14) e a
  Pioneer Series (rodadas 15 a 28), cada uma com a sua tabela, e a final entre os vencedores das duas ("Championship
  Playoff", 09/11/1996: Singapore Armed Forces 1-2 Geylang United). Classificação: o campeão e o vice pela final; do 3º
  em diante, a soma das duas séries (pontos, saldo, gols pró; nem a RSSSF nem a Wikipédia dão uma tabela geral);
- 2013 e 2014 (ACUMULADAS, edicao_acumulada): a fase regular em turno e returno (22 rodadas, 12 clubes) e depois os 6
  primeiros no Championship Playoff e os 6 últimos no Relegation Playoff, cada um em turno único (5 rodadas), com os
  pontos da fase regular; a tabela final de cada grupo da RSSSF soma as duas fases. Classificação: o grupo do título (1º
  ao 6º) e o do rebaixamento (7º ao 12º).

Cada fase tem o trecho da página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"), lido com
ler_rsssf.pagina(tp, trecho).

Uso: chamado pelo importar.py (edicao_series(of, I) e edicao_acumulada(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402

SERIES: dict[str, list[dict]] = {
    "1996": [{"fase": "Primeira série", "grupo": "", "ini": "First Stage (Tiger Beer Series)", "fim": "Second Stage",
              "nome_fonte": "Tiger Beer Series"},
             {"fase": "Segunda série", "grupo": "", "ini": "Second Stage", "fim": "Topscorer", "nome_fonte": "Pioneer Series"},
             {"fase": "Final", "grupo": "", "ini": "Championship Playoff", "fim": "Champions:", "nome_fonte": "Championship Playoff"}],
}
ACUMULADAS: dict[str, list[dict]] = {
    tp: [{"fase": "Primeira fase", "grupo": "", "ini": "Regular Stage", "fim": "Championship Playoff"},
         {"fase": "Segunda fase", "grupo": "Grupo do título", "ini": "Championship Playoff", "fim": "Relegation Playoff"},
         {"fase": "Segunda fase", "grupo": "Grupo do rebaixamento", "ini": "Relegation Playoff", "fim": "Singapore Cup"}]
    for tp in ("2013", "2014")
}


def _trechos(tp: str, fases_: list[dict]) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict) -> list[list[dict]]:
    """As tabelas do trecho, na ordem (a última é a final)."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
        # a mesma tabela: só linhas de separação ("- - -", "-----") entre as duas linhas
        entre = trecho[ant[-1]["_linha"]:x["_linha"] - 1] if ant else []
        if ant and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and (x["pos"] != 1 or x.get("empatado")):
            ant.append(x)
        else:
            blocos.append([x])
    return [F._com_clube(t, tp) for t in blocos]


def _conf_ogol(r: dict, tp: str, I) -> None:
    """Placares RSSSF x ogol (todas as fases do calendário do ogol)."""
    og = [F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"], o["data"],
                  "ogol", f"ogol:{o['id']}") for o in F._ogol_bruto(tp) if o.get("gols_mandante") is not None]
    if not og:
        return
    outro = I.casar(r["jogos"], og)
    ok = dif = 0
    for j in r["jogos"]:
        x = outro.get(id(j))
        if x and not j.get("awd"):
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
    r["conf"]["ogol"] = (ok, dif)


def _autores(r: dict, I) -> None:
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt


def _base(of: dict, I, ordem: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": ordem}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    return r


def _confere(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int, I) -> None:
    calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def edicao_series(of: dict, I) -> dict:
    """1996 (SERIES): as duas séries em pontos corridos e a final. Classificação: o campeão e o vice pela final; do 3º em
    diante pela soma das duas séries."""
    tp = of["temporada"]
    r = _base(of, I, {f["fase"]: k for k, f in enumerate(SERIES[tp])})
    fid = L.ARQUIVO[tp][:-5]
    tabs: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, SERIES[tp]):
        p = L.pagina(tp, trecho)
        js = F.rsssf_jogos(tp, p, todos=True)
        for j in js:
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
        tt = _tabelas(tp, trecho, p)
        if tt:
            tabs.append((f, tt[-1]))
    pv = I.pontos_vitoria(tabs[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    for f, tab in tabs:
        js = [j for j in r["jogos"] if j["fase"] == f["fase"]]
        esp = sum(x["jogos"] for x in tab) // 2
        esperados += esp
        n_conf += min(len(js), esp)
        if len(js) != esp:
            r["difs"].append(f"{f['fase']}: {len(js)} jogos para {esp} esperados")
        _confere(r, f["fase"], tab, js, pv, I)
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                             "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['nome_fonte']})"})
    finais = [j for j in r["jogos"] if j["fase"] == "Final"]
    esperados += len(finais)
    n_conf += len(finais)
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    _conf_ogol(r, tp, I)
    _autores(r, I)
    soma: dict[str, dict] = {}
    for _, tab in tabs:
        for x in tab:
            s = soma.setdefault(x["clube"], {"clube": x["clube"], "jogos": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "pontos": 0})
            for k in ("jogos", "v", "e", "d", "gp", "gc", "pontos"):
                s[k] += x[k]
    camp = of["campeao"]
    final = finais[0] if finais else None
    vice = None
    if final:
        vice = final["visitante"] if final["mandante"] == camp else final["mandante"]
    topo = [c for c in (camp, vice) if c]
    resto = sorted((s for c, s in soma.items() if c not in topo), key=lambda s: (-s["pontos"], -(s["gp"] - s["gc"]), -s["gp"]))
    for i, s in enumerate([soma[c] for c in topo] + resto, 1):
        r["clf"].append({"posicao": i, "clube": s["clube"], "jogos": s["jogos"], "vitorias": s["v"], "empates": s["e"],
                         "derrotas": s["d"], "gols_pro": s["gp"], "gols_contra": s["gc"], "pontos": s["pontos"],
                         "ajuste_pontos": "", "situacao": "campeao" if s["clube"] == camp else "",
                         "fonte": "RSSSF (a soma das tabelas das duas séries; o 1º e o 2º pela final)",
                         "observacao": "campeão (venceu a final)" if s["clube"] == camp else
                         "vice (perdeu a final)" if s["clube"] == vice else ""})
    r["obs"].append("classificação: o campeão e o vice pela final; do 3º em diante, a soma das duas séries (a RSSSF e a "
                    "Wikipédia não dão uma tabela geral); os números são os das duas séries, sem a final")
    r["n"] = len(r["clf"])
    r["fases"] = [(f["fase"], "liga", "pontos_corridos", "") for f, _ in tabs] + [("Final", "mata_mata", "jogo_unico", "")]
    r["formato"] = (f"duas séries em pontos corridos ({len(tabs[0][1])} clubes, ida e volta em cada uma; Tiger Beer Series "
                    f"e Pioneer Series) e final entre os vencedores das séries")
    return r


def edicao_acumulada(of: dict, I) -> dict:
    """2013 e 2014 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos acumulados. Classificação:
    a tabela final do grupo do título e a do grupo do rebaixamento, com os números das duas fases (os da RSSSF).
    Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = _base(of, I, {"Primeira fase": 0, "Segunda fase": 1})
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        tab = _tabelas(tp, trecho, p)[-1]   # a última do trecho: a final
        finais.append((f, tab))
        for j in F.rsssf_jogos(tp, p, todos=True):
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == "Primeira fase" or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == "Primeira fase"]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        _confere(r, f"{f['fase']} {f['grupo']}".strip(), tab, js, pv, I)
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['fase']}{', ' + f['grupo'] if f['grupo'] else ''})"})
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    _conf_ogol(r, tp, I)
    _autores(r, I)
    camp = of["campeao"]
    for i, (f, x) in enumerate([(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)], 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": f["grupo"].lower()})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o do rebaixamento ({n1 + 1}º ao {n1 + n2}º), pelas "
                    "tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), ("Segunda fase", "grupos", "pontos_corridos", 2)]
    r["formato"] = (f"primeira fase em turno e returno ({len(finais[0][1])} clubes), segunda fase em dois grupos em turno "
                    f"único (título, {n1} clubes; rebaixamento, {n2}) com os pontos da primeira")
    return r
