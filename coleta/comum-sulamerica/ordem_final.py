"""Classificação final pela decisão D-02 (22/11/2026; plano da revisão de 03/12, "Antes da próxima coleta", item 2), comum
às ligas da coleta América do Sul.

- Números: a soma de todos os jogos da edição (Apertura + Clausura + fases finais). Uma tabela publicada só é a
  classificação quando traz todos os clubes, fecha com os jogos e tem todos os jogos de cada clube (a "Aggregate Table"
  da RSSSF ou a "Tabla acumulada" da Wikipédia); a tabela de um torneio só (Apertura, Clausura, etapa) não é.
- Ordem: campeão e vice; depois a fase alcançada; na mesma fase, a ordem da fase de liga mais alta que o clube jogou
  (hexagonal, quadrangular, grupo final; com dois grupos, os 1ºs, depois os 2ºs... e, entre eles, os pontos da fase);
  quem caiu num mata-mata ou só jogou a fase de liga do ano vai pelos pontos da campanha toda, saldo e gols pró.

Uso: tabela_da_edicao(p, clubes, calc) -> tabela publicada ou None; ordem_fases(p, jogos, nivel_fase, mata) ->
{clube: posição na fase de liga mais alta}; chave(...) -> chave de ordenação.
"""
from __future__ import annotations

from collections import defaultdict


def tabela_da_edicao(p: dict, clubes: list[str], calc: dict, pode=lambda tb: True) -> dict | None:
    """Tabela publicada com todos os clubes, que fecha com os jogos e tem todos os jogos de cada clube."""
    ts = [tb for tb in p["tabelas"] if tb.get("ok") and pode(tb)]
    # tabela cortada em duas pela linha de rebaixamento ("- - - -"): as duas partes seguidas da mesma página viram uma
    ts += [{**a, "linhas": a["linhas"] + b["linhas"]} for a, b in zip(ts, ts[1:])
           if a["fonte"] == b["fonte"] and not {r["clube"] for r in a["linhas"]} & {r["clube"] for r in b["linhas"]} and
           b["linhas"][0]["pos"] == len(a["linhas"]) + 1]
    cands = [tb for tb in ts if {r["clube"] for r in tb["linhas"]} == set(clubes)
             and all(r["j"] == calc.get(r["clube"], [0])[0] for r in tb["linhas"])]
    return max(cands, key=lambda tb: tb["t"].linha if "t" in tb else 0, default=None)


def _tabela_jogos(js: list[dict], pv: int) -> dict[str, list[int]]:
    """Pontos, saldo e gols pró de cada clube nos jogos de uma fase (W.O. vale vitória)."""
    t: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for j in js:
        if j.get("esp") in ("anulado", "n/p", "abd") or not j["m"] or not j["v"]:
            continue
        gm, gv = j["gm"], j["gv"]
        if j.get("esp") in ("wo_m", "wo_v"):
            res = 1 if j["esp"] == "wo_m" else -1
            gm, gv = gm or 0, gv or 0
        elif gm is None:
            continue
        else:
            res = (gm > gv) - (gm < gv)
        for a, ga, gb, r in ((j["m"], gm, gv, res), (j["v"], gv, gm, -res)):
            t[a][0] += pv if r > 0 else 1 if r == 0 else 0
            t[a][1] += ga - gb
            t[a][2] += ga
    return t


_GRUPOS = ("Quadrangula", "Hexagonal", "Octogonal", "Pentagona", "Triangula", "Liguilla")


def ordem_fases(p: dict, jogos: list[dict], nivel_fase: dict[str, int], mata, pv: int = 3) -> dict[str, tuple]:
    """{clube: (nível da fase, posição)} na fase de liga mais alta (nível > 0, não mata-mata) que cada clube jogou. A
    posição vem da tabela publicada da fase (ordem oficial, com bônus); sem ela, dos jogos da fase. Com grupos, os 1ºs de
    cada grupo vêm antes dos 2ºs, e entre eles os pontos da fase."""
    # fase de liga: a que não é mata-mata, e também quadrangular, hexagonal... que o eh_mata de algumas ligas (col-1, col-2,
    # ecu-2, par-1, per-1, uru-2) põe fora das somas da conferência
    liga = lambda f: not mata(f) or f.startswith(_GRUPOS)
    fases = {j["fase"] for j in jogos if nivel_fase.get(j["fase"], 0) > 0 and liga(j["fase"])}
    saida: dict[str, tuple] = {}
    # fases do mesmo nível (2ª e 3ª fase do ecu-1 1986): vale a jogada por último (ordem dos jogos); antes a ordem saía do
    # set e mudava de uma execução para outra (hash dos textos), e com ela a classificação (achado na correção da RC5-023)
    primeira = {}
    for k, j in enumerate(jogos):
        primeira.setdefault(j["fase"], k)
    for f in sorted(fases, key=lambda f: (nivel_fase.get(f, 0), primeira.get(f, 0))):
        js = [j for j in jogos if j["fase"] == f]
        grupos: dict[str, list[tuple[str, int, int, int]]] = defaultdict(list)   # grupo -> [(clube, pts, saldo, gp)]
        pubs = [tb for tb in p["tabelas"] if "t" in tb and tb["t"].fase == f and tb.get("ok") is not False]
        clubes_f = {x for j in js for x in (j["m"], j["v"]) if x}
        vistos: set[str] = set()
        for tb in pubs:
            g = tb["t"].grupo or ""
            if any(r["clube"] in vistos for r in tb["linhas"]):
                continue   # a mesma tabela publicada duas vezes (RSSSF e Wikipédia)
            for r in tb["linhas"]:
                if r["clube"] in clubes_f:
                    grupos[g].append((r["clube"], r["pts"] or 0, (r["gp"] or 0) - (r["gc"] or 0), r["gp"] or 0))
                    vistos.add(r["clube"])
        if clubes_f - vistos:   # sem tabela publicada (ou faltando clubes): a tabela dos jogos da fase
            grupos = defaultdict(list)
            por_grupo: dict[str, list[dict]] = defaultdict(list)
            for j in js:
                por_grupo[j["grupo"] or ""].append(j)
            for g, jg in por_grupo.items():
                t = _tabela_jogos(jg, pv)
                grupos[g] = sorted(((c, *x) for c, x in t.items()), key=lambda r: (-r[1], -r[2], -r[3], r[0]))
        for g, rs in grupos.items():
            for k, (c, pts, sg, gp) in enumerate(rs):
                saida[c] = (nivel_fase.get(f, 0), k, -pts, -sg, -gp)
    return saida


def chave(c: str, nivel: dict, fases: dict, pts: int, sg: int, gp: int) -> tuple:
    """Ordenação pela D-02: fase alcançada; na fase de liga mais alta que o clube jogou (se é a do seu nível), a posição
    nela; depois os pontos da campanha toda, saldo e gols pró."""
    f = fases.get(c)
    na_fase = f[1:] if f and f[0] == nivel[c] else (99,)
    return (-nivel[c], *na_fase, -pts, -sg, -gp, c)


def notas_rebaixamento(p: dict) -> dict[str, str]:
    """{clube: nota} de rebaixamento ("Relegated", "descendió") das tabelas publicadas da edição: na classificação calculada
    pela D-02 a tabela da página não é usada, mas a nota de quem caiu continua valendo."""
    import re
    saida: dict[str, str] = {}
    for tb in p["tabelas"]:
        if tb.get("acumulada"):   # tabela de mais de um torneio (1997 chi-1, "Overall Table"): a queda é do último
            continue
        for r in tb["linhas"]:
            # "[Relegated]", "descendió"; "[to Relegation Group]" só manda para o grupo do rebaixamento
            if r.get("clube") and re.search(r"\brelegated\b|descendi[oó]|descended|rebaixad", r.get("obs", "") or "", re.I):
                saida[r["clube"]] = r["obs"]
    return saida


def vencedor(js: list[dict]) -> tuple[str, str] | None:
    """(vencedor, perdedor) de uma série entre dois clubes: soma dos gols; empate, os pênaltis do último jogo; sem
    pênaltis, ida e volta, os gols fora (2010 ecu-1: Deportivo Quito x Barcelona, 2-0 e 1-3)."""
    par = {x for j in js for x in (j["m"], j["v"])}
    if len(par) != 2 or any(j["gm"] is None for j in js):
        return None
    a, b = sorted(par)
    ga = sum(j["gm"] if j["m"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["m"] == a else j["gm"] for j in js)
    if ga == gb:
        u = js[-1]
        pm = u.get("pen_m", getattr(u.get("j"), "pen_m", None))
        pv_ = u.get("pen_v", getattr(u.get("j"), "pen_v", None))
        if pm is not None and pv_ is not None and pm != pv_:
            ga, gb = (pm, pv_) if u["m"] == a else (pv_, pm)
        elif len(js) == 2 and {js[0]["m"], js[1]["m"]} == {a, b}:
            ga = sum(j["gv"] for j in js if j["v"] == a)
            gb = sum(j["gv"] for j in js if j["v"] == b)
            if ga == gb:
                return None
        else:
            return None
    return (a, b) if ga > gb else (b, a)


def aplica_desempates(linhas: list[dict], jogos: list[dict], eh_desempate) -> None:
    """O vencedor de um desempate entre dois clubes ("Desempate do 2º lugar", "Desempate do acesso") fica logo acima do
    perdedor, se estava abaixo dele. Ida e volta: soma dos gols; empate, os pênaltis do último jogo."""
    pares: dict[frozenset, list[dict]] = {}
    for j in jogos:
        if eh_desempate(j["fase"]) and j["m"] and j["v"] and j["gm"] is not None:
            pares.setdefault(frozenset((j["m"], j["v"])), []).append(j)
    for js in pares.values():
        vp = vencedor(js)
        if not vp:
            continue
        venc, perd = vp
        iv = next((k for k, r in enumerate(linhas) if r["clube"] == venc), None)
        ip = next((k for k, r in enumerate(linhas) if r["clube"] == perd), None)
        if iv is not None and ip is not None and iv > ip:
            linhas.insert(ip, linhas.pop(iv))


def ajustes_publicados(p: dict, clubes: list[str], pv: int) -> dict[str, int]:
    """{clube: pontos tirados ou dados} da maior tabela publicada que traz todos os clubes e fecha com os jogos (a da fase de
    liga do ano): na classificação calculada pela D-02 a ordem dela não vale, mas a punição ou o bônus continua (CH-015)."""
    ts = [tb for tb in p["tabelas"] if tb.get("ok") and {r["clube"] for r in tb["linhas"]} >= set(clubes) - {""}]
    if ts:
        linhas = max(ts, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"]))["linhas"]
    else:   # fase de liga em grupos (chi-1 2003 e 2004 Clausura): as tabelas dos grupos juntas, uma linha por clube
        vistos: set[str] = set()
        linhas = [r for tb in p["tabelas"] if not tb.get("acumulada") and "t" in tb and not tb["t"].fase
                  for r in tb["linhas"] if r.get("clube") and not (r["clube"] in vistos or vistos.add(r["clube"]))]
    return {r["clube"]: r["pts"] - (pv * r["v"] + r["e"]) for r in linhas
            if None not in (r["v"], r["e"], r["pts"]) and r["pts"] != pv * r["v"] + r["e"]}
