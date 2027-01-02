"""Classificação final pela decisão D-02 (22/11/2026; plano da revisão de 03/12, "Antes da próxima coleta", item 2), comum
às ligas da coleta América do Sul.

- Números: a soma de todos os jogos da edição (Apertura + Clausura + fases finais). Uma tabela publicada só é a
  classificação quando traz todos os clubes, fecha com os jogos e tem todos os jogos de cada clube (a "Aggregate Table"
  da RSSSF ou a "Tabla acumulada" da Wikipédia); a tabela de um torneio só (Apertura, Clausura, etapa) não é.
- Ordem: campeão e vice; depois a fase alcançada; na mesma fase, a ordem da fase de liga mais alta que o clube jogou
  (hexagonal, quadrangular, grupo final; com dois grupos, os 1ºs, depois os 2ºs... e, entre eles, os pontos da fase);
  quem caiu num mata-mata ou só jogou a fase de liga do ano vai pelos pontos da campanha toda, saldo e gols pró. D-268 e
  D-292 (30/12/2026): entre os da mesma fase alcançada que não jogaram as mesmas fases (isento, repescagem), só as fases
  que todos jogaram (a última de liga; sem fase de liga em comum, os mata-matas em comum). RC5-498: o desempate depois
  dos pontos pode ser a média de gols (fases.desempate = "media"), nas edições em que a página o dá.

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


def _tabela_jogos(js: list[dict], pv: int, com_j: bool = False) -> dict[str, list[int]]:
    """Pontos, saldo e gols pró de cada clube nos jogos de uma fase (W.O. vale vitória); com_j: e o número de jogos."""
    t: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0] if com_j else [0, 0, 0])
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
            if com_j:
                t[a][3] += 1
    return t


_GRUPOS = ("Quadrangula", "Hexagonal", "Octogonal", "Pentagona", "Triangula", "Liguilla")


def de_pontos_corridos(js: list[dict]) -> bool:
    """Os jogos da fase são de pontos corridos (liga ou grupos), pela estrutura e não pelo nome: cada grupo com 3 clubes
    ou mais e pelo menos 80% dos confrontos possíveis jogados (todos contra todos). Um mata-mata (semifinal, 3º lugar e
    final juntos) não chega lá: 4 clubes e 4 dos 6 confrontos. ECU3-001 (24/12/2026): a "Fase final" disputada em grupo
    é liga pela D-02, mesmo onde o eh_mata da liga a põe fora das somas da conferência."""
    grupos: dict[str, set] = defaultdict(set)
    for j in js:
        if j.get("m") and j.get("v") and j["m"] != j["v"]:
            grupos[j.get("grupo") or ""].add(frozenset((j["m"], j["v"])))
    if not grupos:
        return False
    for pares in grupos.values():
        clubes = {c for par in pares for c in par}
        n = len(clubes)
        if n < 3 or len(pares) < 0.8 * n * (n - 1) / 2:
            return False
    return True


class Fases(dict):
    """O dicionário do ordem_fases ({clube: (nível, posição...)}), com o que a chave() lê:
    - grupos_desiguais: alguma fase da edição tem grupos de tamanhos diferentes e completos (D-247);
    - fases_do_clube e tam_grupo: as fases que cada clube jogou e o tamanho do grupo dele em cada fase de grupos desiguais
      (D-263: os pontos por jogo só entre os eliminados na mesma fase vindos de grupos de tamanhos diferentes);
    - terceiro: {vencedor: 0, perdedor: 1} da disputa do 3º lugar (D-263, item 5; RC5-454);
    - ordem_pagina: {clube: posição} da classificação que a página publica para a edição (Tabla Acumulada, Tabla de
      reclasificación), que a liga põe depois do ordem_fases (D-263 e D-74; RC5-455, RC5-462);
    - num_fase e ordem_fase: {clube: {fase: [pontos, saldo, gols pró, jogos]}} e {fase: (nível, 1º jogo)}, para a D-268 e a
      D-292 (a chave() compara só as fases que todos os eliminados juntos jogaram; _fases_comuns);
    - desempate: o critério oficial depois dos pontos, "saldo" (saldo e gols pró, o de hoje) ou "media" (a média de gols,
      gols pró / gols contra, depois os gols pró: o "goal average" das edições antigas da Argentina, RC5-498), que a liga
      põe nas edições em que a página o dá."""
    grupos_desiguais: bool = False
    fases_do_clube: dict = {}
    fases_liga: set = set()
    tam_grupo: dict = {}
    terceiro: dict = {}
    ordem_pagina: dict | None = None
    num_fase: dict = {}
    ordem_fase: dict = {}
    desempate: str = "saldo"


def grupos_desiguais(jogos: list[dict]) -> bool:
    """D-247: alguma fase da edição tem grupos de tamanhos diferentes (dois grupos ou mais, com número de clubes diferente;
    o "Interzonal" não é grupo). Só aí os pontos por jogo valem na chave (os clubes da mesma fase alcançada vêm de grupos com
    número de jogos diferente); na liga sem grupos, ou com grupos iguais, os números crus, como antes (um jogo que falta
    na fonte ou um W.O. não muda a ordem). Cada grupo da fase tem de estar completo (todos os clubes do grupo com o mesmo
    número de jogos nele): com um clube que saiu no meio ou jogos que faltam na fonte (ven-1 2020: o Zulia FC com 5 jogos),
    os pontos por jogo o poriam acima de quem jogou tudo; aí ficam os números crus."""
    por_fase: dict[str, dict[str, dict[str, int]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for j in jogos:
        g = j.get("grupo") or ""
        if g and g != "Interzonal" and j.get("m") and j.get("v") and j["m"] != j["v"]:
            por_fase[j["fase"]][g][j["m"]] += 1
            por_fase[j["fase"]][g][j["v"]] += 1
    return any(len(gs) >= 2 and len({len(cs) for cs in gs.values()}) > 1 and
               all(len(set(cs.values())) == 1 for cs in gs.values()) for gs in por_fase.values())


def _tamanhos_desiguais(jogos: list[dict]) -> dict[str, dict[str, int]]:
    """{clube: {fase: número de clubes do grupo}} nas fases de grupos de tamanhos diferentes e completos (as do
    grupos_desiguais)."""
    por_fase: dict[str, dict[str, dict[str, int]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for j in jogos:
        g = j.get("grupo") or ""
        if g and g != "Interzonal" and j.get("m") and j.get("v") and j["m"] != j["v"]:
            por_fase[j["fase"]][g][j["m"]] += 1
            por_fase[j["fase"]][g][j["v"]] += 1
    saida: dict[str, dict[str, int]] = defaultdict(dict)
    for f, gs in por_fase.items():
        if len(gs) >= 2 and len({len(cs) for cs in gs.values()}) > 1 and all(len(set(cs.values())) == 1 for cs in gs.values()):
            for cs in gs.values():
                for c in cs:
                    saida[c][f] = len(cs)
    return saida


def grupos_pela_tabela(fases: dict, jogos: list[dict], fase: str) -> None:
    """A fase cujos números vêm da tabela oficial (ven-2 2026, VEN2-002: a fase regular pela tabela da Liga FUTVE, com
    todos os jogos de cada clube, mas com jogos faltando no pacote): os grupos contam como completos para a D-247/D-263
    (o tamanho de cada grupo sai dos clubes dos jogos). Sem isso, o grupo com jogos faltando desligava os pontos por jogo
    entre os eliminados vindos de grupos de 9 e de 8 clubes."""
    gs: dict[str, set] = defaultdict(set)
    for j in jogos:
        g = j.get("grupo") or ""
        if j["fase"] == fase and g and g != "Interzonal" and j.get("m") and j.get("v"):
            gs[g] |= {j["m"], j["v"]}
    if len(gs) >= 2 and len({len(cs) for cs in gs.values()}) > 1:
        fases.grupos_desiguais = True
        tg = fases.tam_grupo if isinstance(fases.tam_grupo, defaultdict) else defaultdict(dict, fases.tam_grupo)
        for cs in gs.values():
            for c in cs:
                tg[c][fase] = len(cs)
        fases.tam_grupo = tg
        fases._ppj = {}


def _fora_da_comparacao(f: str) -> bool:
    """Fases que não entram na comparação das campanhas da D-263: desempates e o grupo do rebaixamento (que a
    ordem_rebaixamento ordena à parte)."""
    return eh_desempate(f) or "rebaixamento" in f


def terceiro_lugar(jogos: list[dict]) -> dict[str, int]:
    """D-263, item 5 (RC5-454): {vencedor: 0, perdedor: 1} da "Disputa do 3º lugar" (soma dos gols; empate, os pênaltis;
    sem vencedor, como W.O. sem gols, nada)."""
    js = [j for j in jogos if j["fase"].startswith("Disputa do 3") and j.get("m") and j.get("v") and j["m"] != j["v"]
          and j.get("esp") not in ("anulado", "n/p")]
    if not js:
        return {}
    vp = vencedor(js)
    return {vp[0]: 0, vp[1]: 1} if vp else {}


def ordem_fases(p: dict, jogos: list[dict], nivel_fase: dict[str, int], mata, pv: int = 3,
                fases_tabela: set[str] = frozenset()) -> dict[str, tuple]:
    """{clube: (nível da fase, posição)} na fase de liga mais alta (nível > 0, não mata-mata) que cada clube jogou. A
    posição vem da tabela publicada da fase (ordem oficial, com bônus); sem ela, dos jogos da fase. Com grupos, os 1ºs de
    cada grupo vêm antes dos 2ºs, e entre eles os pontos da fase."""
    # fase de liga: a que não é mata-mata, e também quadrangular, hexagonal... que o eh_mata de algumas ligas (col-1, col-2,
    # ecu-2, par-1, per-1, uru-2) põe fora das somas da conferência; e a que é de pontos corridos pelos jogos ("Fase final"
    # do ecu-2, ecu-3, par-2, uru-2 e uru-3; ECU3-001), seja qual for o nome
    por_fase: dict[str, list[dict]] = defaultdict(list)
    for j in jogos:
        por_fase[j["fase"]].append(j)
    liga = lambda f: not mata(f) or f.startswith(_GRUPOS) or de_pontos_corridos(por_fase[f])
    fases = {f for f in por_fase if nivel_fase.get(f, 0) > 0 and liga(f)}
    # fases só com a tabela publicada, sem jogos no pacote (chi-2 1984-1990, as liguillas do acesso: CHI2-003)
    fases |= {f for f in fases_tabela if f and f not in por_fase and nivel_fase.get(f, 0) > 0}
    saida: dict[str, tuple] = Fases()
    saida.grupos_desiguais = grupos_desiguais(jogos)   # D-247 (a chave() lê)
    fdc: dict[str, set] = defaultdict(set)   # D-263: as fases de cada clube (a chave() compara as dos eliminados juntos)
    for j in jogos:
        if not _fora_da_comparacao(j["fase"]):
            for x in (j.get("m"), j.get("v")):
                if x:
                    fdc[x].add(j["fase"])
    saida.fases_do_clube = {c: frozenset(fs) for c, fs in fdc.items()}
    saida.tam_grupo = _tamanhos_desiguais(jogos)
    saida.fases_liga = {f for f, js in por_fase.items() if not _fora_da_comparacao(f) and
                        (any(j.get("grupo") for j in js) or de_pontos_corridos(js))}
    saida.terceiro = terceiro_lugar(jogos)
    saida._ppj = {}
    saida._d268 = {}
    # fases do mesmo nível (2ª e 3ª fase do ecu-1 1986): vale a jogada por último (ordem dos jogos); antes a ordem saía do
    # set e mudava de uma execução para outra (hash dos textos), e com ela a classificação (achado na correção da RC5-023)
    primeira = {}
    for k, j in enumerate(jogos):
        primeira.setdefault(j["fase"], k)
    # D-268 e D-292 (Guilherme, 30/12/2026): os números de cada clube em cada fase, para comparar os eliminados juntos só
    # nas fases que todos jogaram (chave, _fases_comuns)
    nf_c: dict[str, dict] = defaultdict(dict)
    for f, js in por_fase.items():
        if not _fora_da_comparacao(f):
            for c, x in _tabela_jogos(js, pv, com_j=True).items():
                nf_c[c][f] = x
    saida.num_fase = dict(nf_c)
    saida.ordem_fase = {f: (nivel_fase.get(f, 0), primeira[f]) for f in por_fase}
    for f in sorted(fases, key=lambda f: (nivel_fase.get(f, 0), primeira.get(f, 0))):
        js = [j for j in jogos if j["fase"] == f]
        grupos: dict[str, list[tuple[str, int, int, int]]] = defaultdict(list)   # grupo -> [(clube, pts, saldo, gp)]
        pubs = [tb for tb in p["tabelas"] if "t" in tb and tb["t"].fase == f and tb.get("ok") is not False]
        clubes_f = {x for j in js for x in (j["m"], j["v"]) if x} or \
            {r["clube"] for tb in pubs for r in tb["linhas"] if r.get("clube")}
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


def ordem_rebaixamento(p: dict, linhas: list[dict], nivel: dict, nivel_fase: dict, mata, pv: int = 3,
                       fases_tabela: set[str] = frozenset(), fase: str = "Grupo do rebaixamento",
                       com_jogos: bool = False) -> None:
    """Os clubes que terminaram no grupo do rebaixamento (liguilla do descenso) ficam, entre eles, na ordem desse grupo (a
    tabela publicada da fase; com vários grupos, os 1ºs de cada grupo antes dos 2ºs; sem ela, a tabela dos jogos da fase),
    e não pelos pontos da campanha: assim quem caiu fica abaixo de quem ficou. O bloco vai para o fim da classificação,
    abaixo de quem não jogou o grupo (D-02: os grupos do rebaixamento abaixo de todos). Só com a tabela publicada do grupo
    na edição; sem ela, ficam os pontos da campanha. Só os clubes sem fase acima do nível 0 (nivel[c] == 0).
    Era o _ordem_rebaixamento da chi-3 (CHI3-003, CHI3-011, 25/12/2026); comum desde a parte 3a do parecer de 23/12/2026
    (a chi-2 seguia pelos pontos). com_jogos: só quando a fase tem jogos na edição (chi-2: em 1984-1991 as tabelas das
    zonas da 2ª fase saem com o nome do grupo do rebaixamento, sem jogos dele; CHI2-002 a 005)."""
    if not any("t" in tb and tb["t"].fase == fase for tb in p["tabelas"]):
        return
    if com_jogos and not any(j["fase"] == fase for j in p["jogos"]):
        return
    nf = {k: 0 for k in nivel_fase}
    nf[fase] = 1
    fr = ordem_fases(p, p["jogos"], nf, mata, pv, fases_tabela=fases_tabela)
    idx = [k for k, r in enumerate(linhas) if r["clube"] in fr and nivel[r["clube"]] == 0]
    if len(idx) < 2:
        return
    bloco = sorted((linhas[k] for k in idx), key=lambda r: (fr[r["clube"]][1:], -(r["pts"] or 0), r["clube"]))
    for k in reversed(idx):
        del linhas[k]
    linhas.extend(bloco)


def eh_desempate(f: str) -> bool:
    """Desempate (do título, do 2º lugar, do acesso, do rebaixamento, da vaga) e promoção contra a outra divisão: pelo plano
    de coleta 2.2, fora da campanha da classificação final (CHI3-012, PER2-014)."""
    return f.split(": ")[-1].startswith("Desempate")


def tabelas_so_fase(p: dict, jogos: list[dict], soma) -> list[dict]:
    """Tabelas publicadas de fases que não têm jogos no pacote, cujos números entram na campanha (ven-2: a fase regular só
    com a tabela). Ficam de fora (CHI2-012, BOL2-001, 24/12/2026), para não contar os mesmos jogos duas vezes:
    - a tabela que fecha com os jogos de uma fase da edição, ou com todos eles (o hexagonal da RSSSF chamado "Fase final"
      e os jogos da Wikipédia como "Hexagonal final"; a tabela do ano, "Overall Table", sem fase);
    - a tabela de um torneio (Apertura, Clausura) com todos os clubes cujos jogos estão na fase única da Wikipédia (a
      "Fase única" de 2015/16 da chi-2 tem o Apertura e o Clausura);
    - a tabela acumulada: os jogos mais as outras tabelas só de fase (a "Tabla Anual" de 2011 e 2012 da chi-2).
    `soma(jogos, clubes)` é a do conferir da liga: {clube: [J, V, E, D, GP, GC]}."""
    fases_j = {j["fase"] for j in jogos}
    vistas: set = set()
    cands: list[dict] = []
    for tb in p["tabelas"]:
        ch = (tb["t"].fase, tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"]))
        if tb["t"].fase in fases_j or ch in vistas or not all(r["clube"] for r in tb["linhas"]):
            continue
        vistas.add(ch)
        cands.append(tb)
    if not cands:
        return []
    regs = [j for j in jogos if not eh_desempate(j["fase"])]
    todos = {x for j in regs for x in (j["m"], j["v"]) if x}
    total = soma(regs, todos)
    por_fase = [soma([j for j in regs if j["fase"] == f], todos) for f in sorted({j["fase"] for j in regs})]
    unica = soma([j for j in regs if j["fase"] == ""], todos)
    unica_clubes = {c for c, x in unica.items() if x[0]}

    def fecha(tb: dict, st: dict) -> bool:
        # J, V, E, D e gols iguais em 75% dos clubes (um gol de erro da página; a final do Apertura de 2008 da chi-2 dentro
        # da fase "Apertura", com 2 jogos a mais para os finalistas)
        ls = tb["linhas"]
        iguais = sum(list(st.get(r["clube"]) or [])[:6] == [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]] for r in ls)
        return iguais >= 0.75 * len(ls)

    aceitas: list[dict] = []
    for tb in sorted(cands, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"])):
        cl = {r["clube"] for r in tb["linhas"]}
        if any(fecha(tb, st) for st in (total, *por_fase)):
            continue
        if unica_clubes and cl == unica_clubes and all(r["j"] <= unica[r["clube"]][0] for r in tb["linhas"]):
            continue
        acum = {c: list(x) for c, x in total.items()}
        for a in aceitas:
            for r in a["linhas"]:
                x = acum.setdefault(r["clube"], [0] * 6)
                for k, c_ in enumerate(("j", "v", "e", "d", "gp", "gc")):
                    x[k] += r[c_] or 0
        if aceitas and fecha(tb, acum):
            continue
        aceitas.append(tb)
    return [tb for tb in cands if any(tb is a for a in aceitas)]


def por_jogo(nivel: dict, fases: dict, n: int) -> bool:
    """D-263 (Guilherme, 29/12/2026; RC5-454 a 463, RC5-470): os pontos por jogo (D-247) só entre os eliminados na MESMA
    fase vindos de grupos de tamanhos diferentes: a edição tem uma fase de grupos completos de tamanhos diferentes
    (grupos_desiguais), os clubes do nível n jogaram todos essa fase e estão nela em grupos de tamanhos diferentes, e
    nenhum deles deixou de jogar uma fase de liga ou de grupos que outro do mesmo nível jogou (fora desempates e o grupo
    do rebaixamento). Senão, os números crus (os pontos, depois o critério oficial): quem jogou menos fases (o Caracas FC
    reservas da ven-3 2011/12, só a Permanencia), quem chegou por outro caminho (repescagem) ou saiu no meio não sobe por
    ter jogado menos, e no mata-mata sem grupos (bol-2 2024, ecu-3 2022 e 2023) nada muda."""
    cache = getattr(fases, "_ppj", None)
    ch = (id(nivel), n)
    if cache is not None and ch in cache:
        return cache[ch]
    fdc = getattr(fases, "fases_do_clube", {}) or {}
    tg = getattr(fases, "tam_grupo", {}) or {}
    cs = [c for c, x in nivel.items() if x == n and c in fdc]
    liga = getattr(fases, "fases_liga", set()) or set()
    r = False
    if getattr(fases, "grupos_desiguais", False) and len(cs) >= 2:
        # quem não jogou uma fase de liga (ou de grupos) que outro do mesmo nível jogou chegou por outro caminho: números crus
        todas = set().union(*(fdc[c] & liga for c in cs))
        if all(todas <= fdc[c] for c in cs):
            comuns = set.intersection(*(set(tg.get(c, {})) for c in cs))
            r = any(len({tg[c][f] for c in cs}) > 1 for f in comuns)
    if cache is not None:
        cache[ch] = r
    return r


def _fases_comuns(nivel: dict, fases: dict, n: int) -> tuple[frozenset, bool] | None:
    """D-268 (Guilherme, 30/12/2026), com o alcance da D-295 (30/12/2026): só quando há isento, isto é, quando os clubes
    comparados (os que chegaram à mesma fase, o nível n) não jogaram as mesmas fases (fora desempates e o grupo do
    rebaixamento); aí contam só as fases que todos jogaram: a última fase de liga que todos jogaram, não a campanha toda (as
    fases de liga do mesmo nível somam: Apertura e Clausura), e o isento não perde por não tê-la jogado; vale também para o
    isento eliminado no mata-mata. D-292 (30/12/2026): quando as fases que todos jogaram são só mata-mata, contam só os jogos
    delas (a Repescagem fica fora: per-3 2015-2018, RC5-504).
    Sem isento (as mesmas fases), a D-02 A: a campanha toda, com os mata-matas de turno; a disputa do 3º lugar decide o 3º
    antes de qualquer conta (fases.terceiro, na chave). Devolve (as fases que contam, pontos por jogo?) ou None (a campanha).
    Os pontos por jogo (D-247/D-263) só se, numa dessas fases, os clubes vêm de grupos de tamanhos diferentes."""
    cache = getattr(fases, "_d268", None)
    ch = (id(nivel), n)
    if cache is not None and ch in cache:
        return cache[ch]
    fdc = getattr(fases, "fases_do_clube", {}) or {}
    cs = [c for c, x in nivel.items() if x == n]
    r = None
    if len(cs) >= 2 and all(c in fdc for c in cs) and \
            len({fdc[c] for c in cs}) > 1 and getattr(fases, "num_fase", None):
        comuns = frozenset.intersection(*(fdc[c] for c in cs))
        liga = comuns & (getattr(fases, "fases_liga", set()) or set())
        of = getattr(fases, "ordem_fase", {}) or {}
        if liga:
            topo = max(of.get(f, (0, 0))[0] for f in liga)
            conta = frozenset(f for f in liga if of.get(f, (0, 0))[0] == topo)
        else:
            conta = comuns
        # isento é quem entrou depois: as fases que nem todos jogaram ficam todas abaixo (nível menor) das que contam (a
        # Repescagem antes das oitavas, a 1ª fase antes da 2ª). Fases de outro torneio do ano (o mata-mata do Apertura,
        # a final do Clausura, ven-1 2016) ou acima das que contam não são isenção: a campanha toda, como antes
        resto = frozenset().union(*(fdc[c] for c in cs)) - comuns
        if conta and not all(of.get(f, (0, 0))[0] < min(of.get(g, (0, 0))[0] for g in conta) for f in resto):
            conta = frozenset()
        if conta:
            tg = getattr(fases, "tam_grupo", {}) or {}
            ppj = getattr(fases, "grupos_desiguais", False) and \
                any(len({tg[c][f] for c in cs if f in tg.get(c, {})}) > 1 for f in conta)
            r = (conta, ppj)
    if cache is not None:
        cache[ch] = r
    return r


def _media(gp: int, sg: int):
    """Média de gols (gols pró / gols contra; sem gol contra, acima de qualquer média, pelos gols pró)."""
    from fractions import Fraction
    gc = gp - sg
    return Fraction(gp, gc) if gc > 0 else Fraction(10 ** 6 + gp)


def chave(c: str, nivel: dict, fases: dict, pts: int, sg: int, gp: int, j: int | None = None) -> tuple:
    """Ordenação pela D-02: fase alcançada; na fase de liga mais alta que o clube jogou (se é a do seu nível), a posição
    nela; depois os pontos da campanha toda, saldo e gols pró (o critério oficial das ligas da América do Sul).
    D-263 (Guilherme, 29/12/2026), a regra comum da ordem:
    1) a fase alcançada (D-02);
    2) os pontos POR JOGO (D-247), depois saldo e gols pró por jogo, só entre os eliminados na mesma fase vindos de
       grupos de tamanhos diferentes (por_jogo); o 95cd0159 os ligava para todo clube com nivel > 0 (RC5-454 a 463,
       RC5-470);
    3) senão, os números crus e o desempate oficial;
    4) a classificação que a página publica (fases.ordem_pagina: Tabla Acumulada, Tabla de reclasificación) vale dentro
       da fase alcançada, no lugar dos números da campanha, depois da ordem da fase de liga mais alta do nível (D-02; D-74;
       RC5-455, RC5-457, RC5-462): antes dela, a tabla de reclasificación (só pontos) desfazia a ordem dos quadrangulares
       da col-2 (2016, 2018, 2021-II: o 3º mudava);
    5) o vencedor da disputa do 3º lugar fica acima do perdedor (fases.terceiro; RC5-454);
    6) D-268 e D-292 (30/12/2026): entre os do mesmo nível que não jogaram todos as mesmas fases (o isento de uma fase, quem
       veio da repescagem), no lugar da campanha toda, os números só das fases que todos jogaram (_fases_comuns);
    7) o desempate depois dos pontos: saldo e gols pró, ou a média de gols onde a liga põe fases.desempate = "media"
       (RC5-498: o goal average das edições antigas da Argentina).
    j: os jogos da campanha (os mesmos dos pontos). Sem j (ou j = 0), os números crus."""
    from fractions import Fraction
    f = fases.get(c)
    na_fase = f[1:] if f and f[0] == nivel[c] else (99,)
    t3 = (getattr(fases, "terceiro", {}) or {}).get(c, 2)
    op = getattr(fases, "ordem_pagina", None)
    pg = (op.get(c, 999),) if op else ()
    media = getattr(fases, "desempate", "saldo") == "media"
    if (fc := _fases_comuns(nivel, fases, nivel[c])) is not None:   # D-268, D-292
        conta, ppj = fc
        x = [0, 0, 0, 0]
        for fs, y in (getattr(fases, "num_fase", {}) or {}).get(c, {}).items():
            if fs in conta:
                x = [a + b for a, b in zip(x, y)]
        pts, sg, gp, j = x
        if ppj and j:
            return (-nivel[c], t3, *na_fase, *pg, -Fraction(pts, j), -Fraction(sg, j), -Fraction(gp, j), c)
        if media:
            return (-nivel[c], t3, *na_fase, *pg, -pts, -_media(gp, sg), -gp, c)
        return (-nivel[c], t3, *na_fase, *pg, -pts, -sg, -gp, c)
    if j and None not in (pts, sg, gp) and por_jogo(nivel, fases, nivel[c]):
        return (-nivel[c], t3, *na_fase, *pg, -Fraction(pts, j), -Fraction(sg, j), -Fraction(gp, j), c)
    if media and None not in (pts, sg, gp):
        return (-nivel[c], t3, *na_fase, *pg, -pts, -_media(gp, sg), -gp, c)
    return (-nivel[c], t3, *na_fase, *pg, -pts, -sg, -gp, c)


def ordem_publicada(tabelas: list, clube_de, clubes: list[str], jogos: dict[str, int]) -> tuple[dict | None, str]:
    """D-263, item 4, e D-74 (RC5-455, RC5-457, RC5-462): a classificação que a página publica para a edição (Tabla de
    reclasificación da col-2, Tabla Acumulada da per-3), como {clube: posição}, para a chave() usar dentro da fase alcançada
    (fases.ordem_pagina). Vale a tabela (rsssf_sul.Tabela, a última da lista que serve) com todos os clubes da edição e o
    número de jogos de cada um igual ao esperado (jogos: {clube: J} dos jogos que a tabela soma); senão nenhuma.
    clube_de(nome) -> clube. Devolve (ordem ou None, a prova ou o motivo)."""
    motivo = "sem a tabela na página"
    for t in reversed(tabelas):
        m: dict[str, dict] = {}
        for r in t.linhas:
            c = clube_de(r["nome"])
            if c:
                m[c] = r
        prova = f"{getattr(t, 'fonte', '')}:{t.linha}"
        if set(m) != set(clubes):
            motivo = (f"{prova}: clubes diferentes (fora da tabela: {sorted(set(clubes) - set(m))}; "
                      f"só na tabela: {sorted(set(m) - set(clubes))})")
            continue
        dif = [f"{c} {m[c]['j']} x {jogos.get(c, 0)}" for c in clubes if m[c]["j"] != jogos.get(c, 0)]
        # até 10% dos clubes com 1 ou 2 jogos de diferença (os desclassificados da Liga 3 2026, Corazón de León e José
        # María Arguedas, com 14 jogos na tabela e 16 no pacote, os W.O. do fim): a tabela ainda é a da edição
        leve = len(dif) <= len(clubes) // 10 and all(abs(m[c]["j"] - jogos.get(c, 0)) <= 2 for c in clubes)
        if dif and not leve:
            motivo = f"{prova}: jogos diferentes ({'; '.join(dif[:6])}{' ...' if len(dif) > 6 else ''})"
            continue
        return {c: int(r["pos"]) for c, r in m.items()}, prova + (f" (jogos diferentes: {'; '.join(dif)})" if dif else "")
    return None, motivo


def ordena_desempates(linhas: list[dict], jogos: list[dict], nivel: dict, pts_de, pv: int, fases: dict | None = None,
                      tabelas: list[dict] | None = None) -> None:
    """RC5-137 (26/12/2026): os jogos das fases "Desempate ..." ficam fora dos números da campanha (plano de coleta,
    "Desempate fora da tabela"), mas a ordem entre os clubes empatados continua decidida por eles. Cada desempate (os
    clubes ligados pelos jogos de uma fase "Desempate ...") só mexe na ordem quando todos os clubes estão na classificação,
    no mesmo nível de fase e empatados: com os mesmos pontos da ordenação (pts_de(linha)) ou com os mesmos pontos na fase
    de liga mais alta do nível deles (fases, de ordem_fases: o grupo final de 1964 da arg-2). Aí eles trocam de lugar
    entre si, nas mesmas posições, pela ordem do desempate: entre dois, o vencedor da série (vencedor; com 3 jogos ou
    mais, o jogo extra decide); entre três ou mais, os pontos nos jogos do desempate (empate neles: a ordem de antes,
    porque o desempate só decidiu a vaga). O desempate entre clubes de pontos diferentes (rebaixamento por promédio, vaga
    de uma fase ou de outra tabela) e a promoção contra a 1ª divisão (o clube de lá não está na classificação) não mexem
    na ordem.
    RC5-418 (29/12/2026; D-74 A): entre três ou mais empatados nos pontos do desempate, se a página publica a tabela do
    desempate (tabelas, a fase com o mesmo nome) com a posição de todos, vale a ordem dela (arg-2 1963: 2 Sarmiento,
    3 Unión, 4 San Telmo, os três com 2 pontos; antes ficava a ordem sem número da tabela regular).
    Era uma cópia local em bol-1, ven-1, arg-2, col-2 e uru-2 (RC5-137); comum desde 29/12/2026, usada também na par-1
    (RC5-405)."""
    por_fase: dict[str, list[dict]] = defaultdict(list)
    for j in jogos:
        if eh_desempate(j["fase"]) and j["m"] and j["v"] and j["m"] != j["v"]:
            por_fase[j["fase"]].append(j)
    fases = fases or {}
    # RC5-469 (30/12/2026): o desempate que não terminou (um jogo "n/p": o triangular pelo 2º lugar de 1947 da uru-1, sem
    # vice pela D-22 c) não decide a ordem: fica a de antes (a da tabela da página)
    incompleto = {f for f, js in por_fase.items() if any(j.get("esp") == "n/p" for j in js)}

    def empatados(cs: set[str], idx: dict) -> bool:
        if len({nivel[c] for c in cs}) > 1:
            return False
        pts = {pts_de(linhas[idx[c]]) for c in cs}
        if len(pts) == 1 and None not in pts:
            return True
        fs = [fases.get(c) for c in cs]
        return all(f and f[0] == nivel[c] for f, c in zip(fs, cs)) and len({(f[0], f[2]) for f in fs}) == 1

    for f in sorted(por_fase, key=lambda f: min(k for k, j in enumerate(jogos) if j["fase"] == f)):
        if f in incompleto:
            continue
        js = por_fase[f]
        comps: list[set[str]] = []   # clubes ligados pelos jogos da fase (dois desempates com o mesmo nome no ano)
        for j in js:
            par = {j["m"], j["v"]}
            juntos = [c for c in comps if c & par]
            novo = set().union(par, *juntos)
            comps = [c for c in comps if not c & par] + [novo]
        for cs in comps:
            idx = {r["clube"]: k for k, r in enumerate(linhas)}
            if any(c not in idx for c in cs) or not empatados(cs, idx):
                continue
            jc = [j for j in js if j["m"] in cs]
            if len(cs) == 2:
                vp = (vencedor(jc[-1:]) if len(jc) >= 3 else None) or vencedor(jc)
                if not vp:
                    continue
                ordem = list(vp)
            else:
                t = _tabela_jogos(jc, pv)
                pos_pub: dict[str, int] = {}   # RC5-418: posição na tabela publicada do desempate (D-74 A)
                for tb in tabelas or ():
                    if tb["t"].fase == f:
                        pp = {r["clube"]: int(r["pos"]) for r in tb["linhas"] if r["clube"] in cs and r.get("pos")}
                        if set(pp) == cs:
                            pos_pub = pp
                            break
                ordem = sorted(cs, key=lambda c: (-t[c][0], pos_pub.get(c, 0), idx[c]))
            vagas = sorted(idx[c] for c in cs)
            novas = [linhas[idx[c]] for c in ordem]
            for k, r in zip(vagas, novas):
                linhas[k] = r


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
