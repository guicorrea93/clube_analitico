"""Temporadas da liga de Hong Kong em fases, pela página da RSSSF (mecanismo copiado do coleta/sgp-1/parte2.py, que veio
do coleta/vie-1/parte2.py).

- FASES (edicao_fases), 1995/96 a 2000/01: o campeão é o da Grand Final (decisão do agente, seguindo a RSSSF e a
  Wikipédia, que contam o vencedor da final):
  - 1995/96: duas fases em turno único (10 clubes; a tabela de confrontos da RSSSF tem as duas: a metade de cima é a
    primeira fase e a de baixo a segunda, "First Round-Robin Top-Right Half") e a final entre os vencedores das fases
    (Instant-Dict 1-0 South China);
  - 1996/97: duas fases em turno e returno (7 clubes) e a final (South China 3-2 Instant-Dict, na morte súbita);
  - 1997/98 a 2000/01: a primeira fase em turno e returno (8 clubes) e a segunda em dois grupos, o do título
    ("Championship Playoff", os 4 primeiros) e o do rebaixamento ("Relegation Playoff", os 4 últimos), em turno e
    returno, com a metade dos pontos (e, de 1998/99 em diante, a metade dos gols) da primeira fase; a final entre o
    vencedor da primeira fase e o do grupo do título (1997/98 sem final: o Instant-Dict venceu as duas);
- ACUMULADAS (edicao_acumulada), 2020/21 e 2025/26: a fase regular e a segunda fase em dois grupos (o do título e o de
  baixo) com os pontos da fase regular; a tabela final de cada grupo da RSSSF soma as duas fases.

Classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; sem grupos
(1995/96, 1996/97), pela soma das duas fases. Os números são os dos jogos de todas as fases, sem a final (os pontos sem a
metade levada da primeira fase); nas ACUMULADAS, os das tabelas finais da RSSSF.

Cada fase tem o trecho da página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"), lido com
ler_rsssf.pagina(tp, trecho).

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

P1, P2, FI = "Primeira fase", "Segunda fase", "Final"
GT, GR = "Grupo do título", "Grupo do rebaixamento"
FASES: dict[str, list[dict]] = {
    "1995/96": [{"fase": P1, "grupo": "", "ini": "First Phase Championship", "fim": "Second Phase Championship"},
                # a tabela de confrontos das duas fases vem depois da tabela da segunda: a metade de cima (o mandante
                # na linha antes do visitante na ordem) é da primeira fase
                {"fase": P2, "grupo": "", "ini": "Second Phase Championship", "fim": "Championship Final", "divide": P1},
                {"fase": FI, "grupo": "", "ini": "Championship Final", "fim": "FA Cup"}],
    "1996/97": [{"fase": P1, "grupo": "", "ini": "First Phase Championship", "fim": "Second Phase Championship"},
                {"fase": P2, "grupo": "", "ini": "Second Phase Championship", "fim": "Grand Final"},
                {"fase": FI, "grupo": "", "ini": "Grand Final", "fim": "Challenge Shield"}],
    "1997/98": [{"fase": P1, "grupo": "", "ini": "Table:", "fim": "Teams take half"},
                {"fase": P2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff", "metade": "pontos e gols"},
                {"fase": P2, "grupo": GR, "ini": "Relegation Playoff", "fim": "Senior Challenge Shield", "metade": "pontos e gols"}],
    "1998/99": [{"fase": P1, "grupo": "", "ini": "First Phase", "fim": "Second Stage"},
                {"fase": P2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff", "metade": "pontos e gols"},
                {"fase": P2, "grupo": GR, "ini": "Relegation Playoff", "fim": "Grand Final", "metade": "pontos e gols"},
                {"fase": FI, "grupo": "", "ini": "Grand Final", "fim": "1997/98."}],
    "1999/00": [{"fase": P1, "grupo": "", "ini": "First Division", "fim": "Championship Playoff"},
                {"fase": P2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff", "metade": "pontos e gols"},
                {"fase": P2, "grupo": GR, "ini": "Relegation Playoff", "fim": "Championship Grand Final", "metade": "pontos e gols"},
                {"fase": FI, "grupo": "", "ini": "Championship Grand Final", "fim": "Shield"}],
    "2000/01": [{"fase": P1, "grupo": "", "ini": "First Phase", "fim": "Second Phase"},
                {"fase": P2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff", "metade": "pontos e gols"},
                {"fase": P2, "grupo": GR, "ini": "Relegation Playoff", "fim": "Championship Final", "metade": "pontos e gols"},
                {"fase": FI, "grupo": "", "ini": "Championship Final", "fim": "Changes for next season"}],
}
ACUMULADAS: dict[str, list[dict]] = {
    "2020/21": [{"fase": P1, "grupo": "", "ini": "Regular Stage", "fim": "Playoff Stage"},
                {"fase": P2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff"},
                {"fase": P2, "grupo": GR, "ini": "Relegation Playoff", "fim": "First Division"}],
    "2025/26": [{"fase": P1, "grupo": "", "ini": "Regular Stage", "fim": "Playoff Stage"},
                {"fase": P2, "grupo": GT, "ini": "Champions Group", "fim": "Challenge Group"},
                {"fase": P2, "grupo": "Grupo de baixo", "ini": "Challenge Group", "fim": "Cup Tournaments"}],
}
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _trechos(tp: str, fases_: list[dict]) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict) -> list[list[dict]]:
    """As tabelas do trecho, na ordem (a última é a final)."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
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


def _confere(r: dict, rotulo: str, tab: list[dict], js: list[dict], pv: int, I, so_resultados: bool = False) -> None:
    calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
    for x in tab:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"]}
        if not so_resultados:
            pub.update(gols_pro=x["gp"], gols_contra=x["gc"])
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def _pub(r: dict, f: dict, tab: list[dict], fid: str, nota: str = "") -> None:
    for x in tab:
        r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                         "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "fonte": f"RSSSF ({fid}: {f['fase']}{', ' + f['grupo'] if f['grupo'] else ''}"
                                  + (f"; {x['meio']} pontos" if x.get("meio") else "") + (f"; {nota}" if nota else "") + ")"})


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    return edicao_acumulada(of, I) if tp in ACUMULADAS else edicao_fases(of, I)


def edicao_fases(of: dict, I) -> dict:
    """1995/96 a 2000/01 (FASES)."""
    tp = of["temporada"]
    fs = FASES[tp]
    r = _base(of, I, {P1: 0, P2: 1, FI: 2})
    fid = L.ARQUIVO[tp][:-5]
    tabs: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, fs):
        p = L.pagina(tp, trecho)
        js = F.rsssf_jogos(tp, p, todos=True)
        if f["fase"] == FI:   # a final é o primeiro jogo do trecho (depois dela vêm as copas)
            js = js[:1]
        for j in js:
            j.update(fase=f["fase"], grupo=f["grupo"])
            if f.get("divide") and j.get("cruzada") and j.get("ia") is not None and j["ib"] > j["ia"]:
                j["fase"] = f["divide"]   # 1995/96: a metade de cima da tabela de confrontos é a primeira fase
            if f["fase"] == FI:
                txt = f"{j['obs_fonte']} {j.get('autores', '')}"
                pen = PEN.search(txt)
                j["prorrogacao"] = bool(re.search(r"(?i)\ba?s?d?aet\b|asdet|extra time", txt)) or bool(pen)
                if pen:
                    j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
                if re.search(r"(?i)asdet", txt):
                    j["obs"].append("decidido na prorrogação com morte súbita (RSSSF: \"asdet\")")
            r["jogos"].append(j)
        if f["fase"] != FI:
            tt = _tabelas(tp, trecho, p)
            if tt:
                tabs.append((f, tt[-1]))
    pv = 3
    r["pv"] = pv
    esperados = n_conf = 0
    for f, tab in tabs:
        js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"]]
        esp = sum(x["jogos"] for x in tab) // 2
        esperados += esp
        n_conf += min(len(js), esp)
        rot = f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}"
        if len(js) != esp:
            r["difs"].append(f"{rot}: {len(js)} jogos para {esp} esperados")
        so_res = f.get("metade") == "pontos e gols"
        _confere(r, rot, tab, js, pv, I, so_resultados=so_res)
        nota = ""
        if f.get("metade"):
            nota = ("os pontos somam a metade dos da primeira fase" if f["metade"] == "pontos" else
                    "os pontos e os gols somam a metade dos da primeira fase")
        _pub(r, f, tab, fid, nota)
    finais = [j for j in r["jogos"] if j["fase"] == FI]
    esperados += len(finais)
    n_conf += len(finais)
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    _conf_ogol(r, tp, I)
    _autores(r, I)
    I.caixas_wiki(tp, r["jogos"], r)
    camp = of["campeao"]
    topo = []
    if finais:
        v = I.vencedor(finais[-1])
        perd = finais[-1]["visitante"] if v == finais[-1]["mandante"] else finais[-1]["mandante"]
        topo = [v, perd]
        if v != camp:
            r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({v})")
    calc = I.tabela([dict(j, fase="Liga") for j in r["jogos"] if j["fase"] != FI], pv)
    grupos = [(f, tab) for f, tab in tabs if f["grupo"]]
    if grupos:
        ordem = [x["clube"] for f, tab in grupos for x in sorted(tab, key=lambda y: y["pos"] or 99)]
        onde = {x["clube"]: f"{f['grupo'].lower()}, {i}º" for f, tab in grupos
                for i, x in enumerate(sorted(tab, key=lambda y: y["pos"] or 99), 1)}
    else:
        ordem = sorted(calc, key=lambda c: (-calc[c]["pontos"], -(calc[c]["gols_pro"] - calc[c]["gols_contra"]),
                                            -calc[c]["gols_pro"]))
        onde = {}
    ordem = topo + [c for c in ordem if c not in topo]
    if not finais and camp and ordem[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({ordem[0]})")
    for i, c in enumerate(ordem, 1):
        x = calc[c]
        nota = ("campeão (venceu a final)" if finais and c == topo[0] else "vice (perdeu a final)" if finais and c == topo[1]
                else "")
        nota = "; ".join(filter(None, [nota, onde.get(c, "")]))
        r["clf"].append({"posicao": i, "clube": c, "jogos": x["jogos"], "vitorias": x["vitorias"], "empates": x["empates"],
                         "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"],
                         "pontos": x["pontos"], "ajuste_pontos": "", "situacao": "campeao" if c == camp else "",
                         "fonte": "RSSSF (os jogos das fases, sem a final; a ordem pela final e pelos grupos)",
                         "observacao": nota})
    r["obs"].append("classificação: " + ("o campeão e o vice pela final; depois " if finais else "") +
                    ("o grupo do título e o do rebaixamento, pela posição" if grupos else "a soma das duas fases") +
                    "; os números somam os jogos das fases (sem a final" +
                    ("; os pontos sem a metade levada da primeira fase)" if grupos else ")"))
    r["n"] = len(r["clf"])
    r["fases"] = [(P1, "liga", "pontos_corridos", "")]
    r["fases"].append((P2, "grupos", "pontos_corridos", 2) if grupos else (P2, "liga", "pontos_corridos", ""))
    if finais:
        r["fases"].append((FI, "mata_mata", "jogo_unico", ""))
    n1 = len(tabs[0][1])
    if grupos:
        txt = (f"primeira fase em turno e returno ({n1} clubes) e segunda fase em dois grupos de 4 em turno e returno "
               f"(título e rebaixamento) com a metade dos {grupos[0][0]['metade']} da primeira")
    else:
        turno = "turno único" if tp == "1995/96" else "turno e returno"
        txt = f"duas fases em {turno} ({n1} clubes)"
    r["formato"] = txt + (", e final entre os vencedores" if finais else "; sem final (o mesmo clube venceu as duas fases)")
    return r


def edicao_acumulada(of: dict, I) -> dict:
    """2020/21 e 2025/26 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos acumulados.
    Classificação: a tabela final do grupo do título e a do de baixo, com os números das duas fases (os da RSSSF).
    Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = _base(of, I, {P1: 0, P2: 1})
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        tab = _tabelas(tp, trecho, p)[-1]
        finais.append((f, tab))
        for j in F.rsssf_jogos(tp, p, todos=True):
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == P1 or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == P1]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        _confere(r, f"{f['fase']} {f['grupo']}".strip(), tab, js, pv, I)
        _pub(r, f, tab, fid, "com os jogos da fase regular" if f["grupo"] else "")
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    _conf_ogol(r, tp, I)
    _autores(r, I)
    I.caixas_wiki(tp, r["jogos"], r)
    camp = of["campeao"]
    for i, (f, x) in enumerate([(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)], 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": f["grupo"].lower()})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o de baixo ({n1 + 1}º ao {n1 + n2}º), pelas tabelas "
                    "finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [(P1, "liga", "pontos_corridos", ""), (P2, "grupos", "pontos_corridos", 2)]
    r["formato"] = (f"primeira fase em turno e returno ({len(finais[0][1])} clubes), segunda fase em dois grupos em turno "
                    f"único (título, {n1} clubes; de baixo, {n2}) com os pontos da primeira")
    return r
