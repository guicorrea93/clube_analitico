"""Temporadas da liga do Tajiquistão em fases, pela página da RSSSF: 2022 e 2023 (decisão do Guilherme de 23/12/2026:
as duas fases na mesma edição, como no Kuwait; campeão = 1º do grupo do título). Mecanismo do coleta/kuw-1/parte2.py
(edicao_acumulada), simplificado.

Formato: a fase regular ("Regular Stage": 10 clubes em turno e returno, 18 rodadas) e a fase final ("Final Stage"): os 5
primeiros no grupo do título ("Championship Group") e os 5 últimos no do rebaixamento ("Relegation Group"), em turno
único (4 jogos cada), com os pontos da fase regular: a tabela final de cada grupo da RSSSF soma as duas fases (22 jogos).
Na página de 2022 as duas tabelas dos grupos vêm juntas, antes das rodadas 19 a 22 (os dois grupos na mesma rodada); na
de 2023 cada grupo tem a sua seção, com a tabela e as rodadas. O grupo de cada jogo da fase final sai dos clubes (os dois
na tabela do mesmo grupo).

Classificação: a tabela final do grupo do título (1º ao 5º) e a do grupo do rebaixamento (6º ao 10º), com os números
das duas fases (os da RSSSF). Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele; a da
fase regular contra os jogos dela; RSSSF x ogol; a tabela da fase regular da RSSSF contra a da Wikipédia.

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402
from explicacoes import notas_clube  # noqa: E402

SF1, SF2 = "Fase regular", "Fase final"
GT, GR = "Grupo do título", "Grupo do rebaixamento"
GRUPOS = {"Championship Group": GT, "Relegation Group": GR}
# o trecho de cada fase: do título "ini" (na coluna 0, sem "|": a linha "Regular Stage | Final Stage" é o índice) até a
# primeira linha na coluna 0 em que se acha "fim" (a copa tem o patrocinador na frente: "Parimatch Jomi Toçikiston 2023")
FASES: dict[str, list[dict]] = {
    tp: [{"fase": SF1, "ini": "Regular Stage", "fim": r"^Final Stage\s*$"},
         {"fase": SF2, "ini": "Final Stage", "fim": r"(?i)^(top ?scorers|preliminary round|about this document)|\bjomi\b|"
                                                    r"\bcup\b|superjomi|ligai jakumi"}]
    for tp in ("2022", "2023")
}


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        i = next(k for k in range(de, len(linhas)) if linhas[k].strip() == f["ini"] and not linhas[k][:1].isspace())
        j = next(k for k in range(i + 1, len(linhas)) if re.search(f["fim"], linhas[k]) and not linhas[k][:1].isspace())
        saida.append((f, linhas[i:j]))
        de = j
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict) -> dict[str, list[dict]]:
    """grupo -> a última tabela do grupo no trecho (a final; as tabelas vêm repetidas no fim)."""
    cab, g = {}, ""
    for k, l in enumerate(trecho, 1):
        if l.strip() in GRUPOS and not l[:1].isspace():
            g = GRUPOS[l.strip()]
        cab[k] = g
    saida: dict[str, dict[str, dict]] = {}
    for x in p["tabelas"]:
        saida.setdefault(cab[x["_linha"]], {})[x["nome"]] = x   # a repetida fica por cima (a última)
    return {gr: F._com_clube(sorted(t.values(), key=lambda y: y["pos"] or 99), tp) for gr, t in saida.items()}


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {SF1: 0, SF2: 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[str, str, list[dict]]] = []   # (fase, grupo, tabela)
    for f, trecho in _trechos(tp):
        p = L.pagina(tp, trecho)
        tabs = _tabelas(tp, trecho, p)
        if f["fase"] == SF1:
            finais.append((SF1, "", tabs[""]))
        else:
            finais += [(SF2, g, tabs[g]) for g in (GT, GR)]
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        for j in F.rsssf_jogos(tp, p, todos=True):
            if f["fase"] == SF2:
                gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
                if len(gs) != 1 or None in gs:
                    r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                    continue
                j.update(fase=SF2, grupo=gs.pop())
            else:
                j.update(fase=SF1, grupo="")
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][2])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][2]}
    for fase, grupo, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == SF1 or j["grupo"] == grupo] if grupo else \
            [j for j in r["jogos"] if j["fase"] == SF1]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if grupo else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == fase and j["grupo"] == grupo)
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{fase}{' ' + grupo if grupo else ''}: {nf} jogos para {esp} esperados")
        calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
        for x in tab:
            cc = calc.get(x["clube"], {})
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            if any(cc.get(k) != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {fase} {grupo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
            r["pub"].append({"fase": fase, "grupo": grupo, "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {fase}{', ' + grupo if grupo else ''})"})
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    # a tabela da fase regular da RSSSF x a da Wikipédia (a primeira do artigo)
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    for x in finais[0][2]:
        w = wt.get(x["clube"])
        if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            r["difs"].append(f"tabela RSSSF x Wikipédia (fase regular), {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} "
                             f"{x['gp']}-{x['gc']} x {w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    # placares RSSSF x ogol (o jogo casado pelo par de clubes e pela data mais perto)
    og = [F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"], o["data"],
                  "ogol", f"ogol:{o['id']}") for o in F._ogol_bruto(tp) if o.get("gols_mandante") is not None]
    if og:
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
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    camp = of["campeao"]
    for i, (grupo, x) in enumerate([(g, x) for _, g, tab in finais[1:] for x in tab], 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": "; ".join([grupo.lower(), *notas_clube(tp, x["clube"])])})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][2]), len(finais[2][2])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o do rebaixamento ({n1 + 1}º ao {n1 + n2}º), pelas "
                    "tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [(SF1, "liga", "pontos_corridos", ""), (SF2, "grupos", "pontos_corridos", 2)]
    turno = "turno e returno" if (finais[1][2][0]["jogos"] - finais[0][2][0]["jogos"]) == 2 * (n1 - 1) else "turno único"
    r["formato"] = (f"fase regular em turno e returno ({len(finais[0][2])} clubes), fase final em dois grupos (título, "
                    f"{n1} clubes; rebaixamento, {n2}) em {turno}, com os pontos da fase regular")
    return r
