"""Junta as fontes da 1ª divisão de Aruba e grava o pacote em data/coleta/aru-1/pacote/ e o relatório em docs/coleta/aru-1.md.

Fonte: RSSSF (lista de campeões arubachamp.html; uma página por temporada, arubaAA.html e arubaAAAA.html, e as seções de
Aruba das páginas das Antilhas Holandesas, nedantAA.html: jogos, autores dos gols e tabelas). Copiado de
coleta/blz-1/importar.py em 22/12/2026 (a ESPN não cobre a liga).

Uso: python coleta/aru-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import outras_fontes  # noqa: E402
from clubes_aru import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS, NAO_REBAIXADOS, REBAIXADOS_OUTRAS_FONTES  # noqa: E402
from ler_rsssf import VICES_PAGINA, campeoes  # noqa: E402
import classificacao_comum  # noqa: E402
import rsssf_concacaf  # noqa: E402
import nomes_ogol  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Segunda fase": 1, "Fase final": 3,
              "Quartas de final": 3, "Semifinal": 4, "Final": 6, "Desempate do título": 6, "Final dos grupos": 4, "Repescagem": 1,
              "Finalíssima": 7, "Triangulares": 4, "Disputa do 3º lugar": 4,
              "Disputa do 5º ao 8º lugar": 3,
              "Desempate do 2º lugar": 3}   # Aruba: 1954 (o vice) e 2003/04 (a vaga na final, depois da fase final)
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
# edições com parte dos jogos em que a classificação vai pela fase alcançada (como na lca-1)
ORDEM_POR_FASE: set[str] = set()
# tabela da classificação escolhida à mão (página:linha), como na vin-1
TABELA_CLASSIFICACAO: dict[str, str] = {
    "2019/20": "aruba2020:177",   # abandonado: a tabela da parada ("Table at abandonment"), que o leitor marca como parcial
    "1933/34": "aruba34:68",      # abandonado: a última tabela da página ("Table (May 21, 1934)"); os jogos são só parte
    # só as tabelas e parte dos jogos: a tabela da fase final (os outros clubes entram depois, na ordem da fase regular)
    "1976": "nedant76:162", "1977": "nedant77:256", "1981": "aruba81:95", "1993": "aruba93:29", "1994": "aruba94:27",
    "2002": "aruba02:192", "2011/12": "aruba2012:47",
}
# edições só com as tabelas (ou com parte dos jogos) em que a tabela da classificação tem só os de cima (a fase final, o
# "Top Final Table"): os outros clubes entram depois, na ordem das tabelas das fases anteriores (página:linha)
COMPLETA_COM: dict[str, list[str]] = {
    "1973": ["nedant73:95"], "1976": ["nedant76:123"], "1977": ["nedant77:192"], "1981": ["aruba81:51"],
    "1993": ["aruba93:16"], "1994": ["aruba94:16"], "2002": ["aruba02:117", "aruba02:18"], "2011/12": ["aruba2012:26"],
}
# tabela que repete os pontos da fase de antes (2002: a fase semifinal com os pontos da fase regular, ARU1-002): os pontos são
# os da conta V-E-D da tabela, sem ajuste, com a nota. "página:linha" -> nota
PONTOS_REPETIDOS: dict[str, str] = {
    "aruba02:117": "a página repete na fase semifinal os pontos da fase regular (os pontos aqui são os da fase semifinal; ARU1-002)",
}
# motivo da punição que a página escreve (ARU1-004): (temporada, clube) -> (ajuste que a página dá, ou None para o da conta,
# motivo). Os outros "[-N]" sem motivo na página ficam com "a página tira N ponto(s) sem dizer o motivo"
_ABANDONO_51 = "pontos tirados por abandonar jogos (a página: \"Hollandia and Volharding had all their points deducted for abandoning matches\")"
MOTIVO_AJUSTE: dict[tuple[str, str], tuple[int | None, str]] = {
    ("1951", "Hollandia (Aruba)"): (None, _ABANDONO_51),
    ("1951", "Volharding (Aruba)"): (None, _ABANDONO_51),
    ("1953/54", "San Nicolas Juniors"): (-10, "a página tira 10 pontos (\"[-10]\"; os pontos ficam 0): o clube desistiu antes do "
                                              "último jogo, depois de faltar a quatro (\"withdrew from the league before their last "
                                              "match (after failing to honour four earlier fixtures)\")"),
    ("1963/64", "Tropical"): (None, "1 ponto tirado pelo abandono do jogo com o R.C.A. (a página: \"Tropical 1 point deducted for "
                                    "abandonment match against R.C.A.\")"),
    ("1970/71", "San Nicolas Juniors"): (None, "1 ponto tirado por abandonar o jogo com o Estrella (a página: \"San Nicolas Juniors "
                                               "1 point deducted for abandoning match against Estrella\")"),
    ("2009/10", "Bubali"): (None, "1 ponto tirado pelo abandono do jogo da 5ª rodada (a página: \"Bubali 1 point deducted due to "
                                  "abandonment match round 5\")"),
    ("2015/16", "Bubali"): (None, "1 ponto tirado (a página: \"Bubali 1 point deducted\", sem o motivo)"),
    ("2016/17", "Independiente Caravel"): (None, "1 ponto tirado pelo abandono do jogo com o Bubali de 10/03/2017 (a página: "
                                                 "\"abandoned at 1-2 in 80'; result stood; Caravel 1 point deducted\")"),
}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p", "emp": "emp"}.get(esp, "")


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    difs = conferir_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    clubes = sorted({x for j in jogos for x in (j["m"], j["v"]) if x})
    if e.sem_jogos or e.incompleta:   # sem jogos (ou com parte deles): os clubes são também os da tabela final
        clubes = sorted(set(clubes) | {r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    calc = soma(jogos, set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (arubachamp.html)
    camp_txt = "" if e.sem_campeao else (e.campeao_rsssf or cps.get(e.temporada, "") or WIKI.get(e.temporada, ""))
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    pontos = lambda v, e_, d: pv * v + e_
    # entre as tabelas que fecham com os jogos e trazem todos os clubes, a de mais jogos (a acumulada do ano, quando há)
    ts = [tb for tb in p["tabelas"] if not tb.get("acumulada") and tb.get("ok")]
    # tabela cortada em duas pela linha de rebaixamento ("- - - -"): as duas partes seguidas da mesma página viram uma
    ts += [{**a, "linhas": a["linhas"] + b["linhas"]} for a, b in zip(ts, ts[1:])
           if a["fonte"] == b["fonte"] and not {r["clube"] for r in a["linhas"]} & {r["clube"] for r in b["linhas"]} and
           b["linhas"][0]["pos"] == len(a["linhas"]) + 1]
    cands = [tb for tb in ts if {r["clube"] for r in tb["linhas"]} == set(clubes)]
    pub = max(cands, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"]), default=None)
    if e.sem_jogos or e.incompleta:   # sem jogos: as tabelas publicadas são a classificação
        ts = [tb for tb in p["tabelas"] if tb.get("sem_conferencia")]
        pub = None
    if pub is None and not {r["clube"] for tb in ts for r in tb["linhas"]} >= set(clubes):
        # as tabelas que fecham com os jogos não cobrem todos os clubes (uma conferência diverge, como em 2004): entram todas
        # as tabelas publicadas da fase regular
        ts = [tb for tb in p["tabelas"] if not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"))]
    if pub is None and ts:
        # conferências / divisões: junta as tabelas de clubes diferentes, a maior primeiro (no ano com dois turnos, fica o
        # turno de mais jogos), e ordena por pontos, saldo e gols pró
        juntas, vistos = [], set()
        for tb in sorted(ts, key=lambda tb: -sum(r["j"] or 0 for r in tb["linhas"])):
            cs = {r["clube"] for r in tb["linhas"]}
            if not cs & vistos and tb["t"].fase == "":
                juntas.append(tb)
                vistos |= cs
        ls_ = [r for tb in juntas for r in tb["linhas"]]
        ls_.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        if juntas:
            pub = {**juntas[0], "linhas": ls_, "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in juntas))}
    if e.temporada in TABELA_CLASSIFICACAO:
        pub = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == TABELA_CLASSIFICACAO[e.temporada])
    if (e.sem_jogos or e.incompleta) and e.temporada not in TABELA_CLASSIFICACAO:
        # tabela final só com pontos (1974: " 2.Estrella  14  22  Qualified"; como na cuw-1, CUW1-005), misturada com linhas
        # completas e com V, E e D sem os gols (1973: "Top Final Table"): vale quando tem mais jogos ou mais clubes
        from ler_rsssf import linhas as _ls_pagina
        for pg, ini, fim in list(e.trechos) + list(e.tabelas):
            sp = classificacao_comum.tabela_so_pontos(_ls_pagina(pg), ini or 0, fim or 10 ** 6, clube, e.ano_inicio, pg,
                                                      re.compile(r"^((Final |Top Final )?Table\b.*|Final Standings|Final Ranking):?\s*$", re.I),
                                                      misturada=True)
            if sp and (pub is None or max(r["j"] or 0 for r in sp) > max(r["j"] or 0 for r in pub["linhas"]) or
                       len(sp) > len(pub["linhas"])):
                pub = {"linhas": sp, "fonte": pg}
                break
    for chave_t in COMPLETA_COM.get(e.temporada, []) if pub else []:
        extra = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == chave_t)
        dentro = {r["clube"] for r in pub["linhas"]}
        novas = [r for r in extra["linhas"] if r["clube"] not in dentro]
        if chave_t in PONTOS_REPETIDOS:   # (ARU1-002)
            novas = [{**r, "pts": pontos(r["v"], r["e"], r["d"]), "nota": PONTOS_REPETIDOS[chave_t]} for r in novas]
        pub = {**pub, "linhas": pub["linhas"] + novas}
    linhas = []
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            # 1974 (pontos_fora): o ajuste é o que os pênaltis dos empates deram além de 1 ponto por empate (HON1-005)
            ajuste = (None if None in (r["v"], r["e"], r["d"], r["pts"])
                      else r["pts"] - pontos(r["v"], r["e"], r["d"]))
            linhas.append({"clube": r["clube"], "pos_pagina": r.get("pos"), "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": ajuste, "obs": r.get("obs", ""), **({"nota": r["nota"]} if r.get("nota") else {}),
                           "motivo_ajuste": e.pontos_fora and ("pontos dos pênaltis nos empates (o ajuste é a diferença para "
                                                               f"{pv} por vitória e 1 por empate; HON1-005)"),
                           "fonte": f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    elif e.sem_jogos or e.incompleta:   # sem tabela: só o campeão e o vice (anos sem página e era amadora)
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "",
                               "fonte": ("RSSSF (o vice da final, na página da temporada)"
                                         if c != campeao and e.temporada in VICES_PAGINA
                                         else "lista de campeões da RSSSF (arubachamp.html)")})
    else:
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pontos(x[1], x[2], x[3]),
                           "ajuste": 0, "obs": "", "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    # (nos anos sem jogos a classificação é a tabela do ano; campeão e vice da lista podem não estar nela: entram no topo,
    # sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (arubachamp.html)"}
    if campeao and linhas and not any(r["clube"] == campeao for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(0, sem_campanha(campeao))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista (da RSSSF; da Wikipédia onde ela não tem) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and vice != campeao and linhas and not any(r["clube"] == vice for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(1, sem_campanha(vice))
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    # clube da fase de liga fora da tabela escolhida (revisão de 03/12, SUR1-003)
    classificacao_comum.completar(linhas, clubes, calc, p["tabelas"], p["jogos"], pontos, bool(e.sem_jogos or e.incompleta))
    if not (e.sem_jogos or e.incompleta):   # D-02 (revisão de 03/12): fase alcançada; números de todos os jogos
        linhas = classificacao_comum.d02(linhas, nivel, calc, campeao, vice, p["tabelas"], pontos, p["jogos"])
    elif e.temporada in ORDEM_POR_FASE and linhas:
        # tabelas dos grupos completas e o mata-mata na página (faltam só os jogos dos grupos): a fase alcançada manda, a ordem
        # da tabela vale dentro de cada fase, e o vencedor da disputa do 3º lugar fica em 3º (como na D-02)
        teto = nivel.get(campeao, 0)
        for c in sorted(c for c in clubes if nivel.get(c, 0) > 0 and all(r["clube"] != c for r in linhas)):
            linhas.append({**sem_campanha(c), "fonte": "RSSSF (o mata-mata da página: a fase alcançada)"})
        terceiro = {classificacao_comum._vencedor(j) for j in p["jogos"] if j["fase"] == "Disputa do 3º lugar"} - {None}
        linhas.sort(key=lambda r: (-min(nivel.get(r["clube"], 0), teto), r["clube"] not in terceiro))
        if campeao and linhas[0]["clube"] != campeao:
            linhas.insert(0, linhas.pop(next(k for k, r in enumerate(linhas) if r["clube"] == campeao)))
    classificacao_comum.rebaixados_do_ano(linhas, p["tabelas"], e, EDICOES, clube)
    # rebaixados e não rebaixados das listas da liga (um ou vários clubes por edição; quem não está na classificação
    # entra no fim, sem números: revisão de 24/12)
    classificacao_comum.listas_rebaixados(linhas, e, clube, REBAIXADOS_OUTRAS_FONTES, NAO_REBAIXADOS)
    # motivo da punição de pontos (ARU1-004): o da página, quando ela escreve; "[-N]" sem motivo, dito assim
    for r in linhas:
        if (e.temporada, r["clube"]) in MOTIVO_AJUSTE:
            aj, motivo = MOTIVO_AJUSTE[(e.temporada, r["clube"])]
            r["ajuste"] = aj if aj is not None else r["ajuste"]
            r["motivo_ajuste"] = motivo
        elif r.get("ajuste") and not r.get("motivo_ajuste") and (m := re.search(r"\[\s*-\s*(\d+)\s*\]", r.get("obs") or "")):
            n_ = int(m.group(1))
            r["motivo_ajuste"] = (f"a página tira {n_} ponto{'s' if n_ > 1 else ''} (\"[-{n_}]\") sem dizer o motivo" +
                                  (f"; a conta V-E-D dá {-r['ajuste']} a mais que os pontos da página" if -r["ajuste"] != n_ else ""))
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.sem_jogos or e.incompleta:   # só a tabela da página: a posição publicada, com os buracos dela (SUR1-001)
        classificacao_comum.posicao_da_pagina(linhas)
    return linhas


def situacao(r: dict, campeao: str | None, k: int) -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao and not r.get("sem_posicao"):   # edição sem campeão não tem vice (D-31; MEX1-001, CUW1-002)
        return "vice"
    if classificacao_comum.REBAIXADO.search(r.get("obs") or ""):   # não quem só foi à repescagem (item 7, revisão de 03/12)
        return "rebaixado"
    return ""


def _csv(arquivo: str, cab: list[str], linhas: list[list]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        for l in linhas:
            w.writerow(["" if x is None else x for x in l])


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Campeonato Arubano", "nome_curto": "Arubano", "tipo": "liga", "nivel": 1,
        "pais": "ARU", "pais_nome": "Aruba", "regiao": None, "confederacao": "CONCACAF",
        "rotulo_painel": "Arubano", "menu_painel": "Aruba · 1ª divisão", "do_painel": "do Campeonato Arubano",
        "o_painel": "o Campeonato Arubano",
        "observacao": "Liga da A.V.B. (Arubaanse Voetbal Bond) de 1930/31 (o Escudo Rodger) a 2025/26 (a Division di Honor), "
                      "uma edição por título da lista de campeões da RSSSF (87 títulos, com o vice; 1944 com o campeão "
                      "desconhecido), e 1933/34 e 2019/20, abandonados sem campeão. De 1960 a 1985 o campeão e o vice iam para "
                      "a Kopa Antiano das Antilhas Holandesas; até 1974 pontos corridos, depois fase regular e playoffs. Até "
                      "2002 muitos anos só com o campeão, só com a tabela ou com parte dos jogos; de 2003/04 em diante os "
                      "jogos das páginas da RSSSF. A LIPROF de 1990 (liga dissidente) e o Torneo AVB 2021 ficam de fora."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    _csv("paises.csv", ["codigo", "nome", "confederacao"], [["ARU", "Aruba", "CONCACAF"]])
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = eh_mata(f) or (f == "Liguilla" and not grupos)
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = outras_fontes.ogol(e, p["jogos"])
        es = outras_fontes.espn(e, p["jogos"])
        d["ogol"], d["espn"] = og, es
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"ogol:{g[nm]}"].append(e.ano_inicio)
            x = j["j"]
            if (g["gols_mandante"], g["gols_visitante"]) != (x.gm, x.gv) and x.gm is not None and g["gols_mandante"] is not None:
                d["log"].append(f"placar diferente no ogol — {j['m']} x {j['v']} ({x.data}): RSSSF {x.gm}-{x.gv}, ogol "
                                f"{g['gols_mandante']}-{g['gols_visitante']}; fica o da RSSSF")
            dd = outras_fontes._dia(g["data"])
            dr = outras_fontes._dia(x.data)
            if dr and dd and abs(dr - dd) > 3:
                d["log"].append(f"data diferente no ogol — {j['m']} x {j['v']}: RSSSF {x.data}, ogol {g['data']}; fica a da RSSSF")
        for k, g in es["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"espn:{g[nm]}"].append(e.ano_inicio)
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                pref = "espn" if x.texto.startswith("espn:") else "wikipedia" if x.texto.startswith("wiki") else "rsssf"
                nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pref}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    esp = "awd"
                elif x and x.nota in ("bt", "lt"):   # "A bt B": a página diz só quem venceu (como no sur-1)
                    obs.append(rsssf_concacaf.so_vencedor_obs(venc, x))   # com a nota da página, se houver (RC5-227)
                    esp = "vit_m" if j["esp"] == "wo_m" else "vit_v"   # vitória sem placar, não W.O. (LCA1-007, VIN1-009; painel desde eec35fa2)
                    if x.intervalo:   # a data de um intervalo, que o leitor comum guarda à parte nos "bt"/"lt" (RC5-153, RC5-156)
                        obs.append(x.intervalo)
                else:
                    obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if j["esp"] == "emp":   # "A drw B": empate sem placar conhecido (leitor comum; revisão de 24/12, como ATG1-006)
                obs.append("empate sem placar conhecido (a página diz só drw)")
                gm = gv = None
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            if j["esp"] == "n/p" and gm is not None:   # não disputado (2025: a ESPN traz um placar, a RSSSF diz que não houve)
                obs.append(f"não disputado; a ESPN registra {gm}-{gv}")
                gm = gv = None
            if x and x.nota and x.nota not in ("bt", "lt"):
                obs.append(x.nota)
            if j["grupo"] == "Interzonal":
                obs.append("jogo interzonal")
            texto_autores = x.gols_texto if x else ""
            publico = autores.publico(texto_autores) if texto_autores else None
            sep = None
            if x and gm is not None and esp == "" and autores.eh_autores(texto_autores):
                sep = autores.separar(texto_autores, gm, gv)
            if gm is not None:
                gols_ed += gm + gv
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, g["jogador"], g["minuto"], g["acrescimo"], g["tipo"], "RSSSF"])
                        autor_ed += 1
            if ex:
                for lado, jog, mi, tp in ex.get("gols", []):
                    L["gols"].append([pid, lado, jog, mi, None, tp, "RSSSF"])
                    autor_ed += 1
                if ex.get("obs"):
                    obs.append(ex["obs"])
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local)
            cidade = (ex or {}).get("cidade")
            rodada, data, hora = (x.rodada if x else None), (x.data if x else ex.get("data")), None
            base = ("espn" if x.texto.startswith("espn:") else "wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else "rsssf"
            fonte_id = ((x.texto if base == "espn" else f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else f"rsssf:{x.texto}")
                        if x else ex["fonte_id"])
            k = idx[id(j)]
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = rsssf_concacaf.dia_de_fonte(data, go["data"] if go["data"][:4] != "0000" else None, "ogol", obs)   # D-245
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                data = rsssf_concacaf.dia_de_fonte(data, loc.date().isoformat(), "ESPN", obs)   # D-245
                estadio = ge.get("estadio") or estadio
                cidade = ge.get("cidade") or cidade
                publico = publico or (ge.get("publico") or None)
                gl, ct = outras_fontes.lances_espn(ge)
                if gm is not None and esp == "" and sum(1 for g in gl if g["lado"] == "home") == gm and                         sum(1 for g in gl if g["lado"] == "away") == gv and all(g["jogador"] for g in gl):
                    if sep:   # a ESPN traz o minuto: troca os gols da RSSSF pelos dela
                        L["gols"] = [r for r in L["gols"] if r[0] != pid]
                        autor_ed -= gm + gv
                    for g in gl:
                        L["gols"].append([pid, j["m"] if g["lado"] == "home" else j["v"], g["jogador"], g["minuto"], g["acrescimo"],
                                          g["tipo"], "ESPN"])
                        autor_ed += 1
                    sep = sep or True
                for c in ct:
                    if c["jogador"]:
                        L["cartoes"].append([pid, j["m"] if c["lado"] == "home" else j["v"], c["jogador"], c["minuto"], c["acrescimo"],
                                             c["cor"], "ESPN"])
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, publico,
                                  {"espn": "ESPN", "wikipedia": "Wikipédia (es)"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, classificacao_comum.posicao_csv(r), r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"]), r["fonte"],
                                             classificacao_comum.nota_classificacao(r, situacao(r, d["campeao"], r["pos"]))])
            if r["clube"] in CLUBES and r["fonte"].startswith("lista de campeões"):   # clube só da lista de campeões (1912-1921)
                so_tabela[r["clube"]][f"wikipedia:{r['clube']}"].append(e.ano_inicio)
            elif r["clube"] in CLUBES:   # clube só da tabela só com pontos (Juventus, 1999) também entra no clubes.csv
                so_tabela[r["clube"]][f"rsssf:{r['clube']}"].append(e.ano_inicio)
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"] != "bolhist" else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: a lista da liga (TOPS). A contagem dos gols com autor sozinha é uma fonte só e não entra (D-75;
        # revisão de 24/12: NCA1-005, BLZ1-006, VIR1-001, BAH1-001, DMA1-003, BRB1-011)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng in tops:
                fonte = TOPS_FONTE[e.temporada]
                if "/" in ctxt:   # "Estudiantes/Carabobo FC": trocou de clube na temporada; fica o último, os dois na fonte
                    partes = [x.strip() for x in ctxt.split("/")]
                    ctxt = partes[-1] if clube(partes[-1], e.ano_inicio) else ctxt
                    fonte += f"; jogou por {' e '.join(partes)}"
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, fonte])
                if (ca := clube(ctxt, e.ano_inicio)) in CLUBES:   # clube só da lista de artilheiros também entra no clubes.csv
                    so_tabela[ca][f"rsssf:{ctxt}"].append(e.ano_inicio)
        # edição
        final = d["final"]
        vice = next((r["clube"] for r in final if r["pos"] == 2 and not r.get("sem_posicao")), "") if d["campeao"] else ""   # edição sem campeão (2022 Clausura): sem vice
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             (("sem jogos (só a tabela final)" if any(r.get("pts") is not None or r.get("j") is not None for r in final[1:]) else "só o campeão e o vice" if vice else "só o campeão" if d["campeao"] else "sem campeão (só a nota)") if e.sem_jogos else
                              ("jogos incompletos; " if e.incompleta else "") + formato(ordem_f, L["fases"], e.temporada)),
                             d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.hist else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] or e.espn else [])),
                             "; ".join(x for x in (e.obs, e.incompleta and f"jogos incompletos: {e.incompleta}", e.sem_campeao,
                                                   e.pontos_fora and f"pontuação: {e.pontos_fora} (a classificação é a tabela publicada)")
                                       if x)])
        n_tab = 0 if e.sem_jogos or e.incompleta else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # nomes do ogol (escudos; revisão de 03/12, CL4-035 e HON1-007): só quando há calendários em data/cache/ogol-aru-1/
    nomes_ogol.acrescentar(SLUG, clube, usados, nomes_fonte)
    for c in sorted(usados):
        cid, prov, pais_c = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov or None, cid or None, pais_c, "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao", "vice",
                         "fontes", "observacao"], L["edicoes"])
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], L["fases"])
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], L["partidas"])
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], L["gols"])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], L["cartoes"])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], L["classificacao_final"])
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates", "derrotas",
                                    "gols_pro", "gols_contra", "pontos", "fonte"], L["tabelas_publicadas"])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], L["artilheiros"])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], L["conferencia"])
    CONF[:] = L["conferencia"]


def esperados(d: dict) -> int:
    """Jogos esperados: pela tabela publicada completa (soma dos jogos / 2) mais os jogos das outras fases; sem ela, os lidos."""
    p = d["p"]
    if d["e"].sem_jogos:
        return 0
    fases_j = {j["fase"] for j in p["jogos"]}
    if {"Apertura", "Clausura"} <= fases_j:   # Apertura e Clausura como fases do ano: uma tabela de cada torneio
        tor = {}
        for tb in p["tabelas"]:
            f = tb["t"].fase
            if f in ("Apertura", "Clausura") and {r["clube"] for r in tb["linhas"]} >= {x for j in p["jogos"] if j["fase"] == f for x in (j["m"], j["v"])}:
                tor.setdefault(f, sum(r["j"] or 0 for r in tb["linhas"]) // 2)
        if len(tor) == 2:
            return sum(tor.values()) + sum(1 for j in p["jogos"] if j["fase"] not in ("Apertura", "Clausura"))
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            fase = tb["t"].fase if tb["fonte"] != "bolhist" else ""
            # tabela agregada do ano (Apertura + Clausura, fases do ano): os jogos dos dois torneios já estão nela
            dentro = {fase} | ({"Apertura", "Clausura"} if fase == "" else set())
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] not in dentro)
    return len(p["jogos"])


def formato(ordem_f: list[str], linhas_fases: list[list], temporada: str) -> str:
    desc = []
    for r in linhas_fases:
        if r[0] != temporada:
            continue
        t = {"liga": "pontos corridos", "grupos": f"{r[4]} grupos", "mata_mata": "mata-mata"}[r[3]]
        if r[2].startswith("Desempate"):
            t = "desempate"
        if not desc or desc[-1] != t:
            desc.append(t)
    if not desc:   # sem fases (só a tabela da página): all([]) dava "mata-mata" (BER1-019)
        return "pontos corridos (só a tabela)"
    return "mata-mata" if all(x == "mata-mata" for x in desc) else " + ".join(desc)


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o motivo quando as fontes deixam ver."""
    p = d["p"]
    saida = []
    ok_por_clube = defaultdict(list)   # tabelas que fecham, por clube
    for tb in p["tabelas"]:
        if tb.get("ok"):
            for r in tb["linhas"]:
                ok_por_clube[r["clube"]].append(tb["fonte"])
    og = d.get("ogol", {}).get("ligado", {})
    ligados = {id(p["jogos"][k]) for k in og}
    for fonte_l, clube_, pub, calc in d["difs"]:
        jogos_c = [j for j in p["jogos"] if clube_ in (j["m"], j["v"]) and j["j"]]
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        if ok_por_clube.get(clube_):
            txt += f" — a outra tabela publicada ({ok_por_clube[clube_][0]}) fecha com os jogos: o erro é desta tabela"
        elif jogos_c and all(id(j) in ligados and (og_g := next(g for k, g in og.items() if p["jogos"][k] is j)) and
                             (og_g["gols_mandante"], og_g["gols_visitante"]) == (j["j"].gm, j["j"].gv) for j in jogos_c):
            txt += " — o ogol traz os mesmos placares para todos os jogos do clube: o erro é da tabela publicada"
        elif (dec := [j for j in jogos_c if j["esp"] in ("awd", "wo_m", "wo_v", "abd", "anulado") and
                      ({j["m"], j["v"]} - {clube_}) & {x[1] for x in d["difs"] if x[0] == fonte_l}]):
            j = dec[0]
            txt += (f" — a diferença vem de {j['m']} x {j['v']} ({j['j'].data or 's/d'}), decidido fora de campo ou abandonado: a "
                    f"tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)")
        elif pub[0] != calc[0]:
            txt += f" — {'faltam' if calc[0] < pub[0] else 'sobram'} {abs(pub[0] - calc[0])} jogo(s) do clube na página"
        else:
            txt += " — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)"
        saida.append(txt)
    return saida


def relatorio(eds: list[dict]) -> None:
    n_ed, n_sem = len(eds), sum(1 for d in eds if d["e"].sem_jogos)
    n_inc = sum(1 for d in eds if d["e"].incompleta)
    linhas = ["# Campeonato Arubano (liga da A.V.B., 1ª divisão de Aruba) — coleta de dados", "",
              "Gerado por `python coleta/aru-1/importar.py`. Pacote em `data/coleta/aru-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por título da A.V.B., como a lista de campeões da RSSSF (`arubachamp.html`, 87 "
              "títulos de 1930/31 a 2025/26, com o vice; 1944 com o campeão desconhecido, Aruba Juniors ou Hollandia), e "
              "1933/34 e 2019/20, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): as três "
              "eras da lista (o Escudo Rodger, 1930/31 a 1959; a era das Antilhas, 1960 a 1985, com a liga de Aruba nas "
              "páginas das Antilhas Holandesas, `nedantAA.html`; e o campeonato depois do status aparte, 1986 a 2025/26). "
              "Ficam de fora a LIPROF de 1990 (a liga dissidente, em itálico na lista), o Torneo AVB 2021 (não oficial), o "
              "futebol da refinaria de Lago (`aruba4856lago.html`), a Kopa Antiano, as copas, as divisões de baixo, a "
              "repescagem contra os clubes da 2ª divisão (Silver League, Promotion/Relegation) e a 2026/27, em andamento.", "",
              f"**Edições sem jogos ({n_sem}) e com parte dos jogos ({n_inc}):** 23 anos só com o campeão (e o vice, quando a "
              "lista dá; 1930/31 e 1989 têm página, mas sem resultados) e 1944, com o campeão desconhecido; 21 só com a "
              "tabela final (1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976); 1933/34, "
              "1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 e 2011/12 com parte dos "
              "jogos. As 26 edições com todos os jogos fecham com as tabelas da página.", "",
              "**Fonte:** RSSSF (`data/coleta/aru-1/rsssf/`). A ESPN não cobre a liga.", "",
              "**Clubes:** nomes e identidades no começo de `coleta/aru-1/clubes_aru.py` (Racing Club Aruba = R.C.A. = RCA "
              "Solito; Deportivo Nacional = Nacional; Juventud Tanki Leendert = JTL; Independiente Caravel e o Independiente "
              "Porto Caravel, da fusão de 2018/19, separados...).", "",
              "**Pontos:** 2 por vitória até 1994, 3 de 1998 em diante (pelas tabelas da página).", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | {d['campeao']} | "
                      f"{d['final'][0]['fonte'] if d['final'] else '-'} |")
    linhas += ["", "## Conferência e correções, edição a edição", ""]
    for d in eds:
        e = d["e"]
        especiais = []
        for j in d["p"]["jogos"]:
            x = j["j"]
            if x and j["esp"] in ("wo_m", "wo_v", "awd", "abd", "anulado", "n/p", "emp"):
                rot = {"wo_m": "W.O./pontos para o mandante", "wo_v": "W.O./pontos para o visitante", "awd": "decidido fora de campo",
                       "abd": "abandonado/suspenso, sem valer", "anulado": "anulado", "n/p": "não jogado",
                       "emp": "empate sem placar conhecido"}[j["esp"]]
                if x.nota in ("bt", "lt"):   # "A bt B": a página diz só quem venceu
                    rot = f"vitória do {'mandante' if j['esp'] == 'wo_m' else 'visitante'} sem placar conhecido"
                placar = f" {x.gm}-{x.gv}" if x.gm is not None else ""
                nota = x.nota if x.nota not in ("bt", "lt") else x.nota_bt
                especiais.append(f"{rot} — {j['m']}{placar} {j['v']} ({x.data or 's/d'}){': ' + nota if nota else ''}")
        og = d.get("ogol") or {}
        fontes = [f"ogol: {len(og.get('ligado', {}))} jogos casados (edição {og['edicao']} do ogol, {og.get('n', 0)} jogos)"]             if og.get("ligado") else []
        es = d.get("espn") or {}
        if es.get("ligado"):
            fontes.append(f"ESPN: {len(es['ligado'])} jogos casados")
        itens = EXPLICACOES.get(e.temporada, []) + ([e.obs] if e.obs else []) + fontes + diagnostico(d) + d["log"] + especiais
        linhas.append(f"### {e.temporada}")
        linhas.append("")
        linhas += [f"- {x}" for x in itens] or ["- sem ocorrências"]
        linhas.append("")
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")


CONF: list = []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cps = campeoes()
    from ler_rsssf import vices, vices_texto
    VICES.update(vices())   # vice da lista de campeões da RSSSF
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
