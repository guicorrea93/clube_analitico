"""Temporadas da liga de Taipé Chinesa em fases, pela página da RSSSF (escrito para esta liga, no molde do parte2.py do
coleta/bhr-1/ e do edicao_acumulada do coleta/sgp-1/).

- 2010 (City A-League): primeira fase em turno único com 9 clubes ("Regular Stage"); os 6 primeiros na fase final
  ("Championship Playoff", turno único) com os números da primeira fase ("Table at start"). Classificação: a tabela
  final da fase final (13 jogos, 1º ao 6º) e os 7º a 9º da primeira fase.
- 2014 (National Urban League): primeira e segunda fases em turno único, 8 clubes; o Taipower ganhou as duas e foi campeão
  sem a final ("As Taipower won both stages, they automatically are champions"). Classificação: a tabela somada da RSSSF
  ("Aggregate Table"). O classificatório de maio fica fora.
- 2015/16 (National Urban League): o torneio de outono de 2015 e o de primavera de 2016, em turno único com 8 clubes; o
  campeão é o 1º da tabela somada ("Aggregate Table 2015/16"), a classificação. O classificatório fica fora.
- 2017 (a 2016/17 da RSSSF, a 1ª Taiwan Football Premier League): fase regular em quatro turnos (28 rodadas, 8 clubes);
  final de ida e volta entre os dois primeiros (o Tatung campeão pelo gol fora: 1-1 em Kaohsiung e 0-0 em Taipei) e
  disputa do 3º lugar de ida e volta (com prorrogação na volta). Classificação: final, 3º lugar e depois a fase regular,
  com os números da fase regular. O classificatório de 2016 e a "Qualification Playoff" de janeiro de 2018 ficam fora.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("liga", "acumulada", "agregada" ou "mata_mata") e
o trecho da página (do título "ini" até o título "fim", regex sobre a linha sem os espaços; as linhas de índice com "|"
não contam; "fim" None é o fim da página).

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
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
from explicacoes import rebaixamento  # noqa: E402

TL, FI = "Disputa do 3º lugar", "Final"
FASES: dict[str, list[dict]] = {
    "2010": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": r"^Regular Stage$", "fim": r"^Championship Playoff$"},
        {"fase": "Fase final", "tipo": "acumulada", "ini": r"^Championship Playoff$", "fim": None},
    ],
    "2014": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": r"^First Stage$", "fim": r"^Second Stage$"},
        {"fase": "Segunda fase", "tipo": "liga", "ini": r"^Second Stage$", "fim": r"^Championship Final$"},
        {"fase": "Tabela somada", "tipo": "agregada", "ini": r"^Aggregate Table:?$", "fim": None},
    ],
    "2015/16": [
        {"fase": "Torneio de outono (2015)", "tipo": "liga", "ini": r"^Fall League 2015$", "fim": r"^Spring League 2016$"},
        {"fase": "Torneio de primavera (2016)", "tipo": "liga", "ini": r"^Spring League 2016$", "fim": r"^Aggregate Table"},
        {"fase": "Tabela somada", "tipo": "agregada", "ini": r"^Aggregate Table 2015/16$", "fim": None},
    ],
    "2017": [
        {"fase": "Fase regular", "tipo": "liga", "ini": r"^Regular Stage$", "fim": r"^Playoff Stage$"},
        {"fase": TL, "tipo": "mata_mata", "ini": r"^Third Place Playoff$", "fim": r"^Championship Final$"},
        {"fase": FI, "tipo": "mata_mata", "ini": r"^Championship Final$", "fim": r"^Qualification Playoff$"},
    ],
}
FORMATO = {
    "2010": "primeira fase em turno único (9 clubes) e fase final dos 6 primeiros em turno único, com os números da primeira",
    "2014": "primeira e segunda fases em turno único (8 clubes); o vencedor das duas é o campeão (sem a final); a classificação "
            "pela tabela somada",
    "2015/16": "torneio de outono (2015) e de primavera (2016) em turno único (8 clubes); a classificação pela tabela somada",
    "2017": "fase regular em quatro turnos (8 clubes, 28 rodadas), final e disputa do 3º lugar em ida e volta",
}


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    ok = lambda k, rx: bool(re.search(rx, linhas[k].strip())) and "|" not in linhas[k]
    for f in FASES[tp]:
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next((k for k in range(i + 1, len(linhas)) if ok(k, f["fim"])), None) if f["fim"] else None
        if f["fim"] and j is None:
            raise SystemExit(f"{tp}: o fim do trecho {f['fase']!r} não foi achado ({f['fim']})")
        saida.append((f, linhas[i:j if j is not None else len(linhas)]))
        de = i + 1
    return saida


def _tabelas(tp: str, p: dict) -> list[list[dict]]:
    """As tabelas do trecho, na ordem (uma nova quando a posição volta a 1)."""
    return [F.com_clube(t, tp) for t in F._blocos(tp, p)]


def _mata_mata(tp: str, f: dict, p: dict) -> list[dict]:
    saida = []
    for j in F.rsssf_jogos(tp, p):
        perna = 1 if re.match(r"(?i)^first leg", j["secao"]) else 2 if re.match(r"(?i)^second leg", j["secao"]) else None
        j.update(fase=f["fase"], perna=perna, rodada=None)
        saida.append(j)
    return saida


def _serie(js: list[dict]) -> tuple[str, str, str] | None:
    """(vencedor, perdedor, como) do confronto de ida e volta: pelo agregado e, no empate, pelos gols fora."""
    if not js:
        return None
    a, b = js[0]["mandante"], js[0]["visitante"]
    ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["mandante"] == a else j["gm"] for j in js)
    if ga != gb:
        return ((a, b) if ga > gb else (b, a)) + (f"no agregado ({max(ga, gb)}-{min(ga, gb)})",)
    fora_a = sum(j["gv"] for j in js if j["visitante"] == a)
    fora_b = sum(j["gv"] for j in js if j["visitante"] == b)
    if fora_a != fora_b:
        return ((a, b) if fora_a > fora_b else (b, a)) + (f"pelo gol fora (agregado {ga}-{gb})",)
    return None


def _base(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": FORMATO[tp], "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    return r


def _pub(r: dict, tp: str, fase: str, tab: list[dict], rotulo: str) -> None:
    fid = L.ARQUIVO[tp][:-5]
    for x in tab:
        r["pub"].append({"fase": fase, "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                         "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                         "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "fonte": f"RSSSF ({fid}: {rotulo})"})


def _linha(x: dict, i: int, camp: str, pv: int | None, fonte: str, obs: str, r: dict) -> dict:
    ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
    if ajuste:
        r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
    caiu = re.search(r"(?i)\brelegated\b", x.get("obs_bruta") or "") and not re.search(r"(?i)playoff", x.get("obs_bruta") or "")
    caiu, nota_reb = rebaixamento(r["tp"], x["clube"], bool(caiu))
    obs = "; ".join(n for n in (obs, *nota_reb) if n)
    return {"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
            "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
            "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
            "fonte": fonte, "observacao": obs}


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    camp = of["campeao"]
    r = _base(of, I)
    finais: dict[str, list[dict]] = {}   # fase -> a tabela final da fase
    inicio_acumulada: list[dict] = []
    agregada: list[dict] = []
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        tabs = _tabelas(tp, p)
        if f["tipo"] == "agregada":
            agregada = tabs[-1]
            _pub(r, tp, f["fase"], agregada, "Aggregate Table")
            continue
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            js = _mata_mata(tp, f, p)
            r["jogos"] += js
            esperados += len(js)
            n_conf += len(js)
            continue
        js = F.rsssf_jogos(tp, p)
        for j in js:
            j["fase"] = f["fase"]
        r["jogos"] += js
        tab = tabs[-1]
        finais[f["fase"]] = tab
        pv = I.pontos_vitoria(tab)
        r["pv"] = r["pv"] or pv
        if f["tipo"] == "acumulada":   # 2010: a tabela do começo (os números da 1ª fase) e a final
            inicio_acumulada = tabs[0]
            base = {x["clube"]: x for x in inicio_acumulada}
            esp = sum(x["jogos"] - base[x["clube"]]["jogos"] for x in tab) // 2
            I.conferir_tabela(r, f["fase"], tab, js, pv, base=base)
            _pub(r, tp, f["fase"], tab, "Championship Playoff, Final Table (com os números da 1ª fase)")
        else:
            esp = sum(x["jogos"] for x in tab) // 2
            I.conferir_tabela(r, f["fase"], tab, js, pv)
            _pub(r, tp, f["fase"], tab, f"{trecho[0].strip()}, Final Table")
        esperados += esp
        n_conf += min(len(js), esp)
        if len(js) != esp:
            r["difs"].append(f"{f['fase']}: {len(js)} jogos para {esp} esperados")
    # as tabelas das fases (e a somada) contra as da Wikipédia: a do artigo com os mesmos clubes e os mesmos jogos
    wts = F.wiki.tabelas(tp)
    iguais = difs_w = 0
    usadas: set[int] = set()

    def dif_w(tab, w):
        por_w = {x["clube"]: x for x in w}
        return sum((por_w[x["clube"]]["v"], por_w[x["clube"]]["e"], por_w[x["clube"]]["gp"], por_w[x["clube"]]["gc"]) !=
                   (x["v"], x["e"], x["gp"], x["gc"]) for x in tab)

    for fase, tab in list(finais.items()) + ([("Tabela somada", agregada)] if agregada else []):
        chave = {x["clube"]: x["jogos"] for x in tab}
        cands = [t for t in wts if id(t) not in usadas and {x["clube"]: x["jogos"] for x in t} == chave]
        if not cands:
            continue
        w = min(cands, key=lambda t: dif_w(tab, t))   # 2014: as duas fases têm os mesmos clubes e jogos
        usadas.add(id(w))
        por = {x["clube"]: x for x in w}
        for x in tab:
            y = por[x["clube"]]
            if (y["v"], y["e"], y["d"], y["gp"], y["gc"]) == (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                iguais += 1
            else:
                difs_w += 1
                r["difs"].append(f"tabela RSSSF x Wikipédia, {fase}, {x['clube']}: {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{y['v']}-{y['e']}-{y['d']} {y['gp']}-{y['gc']}")
    if iguais or difs_w:
        r["conf"]["Wikipédia (tabelas)"] = (iguais, difs_w)
    r["esperados"] = r["esperados_total"] = esperados
    r["n_conf"] = n_conf
    liga = [j for j in r["jogos"] if j["fase"] not in (TL, FI)]
    if agregada:   # a tabela somada contra os jogos de todas as fases
        I.conferir_tabela(r, "tabela somada", agregada, liga, r["pv"])
    for f in FASES[tp]:   # o mando repetido em cada fase de pontos corridos
        if f["tipo"] in ("liga", "acumulada"):
            I.mando_repetido(r, [j for j in r["jogos"] if j["fase"] == f["fase"]])
    I.conferir_ogol(r, tp, r["jogos"])
    I.conferir_tm(r, tp, r["jogos"])
    I.conferir_matriz(r, tp, liga)
    I.placar_outro(r)
    # classificação
    fases_liga = [f for f in FASES[tp] if f["tipo"] in ("liga", "acumulada")]
    if agregada:
        r["clf"] = [_linha(x, i, camp, r["pv"], "RSSSF (a tabela somada das fases, \"Aggregate Table\")", "", r)
                    for i, x in enumerate(agregada, 1)]
        r["obs"].append("classificação: a tabela somada da RSSSF (as duas fases)")
    elif tp == "2010":
        final = finais["Fase final"]
        primeira = finais["Primeira fase"]
        r["clf"] = [_linha(x, i, camp, r["pv"], "RSSSF (a tabela final da fase final, com os números da 1ª fase)",
                           "fase final", r) for i, x in enumerate(final, 1)]
        resto = [x for x in primeira if x["clube"] not in {y["clube"] for y in final}]
        r["clf"] += [_linha(x, i, camp, r["pv"], "RSSSF (a tabela da 1ª fase)", "primeira fase", r)
                     for i, x in enumerate(resto, len(final) + 1)]
        r["obs"].append("classificação: a fase final (1º ao 6º, com os jogos das duas fases) e depois a primeira fase")
    else:   # 2017: a final, o 3º lugar e a fase regular
        regular = finais[fases_liga[0]["fase"]]
        topo, notas = [], {}
        for fase, nomes in ((FI, ("campeão", "vice")), (TL, ("3º lugar", "4º lugar"))):
            res = _serie([j for j in r["jogos"] if j["fase"] == fase])
            if not res:
                r["difs"].append(f"{fase}: sem vencedor")
                continue
            for c, nome in zip(res[:2], nomes):
                topo.append(c)
                notas[c] = f"{nome}: {fase.lower()}, {res[2]}"
        if camp and topo and topo[0] != camp:
            r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
        por = {x["clube"]: x for x in regular}
        ordem = topo + [x["clube"] for x in regular if x["clube"] not in topo]
        r["clf"] = [_linha(por[c], i, camp, r["pv"], "RSSSF (a ordem pela final e pelo 3º lugar; os números da fase regular)",
                           notas.get(c, f"fase regular, {por[c]['pos']}º"), r) for i, c in enumerate(ordem, 1)]
        r["obs"].append("classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a fase regular; "
                        "os números são os da fase regular (sem o mata-mata)")
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da classificação ({r['clf'][0]['clube']})")
    top = [c["clube"] for c in r["clf"][:4]]
    if top != [of["campeao"], of["vice"], of["terceiro"], of["quarto"]]:
        r["difs"].append(f"o top-4 da lista não é o da classificação ({', '.join(top)})")
    r["n"] = len(r["clf"])
    for f in FASES[tp]:
        if f["tipo"] in ("liga", "acumulada"):
            r["fases"].append((f["fase"], "liga", "pontos_corridos", ""))
        elif f["tipo"] == "mata_mata":
            r["fases"].append((f["fase"], "mata_mata", "ida_volta", ""))
    return r
