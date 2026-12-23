"""As edições em fases da liga do Nepal: 2004, 2012/13 e 2013/14, a primeira fase e a Super League com os pontos levados.

- 2004 (RSSSF nepal04: "First Stage" e "Super League"): 13 clubes em turno único (o Boys Sports Club boicotou; o Sahara
  Club de Pokhara e o Biratnagar FC foram convidados e não entraram); os 6 primeiros jogaram a Super League em turno
  único, com os pontos e os números da primeira fase ("Final Table" da Super League: 17 jogos = 12 + 5); o último caiu.
- 2012/13 (nepal2013: "Regular Stage" e "Super League"): 16 clubes em turno único; os 8 primeiros na Super League, em
  turno único, com os números levados ("Table at start" com os 15 jogos; "Final Table" com os 22); os 3 últimos caíram.
- 2013/14 (nepal2014): 13 clubes em turno único; os 6 primeiros na Super League (17 jogos = 12 + 5); 2 caíram.
Classificação: a tabela final da Super League e, depois, os outros clubes pela primeira fase (como as Maldivas, mdv-1).
Conferência: a primeira fase pelos jogos dela; a Super League pelos jogos dos clubes dela nas duas fases (a primeira
fase inteira de cada um, com os adversários que não passaram, e a Super League).

Uso: edicao(of, importar) -> o mesmo dicionário de importar.edicao.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402

PRIMEIRA = {"2004": "First Stage", "2012/13": "Regular Stage", "2013/14": "Regular Stage"}
FASE = {"First Stage": "Primeira fase", "Regular Stage": "Primeira fase", "Super League": "Super League"}
ORDEM_FASE = {"Primeira fase": 0, "Super League": 1}
TEXTO = {
    "2004": "primeira fase com 13 clubes em turno único (o Boys Sports Club boicotou a liga; o Sahara Club, de Pokhara, e o "
            "Biratnagar FC foram convidados e não entraram) e Super League dos 6 primeiros, em turno único, com os pontos "
            "e os números da primeira fase; o último da primeira fase (Kathmandu Club) caiu; todos os jogos no Dasharath, "
            "em Kathmandu",
    "2012/13": "primeira fase (\"Regular Stage\") com 16 clubes em turno único e Super League dos 8 primeiros, em turno "
               "único, com os números da primeira fase levados; os 3 últimos caíram",
    "2013/14": "primeira fase (\"Regular Stage\") com 13 clubes em turno único e Super League dos 6 primeiros, em turno "
               "único, com os números da primeira fase levados; os 2 últimos caíram (o Ranipokhari perdeu 3 pontos por não "
               "jogar a Ncell Cup)",
}


def _pub(x: dict) -> dict:
    return {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"]}


def edicao(of: dict, imp) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0,
         "ordem_fase": ORDEM_FASE, "art": []}
    r["obs"].append(TEXTO[tp])
    imp.notas(r)
    p = ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    jogos = F.rsssf_jogos(tp, p)
    for j in jogos:
        j["fase"] = FASE[j["secao"]]
        if j["autores"]:
            j["gols"], j["gols_texto"] = imp.autores(j)
    imp.corrigir(r, jogos)
    r["jogos"] = jogos
    t1 = F.rsssf_tabela(tp, "Final Table", PRIMEIRA[tp])
    t2 = F.rsssf_tabela(tp, "Final Table", "Super League")
    j1 = [j for j in jogos if j["fase"] == "Primeira fase"]
    j2 = [j for j in jogos if j["fase"] == "Super League"]
    jogos_1 = {x["clube"]: x["jogos"] for x in t1}
    esp1 = sum(x["jogos"] for x in t1) // 2
    esp2 = sum(x["jogos"] - jogos_1[x["clube"]] for x in t2) // 2
    r["esperados"] = esp1 + esp2
    for nome, js, esp in (("Primeira fase", j1, esp1), ("Super League", j2, esp2)):
        if len(js) != esp:
            r["difs"].append(f"{nome}: {len(js)} jogos para {esp} esperados")
    # a tabela calculada x a da RSSSF: a primeira fase pelos jogos dela; a Super League pelos jogos dos clubes dela
    calc1 = imp.tabela([dict(j, fase="Liga") for j in j1], 3)
    calc2 = imp.tabela([dict(j, fase="Liga") for j in j1 + j2], 3)
    for nome, tab, calc in (("primeira fase", t1, calc1), ("Super League", t2, calc2)):
        for x in tab:
            cc = calc.get(x["clube"], {})
            if any(cc.get(k) != v for k, v in _pub(x).items()):
                r["difs"].append(f"tabela, {nome}, {x['clube']}: RSSSF {_pub(x)}, jogos { {k: cc.get(k) for k in _pub(x)} }")
    for nome, tab in (("Primeira fase", t1), ("Super League", t2)):
        for x in tab:
            r["pub"].append({"fase": nome, "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                             "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {PRIMEIRA[tp] if nome == 'Primeira fase' else 'Super League'}, "
                                      f"Final Table)"})
    # RSSSF x Wikipédia: cada tabela da RSSSF com a da Wikipédia dos mesmos clubes e dos mesmos jogos
    iguais = difs_w = 0
    for nome, tab in (("primeira fase", t1), ("Super League", t2)):
        jt = {x["clube"]: x["jogos"] for x in tab}
        wt = next((w for w in F.wiki.tabelas(tp) if {x["clube"]: x["jogos"] for x in w} == jt), None)
        if not wt:
            continue
        wd = {x["clube"]: x for x in wt}
        for x in tab:
            w = wd[x["clube"]]
            if (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                difs_w += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia, {nome}, {x['clube']}: {x['v']}-{x['e']}-{x['d']} "
                                 f"{x['gp']}-{x['gc']} x {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
            else:
                iguais += 1
    if iguais or difs_w:
        r["conf"]["Wikipédia"] = iguais
    # classificação: a Super League e, depois, os outros pela primeira fase
    no2 = {x["clube"] for x in t2}
    # a ordem da Super League pelos pontos (2012/13: a RSSSF põe o Ranipokhari, com 30, em 7º e o Nepal Police, com 32,
    # em 8º; a Wikipédia dá o Nepal Police em 7º)
    t2_ord = sorted(t2, key=lambda x: (-x["pontos"], -(x["gp"] - x["gc"]), -x["gp"]))
    if [x["clube"] for x in t2_ord] != [x["clube"] for x in t2]:
        trocas = [f"{x['clube']} ({x['pontos']} pontos) em {x['pos']}º" for x, y in zip(t2, t2_ord) if x is not y]
        r["obs"].append("a tabela final da Super League da RSSSF não está na ordem dos pontos (" + ", ".join(trocas)
                        + "); a classificação segue os pontos, como a Wikipédia")
    t2 = t2_ord
    ordem = [(x, "Super League") for x in t2] + [(x, "primeira fase") for x in t1 if x["clube"] not in no2]
    assert ordem[0][0]["clube"] == of["campeao"], (tp, ordem[0][0]["clube"], of["campeao"])
    for i, (x, onde) in enumerate(ordem, 1):
        ajuste = ""
        if x["pontos"] != 3 * x["v"] + x["e"]:
            ajuste = x["pontos"] - (3 * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        caiu = "relegat" in (x.get("obs") or "").lower()
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste, "situacao": "campeao" if i == 1 else "rebaixado" if caiu else "",
                         "fonte": f"RSSSF ({fid}: a Super League com os números levados; depois os outros pela primeira "
                                  "fase)", "observacao": "" if onde == "Super League" else "não passou da primeira fase"})
    r["n"] = len(t1)
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), ("Super League", "liga", "pontos_corridos", "")]
    r["formato"] = (f"primeira fase ({len(t1)} clubes, turno único) e Super League ({len(t2)} clubes, turno único, com os "
                    "pontos levados)")
    return r
