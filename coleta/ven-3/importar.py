"""Junta as fontes do 3º nível venezuelano (Torneo Aspirantes, Segunda División B, Tercera División) e grava o pacote em
data/coleta/ven-3/pacote/ e o relatório em docs/coleta/ven-3.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção do 3º nível das páginas anuais (data/coleta/ven-1/rsssf/, só leitura): jogos e tabelas de
  2004/05 a 2010/11 e as fases finais da Tercera de 2016 a 2024; a lista de campeões e vices (venez3champ.html, 1999/00 a
  2024).
- Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py; páginas "Segunda División B de Venezuela <aaaa-aa>" e
  "Tercera División de Venezuela <ano>"): jogos e tabelas de 2009/10 em diante (nas edições com a RSSSF, só as fases de
  wiki_fases e a conferência); a lista do artigo "Tercera División de Venezuela" dá o campeão e o vice de 2026.
- A ESPN e o ogol não têm o 3º nível venezuelano.

Uso: python coleta/ven-3/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import ajustes_sul  # noqa: E402
import ordem_final  # noqa: E402
import rebaixados_sul  # noqa: E402
from clubes_ven3 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (Apertura e Clausura) ficam no nível 0 e as
# fases dentro deles valem até 5: só a final do ano (sem prefixo) decide o título. Desempates, o grupo do rebaixamento e a
# promoção contra a 1ª divisão ficam no 0.
NIVEL_FASE = {"": 0, "Segunda fase": 1, "Desempate do 2º lugar": 0, "Desempate do acesso": 0, PROMOCAO: 0,
              "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Fase preliminar": 2, "Oitavas de final": 2,
              "Quartas de final": 3, "Quadrangulares semifinais": 4, "Liguillas": 4, "Fase final": 5, "Quadrangulares finais": 5,
              "Hexagonal final": 5, "Semifinal": 5, "Final": 6}


# VEN3-012 (24/12/2026): em 2006/07 o Clausura é a fase do título (os 3 primeiros de cada grupo do Apertura com os 6 piores do
# Apertura da 2ª divisão; os 3 últimos de cada grupo do Apertura caíram ao Aspirantes e não o jogam): fase final de liga
NIVEL_ED: dict[str, dict[str, int]] = {"2006/07": {"Clausura": 1}}


def nivel_fase(f: str, temporada: str = "") -> int:
    if f in NIVEL_ED.get(temporada, {}):
        return NIVEL_ED[temporada][f]
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


def grupos_pelas_tabelas(p: dict) -> None:
    """VEN3-011 (24/12/2026): de 2006/07 a 2010/11 a RSSSF dá as tabelas dos grupos (com o nome) e depois as rodadas de todos
    os grupos juntas (com as "Intergrupos"): nas fases em que nenhum jogo tem grupo e as tabelas da fase têm dois grupos
    ou mais, sem clube em comum, o grupo de cada jogo sai das tabelas; jogo entre clubes de grupos diferentes é
    interzonal."""
    for fase in sorted({j["fase"] for j in p["jogos"]}):
        js = [j for j in p["jogos"] if j["fase"] == fase]
        if any(j["grupo"] for j in js):
            continue
        tabs: list[tuple[str, frozenset]] = []
        for tb in p["tabelas"]:
            cs = frozenset(r["clube"] for r in tb["linhas"] if r["clube"])
            if tb["t"].fase == fase and tb["t"].grupo and cs and all(cs != x for _, x in tabs):
                tabs.append((tb["t"].grupo, cs))
        if len(tabs) < 2 or any(a & b for k, (_, a) in enumerate(tabs) for _, b in tabs[k + 1:]):
            continue
        nome = {c: g for g, cs in tabs for c in cs}
        for j in js:
            gm_, gv_ = nome.get(j["m"]), nome.get(j["v"])
            j["grupo"] = gm_ if gm_ and gm_ == gv_ else ("Interzonal" if gm_ and gv_ else "")


# D-197 A (VEN3-013, 24/12/2026): a Tercera de 2016 a 2018 tem na Wikipédia a tabela de cada grupo do Apertura e do
# Clausura, mas só parte dos jogos deles: a campanha da fase de grupos sai das tabelas (uma linha por clube e por torneio;
# o clube sem tabela fica com os jogos), as outras fases (quadrangulares, final) dos jogos; a fase só com tabela (os
# quadrangulares de 2016) entra pela tabela
TABELAS_GRUPOS = {"2016", "2017", "2018"}
FASES_TABELA = ("Apertura", "Clausura")


def campanha_pelas_tabelas(e: Edicao, p: dict, jogos: list[dict], clubes: list[str]) -> tuple[dict, set[str], list[str]]:
    """{clube: [J, V, E, D, GP, GC]}, as fases só com tabela e o log, pela D-197 A."""
    log = []
    fases_j = {j["fase"] for j in jogos}
    por_tab = set(FASES_TABELA) | {tb["t"].fase for tb in p["tabelas"] if tb["t"].fase and tb["t"].fase not in fases_j}
    calc = soma([j for j in jogos if j["fase"] not in por_tab and not ordem_final.eh_desempate(j["fase"])], set(clubes))
    so_tab = set()
    for fase in sorted(por_tab):
        tbs = [tb for tb in p["tabelas"] if tb["t"].fase == fase and any(r["j"] for r in tb["linhas"])]
        tbs.sort(key=lambda tb: (-len(tb["linhas"]), -sum(r["j"] or 0 for r in tb["linhas"]), tb["t"].linha))
        usados: set[str] = set()
        for tb in tbs:
            for r in tb["linhas"]:
                if not r["clube"] or r["clube"] in usados:
                    continue
                usados.add(r["clube"])
                x = calc.setdefault(r["clube"], [0] * 6)
                for k_, c_ in enumerate(("j", "v", "e", "d", "gp", "gc")):
                    x[k_] += r[c_] or 0
        if fase not in fases_j and usados:
            so_tab.add(fase)
        sem = {x for j in jogos if j["fase"] == fase for x in (j["m"], j["v"])} - usados
        if sem:   # clube com jogos da fase e sem a tabela: os jogos
            for c, x in soma([j for j in jogos if j["fase"] == fase], set(clubes)).items():
                if c in sem:
                    y = calc.setdefault(c, [0] * 6)
                    for k_ in range(6):
                        y[k_] += x[k_]
            log.append(f"{fase}: sem tabela publicada, entram os jogos de {', '.join(sorted(sem))}")
        n_j = sum(1 for j in jogos if j["fase"] == fase)
        log.append(f"{fase}: campanha pelas tabelas publicadas dos grupos ({len(usados)} clubes; a página tem {n_j} jogos da "
                   f"fase), D-197 A")
    return calc, so_tab, log


PEN_WIKI: dict[tuple[str, str], tuple[int, int, str]] = {
    # 2023, quartas, volta Parcell FC 0-0 Catia FC: "Catia 2(3) x Parcell 2(2)" na chave da Ronda Final
    ("2023", "venez2023:543"): (2, 3, "Wikipédia es \"Tercera División de Venezuela 2023\" (chave da Ronda Final)"),
}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
TOPS_FICHA: dict[str, tuple[str, list[str], int]] = {}   # ven-2: campeoes_wiki.artilheiros()
BONUS: dict[str, dict[str, str]] = {}   # CO-016: temporada -> clube -> observação do bônus da fase final


def _clube_do_autor(jog: str, autores: Counter) -> str:
    """Clube de um goleador da Wikipédia pelos gols com autor da edição: o autor com o mesmo sobrenome (e o mesmo prenome,
    se houver mais de um) que mais marcou. Sem ninguém, fica vazio."""
    sem = lambda s: "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch)).split()
    alvo = sem(jog)
    if not alvo:
        return ""
    cands = [(n, c, x) for (n, c), x in autores.items() if alvo[-1] in sem(n)]
    if len({c for _, c, _ in cands}) > 1:
        cands = [k for k in cands if sem(k[0])[:1] == alvo[:1]] or cands
    return max(cands, key=lambda k: k[2])[1] if cands else ""


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p"}.get(esp, "")


def acerta_grupos(e: Edicao, p: dict) -> None:
    """CO-012 (1999 em diante, depois da conferência): nos quadrangulares semifinais, o grupo de cada jogo sai das tabelas
    publicadas da fase (cada tabela com clubes que as outras não têm é um grupo; sem rótulo, A, B na ordem); a 1ª fase sem
    tabelas de grupo fica sem grupo (é uma tabela só; os jogos herdavam o grupo dos quadrangulares). As outras fases ficam
    como estão (a Copa Mustang de 1995-1997 tem tabelas parciais que enganariam a regra)."""
    if e.ano_inicio < 1999:
        return
    tabs: dict[str, list[tuple[str, frozenset]]] = defaultdict(list)
    for tb in p["tabelas"]:
        cs = frozenset(r["clube"] for r in tb["linhas"] if r["clube"])
        if cs and all(cs != x for _, x in tabs[tb["t"].fase]):
            tabs[tb["t"].fase].append((tb["t"].grupo, cs))
    for fase in {f for f in {j["fase"] for j in p["jogos"]} if f == "" or f.split(": ")[-1] == "Quadrangulares semifinais"}:
        ts = tabs.get(fase, [])
        disjuntas = len(ts) >= 2 and all(not (a & b) for k, (_, a) in enumerate(ts) for _, b in ts[k + 1:])
        nome = {c: (g or "ABCDEFGH"[k]) for k, (g, cs) in enumerate(ts) for c in cs} if disjuntas else {}
        if not nome:   # col-2: sem tabelas de grupo (2021-I, 2021-II), fica o grupo dos títulos da página
            continue
        for j in p["jogos"]:
            if j["fase"] == fase:
                j["grupo"] = nome[j["m"]] if nome.get(j["m"]) and nome.get(j["m"]) == nome.get(j["v"]) else ""


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    # VEN3-006 (24/12/2026): ida e volta numa linha só ("Guarico FC  0-0 0-0  Funda UAM  [7-6 pen]", "[Catia on pen]"): os
    # pênaltis e o vencedor nos pênaltis são da volta, onde a série se decide; o leitor comum os punha na ida (a linha lida)
    for jg in p["jogos"]:
        v_ = jg["j"]
        if v_ is None or "mando da volta presumido" not in (v_.nota or ""):
            continue
        ida = next((y["j"] for y in p["jogos"] if y["j"] is not None and y["j"] is not v_ and y["j"].texto == v_.texto), None)
        if ida is None:
            continue
        if ida.pen_m is not None and v_.pen_m is None:   # do lado do primeiro clube da linha, que é o visitante da volta
            v_.pen_m, v_.pen_v, ida.pen_m, ida.pen_v = ida.pen_v, ida.pen_m, None, None
            ida.nota = re.sub(r"\s*\d{1,2}\s*-\s*\d{1,2}\s*pen;?\s*", "", ida.nota).strip("; ")
        if (mv := re.search(r"(\S[^;\[\]]*?)\s+on pen\b;?\s*", ida.nota or "")):
            v_.nota = f"{v_.nota}; vencedor nos pênaltis: {mv.group(1)} (a fonte não dá o placar)"
            ida.nota = (ida.nota[:mv.start()] + ida.nota[mv.end():]).strip("; ")
    # VEN3-006 (24/12/2026): o placar dos pênaltis que a RSSSF não dá ("[Catia on pen]"), pela chave da Wikipédia es da
    # temporada: (temporada, linha da RSSSF) -> (pênaltis do mandante e do visitante da volta, fonte)
    for jg in p["jogos"]:
        v_ = jg["j"]
        pw = PEN_WIKI.get((e.temporada, v_.texto)) if v_ is not None else None
        if pw and "mando da volta presumido" in (v_.nota or "") and v_.pen_m is None:
            v_.pen_m, v_.pen_v = pw[0], pw[1]
            v_.nota = re.sub(r";?\s*vencedor nos pênaltis: [^;]*\(a fonte não dá o placar\)", "", v_.nota).strip("; ")
            v_.nota = f"{v_.nota}; pênaltis {pw[0]}-{pw[1]} pela {pw[2]} (a RSSSF só dá o vencedor)".strip("; ")
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    if not e.sem_jogos:   # ven-2: a tabela de fase sem jogos fica fora da conferência (entra na campanha, abaixo)
        fases_j0 = {j["fase"] for j in p["jogos"]}
        for tb in p["tabelas"]:
            if tb["t"].fase not in fases_j0:
                tb["so_fase"] = True
    difs = conferir_tabelas(p)
    acerta_grupos(e, p)
    grupos_pelas_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    # clubes da edição: sem os que só jogam os desempates (a promoção contra a 1ª divisão, a final extra de 2021)
    clubes = sorted({x for j in jogos if not j["fase"].startswith("Desempate") for x in (j["m"], j["v"]) if x})
    rk_cru = ranking(e)
    rk = [(pos, clube(n, e.ano_inicio), nota) for pos, n, nota in rk_cru]
    p["ranking_nomes"] = {c: n for (_, n, _), (_, c, _) in zip(rk_cru, rk) if c}
    for pos, c, nota in rk:
        if c is None:
            log.append(f"clube do Final Ranking não reconhecido na posição {pos}")
    clubes = sorted(set(clubes) | {c for _, c, _ in rk if c})
    p["ranking"] = [(pos, c, nota) for pos, c, nota in rk if c]
    calc = soma(jogos, set(clubes))
    # ven-2: fases que só têm a tabela publicada (a fase regular de 2015 a 2019, 2024 e 2025, só com as fases finais em
    # jogos): os números dela entram na campanha dos clubes, somados aos jogos das outras fases
    if e.temporada in TABELAS_GRUPOS:   # D-197 A
        calc, p["fases_tabela"], log_t = campanha_pelas_tabelas(e, p, jogos, clubes)
        log += log_t
        clubes = sorted(set(clubes) | {c for c, x in calc.items() if x[0]})
    elif not e.sem_jogos:
        # CHI2-012, BOL2-001 (24/12/2026): fora a tabela que fecha com os jogos de outra fase, a do ano e a acumulada
        for tb in ordem_final.tabelas_so_fase(p, jogos, soma):
            p.setdefault("so_tabela", []).append(tb)
            for r in tb["linhas"]:
                x = calc.setdefault(r["clube"], [0] * 6)
                for k_, c_ in enumerate(("j", "v", "e", "d", "gp", "gc")):
                    x[k_] += r[c_] or 0
        if p.get("so_tabela"):
            clubes = sorted(set(clubes) | {r["clube"] for tb in p["so_tabela"] for r in tb["linhas"]})
            log.append("fases só com a tabela publicada (sem os jogos): " +
                       "; ".join(sorted({f"{nome_fase(tb['t'].fase, fases)}{' ' + tb['t'].grupo if tb['t'].grupo else ''} "
                                         f"({tb['fonte']}:{tb['t'].linha})" for tb in p["so_tabela"]})) +
                       ": os números delas entram na campanha da classificação")
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], nivel_fase(j["fase"], e.temporada))
    for tb in p["tabelas"]:   # D-197 A: a fase só com a tabela (quadrangulares de 2016) também conta como fase alcançada
        if tb["t"].fase in p.get("fases_tabela", ()):
            for r in tb["linhas"]:
                if r["clube"]:
                    nivel[r["clube"]] = max(nivel[r["clube"]], nivel_fase(tb["t"].fase, e.temporada))
    # campeão pela lista da RSSSF (colchamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    if e.sem_campeao or e.temporada in SEM_CLASSIF:   # ven-3: sem campeão único, ou grupos sem os jogos na página
        final = []
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


# ven-3: a Tercera de 2016 a 2018 ficava sem classificação (a página da Wikipédia tem só parte dos jogos dos grupos); desde
# a D-197 A (24/12/2026) a classificação sai das tabelas dos grupos (campanha_pelas_tabelas)
SEM_CLASSIF: set[str] = set()


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    if p.get("ranking"):   # "Final Ranking" da RSSSF: a ordem oficial; os números são os dos jogos (sem jogos, em branco)
        ordem = {c: k for k, (_, c, _) in enumerate(p["ranking"])}
        nota = {c: nt for _, c, nt in p["ranking"]}
        linhas = []
        for c in clubes:
            x = calc.get(c) if not e.sem_jogos else None
            linhas.append({"clube": c, **({"j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                                           "pts": x[1] * pv + x[2]} if x else
                                          {k: None for k in ("j", "v", "e", "d", "gp", "gc", "pts")}),
                           "ajuste": 0 if x else None, "obs": {"Promoted": "promovido", "Relegated": "rebaixado (relegated)"}.get(nota.get(c, ""), ""),
                           "fonte": f"RSSSF ({e.ranking[0]}, Final Ranking)" + (" e jogos" if x else "")})
        linhas.sort(key=lambda r: (ordem.get(r["clube"], 999), -nivel[r["clube"]], -(r["pts"] or 0), r["clube"]))
        for k, r in enumerate(linhas, 1):
            r["pos"] = k
        return linhas
    # D-02 (04/12/2026): a tabela publicada só quando tem todos os jogos da edição; a de uma fase ou de um torneio só não é
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
        if pub is None and p["tabelas"]:   # CO-003 (1987, 1991-1995): a maior tabela da página (a da temporada inteira)
            pub = max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))
    elif any(nivel[c] > 0 for c in clubes):
        # D-02 (A), CO-002: com fase final, a ordem é a da fase alcançada e, dentro dela, os pontos da campanha toda (números =
        # soma de todos os jogos da edição); campeão e vice da lista em cima. Não a tabela da 1ª fase
        pub = None
    linhas = []
    if pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc,
                           "obs": r.get("obs", ""), "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        niv_ed = {f: nivel_fase(f, e.temporada) for f in {j["fase"] for j in p["jogos"]} | set(p.get("fases_tabela", ()))}
        fases = ordem_final.ordem_fases(p, p["jogos"], niv_ed, eh_mata, pv, fases_tabela=set(p.get("fases_tabela", ())))
        if e.temporada in FASES_FINAIS_SEM_ORDEM:   # RC5-401: as duas fases finais sem ordem entre elas; os pontos da campanha
            fases = {c: f for c, f in fases.items() if f[0] < FASES_FINAIS_SEM_ORDEM[e.temporada]}
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # CO-001: vice da lista da RSSSF (coluna Runners Up) logo abaixo do campeão
    vice = clube(VICES[e.temporada], e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas[2:]):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


VICES: dict[str, str] = {}
VICE_DECIDIDO: dict[str, str] = {}
# RC5-401 (parecer de 29/12/2026): edição -> nível das fases finais em que a posição na fase não conta. 2010/11: a fase final
# do Apertura (RSSSF venez2011: Anzoátegui B, Arroceros, CD Lara B) e a do Clausura (Wikipédia es 2010-11: Guaraní, Anzoátegui
# B, Táchira B) são do mesmo nível, e nenhuma fonte diz qual vale mais para o 3º (a ficha da Wikipédia deixa "tercero" vazio):
# abaixo do campeão e do vice, os pontos da campanha toda (a ordem de antes do VEN3-014: Lara B, Táchira B, Arroceros)
FASES_FINAIS_SEM_ORDEM: dict[str, int] = {"2010/11": 5}
_RC5_401 = ("RC5-401: 3º a 5º pelos pontos da campanha toda; as fases finais do Apertura (RSSSF venez2011) e do Clausura "
            "(Wikipédia es 2010-11) são do mesmo nível e nenhuma fonte diz qual vale mais para o 3º (a ficha da Wikipédia "
            "deixa o 3º vazio)")
_DA_2A = ("veio da 2ª divisão (um dos 6 piores do Apertura 2005/06) e não voltou a ela (a nota da RSSSF, venez06:1399-1496, é "
          "a queda da 2ª divisão, não desta liga)")
_SUBIU = "subiu à 2ª divisão de 2006/07 (\"Promoted\" na RSSSF, venez06: top-3 do grupo do Torneo de Ascenso y Permanencia)"
_REB_0708 = ("rebaixado ao 4º nível (RSSSF venez08:2201: \"5th and 6th of each group relegate to Fourth Level\", pela tabela do "
             "Clausura; não está na Segunda B de 2008/09)")
_REB_0607 = ("rebaixado ao Aspirantes (4º nível): 3 últimos do grupo no Apertura 2006 (RSSSF venez07:1396, \"bottom-3 of each "
             "group relegated\"); não joga o Clausura nem a Segunda B de 2007/08")
OBS_CLASSIF: dict[tuple[str, str], str] = {
    # VEN3-001 (D-196 A): o Torneo de Ascenso y Permanencia de 2006 junta clubes da 2ª e do Aspirantes
    **{("2005/06", c): _DA_2A for c in ("Unión Atlético El Vigía", "Hermandad Gallega", "Universidad Central")},
    **{("2005/06", c): _SUBIU for c in ("Atlético Turén", "Iberoamericano FC", "Estrella Roja")},
    # VEN3-003 (24/12/2026): as duas edições só têm a regra por posição; os clubes saem da tabela e da edição seguinte
    **{("2007/08", c): _REB_0708 for c in ("Unión Liga Municipal", "Universitario de Monagas")},
    ("2007/08", "Universitario de Monagas"): _REB_0708[:-1] + "; desistiu no Clausura, venez08:2029)",
    **{("2006/07", c): _REB_0607 for c in ("Club Atlético Táchira", "Deportivo Valera")},
    **{("2010/11", c): _RC5_401 for c in ("Deportivo Lara (reservas)", "Deportivo Táchira (reservas)", "Arroceros de Calabozo")},
    # RC5-402 (parecer de 29/12/2026): o vice de 2016 na lista da temporada seguinte; a situação fica "vice"
    ("2016", "Ureña SC (reservas)"): "RC5-402: a Wikipédia es \"Tercera División de Venezuela 2017\" põe o Ureña SC B na lista "
                                     "dos que foram para os Torneos Estadales (es_2017:190) e ele não joga a 2017; os acessos à "
                                     "2ª divisão foram do Atlético Guanare e do Yaracuy FC (time reserva não sobe)",
}
# VEN3-003: rebaixados pela regra de posição da página (2006/07 e 2007/08), conferidos com a edição seguinte. Ficam sem a
# marca os que a regra tira mas jogam a Segunda B seguinte: 2007/08 UA Falcón e UCV Aragua (5ºs); 2006/07 Deportivo Táchira
# (reservas), Orinoco FC e Hermandad Gallega (3 últimos do Apertura) e o Deportivo Gulima (jogou o Clausura no lugar do
# Galicia)
REB_POSICAO: dict[str, set[str]] = {"2006/07": {"Club Atlético Táchira", "Deportivo Valera"},
                                    "2007/08": {"Unión Liga Municipal", "Universitario de Monagas"}}
REBAIXADOS: dict[str, set[str]] = {}
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao:
        return "vice"
    if r["clube"] in REBAIXADOS_FORA.get(temporada, set()):   # parecer de 23/12/2026, item 1: joga a edição seguinte (rebaixados_sul)
        return ""
    if r["clube"] in REBAIXADOS.get(temporada, set()):   # CO-007: lista da Wikipédia em espanhol
        return "rebaixado"
    # "Relegation Playoff" não é queda (PAR2-003, 11/12/2026): só "Relegated" (o playoff perdido vem numa nota "relegated")
    if re.search(r"\brelegated\b|descend|rebaix", r.get("obs", ""), re.I):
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
        "slug": SLUG, "nome": "Terceira Divisão Venezuelana", "nome_curto": "Venezuelano 3ª div.", "tipo": "liga", "nivel": 3,
        "pais": "VEN", "pais_nome": "Venezuela", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Venezuelano 3ª divisão",
        "menu_painel": "Venezuela · 3ª divisão", "do_painel": "da 3ª divisão venezuelana", "o_painel": "a 3ª divisão venezuelana",
        "observacao": "3º nível venezuelano de cada época, de 1999/00 a 2026: o Torneo Aspirantes (1999/00 a 2005/06), a "
                      "Segunda División B (2006/07 a 2011/12) e a Tercera División (2012/13 em diante; 2020 a 2022 sem torneio). "
                      "Uma edição por título da lista da RSSSF (2026 pela Wikipédia). 2004/05 e 2012/13 a 2015 sem campeão único "
                      "(sobe o 1º de cada grupo). Times reservas dos clubes da 1ª entram como clube à parte (\"<clube> "
                      "(reservas)\"). Jogos de 2004/05 em diante (a Tercera de 2012/13 a 2018 com só parte dos jogos dos grupos; "
                      "2019, 2023 e 2024 só a fase final); antes, o campeão e o vice."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate"), nivel_fase(f, e.temporada),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        # VEN3-014 (24/12/2026): com todas as fases datadas, a ordem é a da data do primeiro jogo de cada fase (a final do
        # Apertura, em dezembro, vinha depois do Clausura, de fevereiro a maio)
        d0 = {f: min((j["j"].data for j in p["jogos"] if j["fase"] == f and j["j"] and j["j"].data), default=None) for f in fases}
        # fase sem data (o Clausura de 2010/11, da Wikipédia): a primeira data das fases do mesmo torneio
        d0 = {f: d or min((d0[g] for g in fases if d0[g] and g.split(": ")[0] == f.split(": ")[0]), default=None)
              for f, d in d0.items()}
        if all(d0.values()):
            ordem_f.sort(key=lambda f: (f.startswith("Desempate"), d0[f], nivel_fase(f, e.temporada)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            # (quadrangulares, hexagonais, octogonais etc. são grupos de pontos corridos, não mata-mata: CO-011)
            mata = eh_mata(f) and f != "Repechaje" and \
                not re.match(r"(Quadrangula|Hexagonal|Octogonal|Pentagona|Triangula)", f.split(": ")[-1])
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = {"ligado": {}}   # a ESPN e o ogol não têm o 3º nível venezuelano
        es = {"ligado": {}}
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
                pref = "wikipedia" if x.texto.startswith("wiki") else "rsssf"
                nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pref}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    # RC5-407 (29/12/2026; plano de coleta e D-229): com vencedor e sem placar oficial é "wo" ("awd"
                    # sem gols é a derrota para os dois)
                    esp = "wo"
                else:
                    obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if x and getattr(x, "ambos_perdem", False):   # "both awarded 0-3" (PER2-012, PER3-003, 24/12/2026)
                obs.append("derrota dada aos dois clubes, sem vencedor")
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            if x and x.nota:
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
            base = ("wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else "rsssf"
            fonte_id = ((f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else f"rsssf:{x.texto}") if x else ex["fonte_id"])
            k = idx[id(j)]
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" else None)
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                data = data or loc.date().isoformat()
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
            # D-228 (25/12/2026): a página dá só o intervalo; a data que o leitor deu (o 1º dia, para casar com a ESPN e o
            # ogol, como antes) sai: fica a da ESPN ou a do ogol, se o jogo casou; senão, sem data e com o intervalo
            if x and getattr(x, "data_intervalo", False) and getattr(x, "data_entre", None) and data == x.data:
                data = loc.date().isoformat() if ge else (go["data"] if go and go["data"][:4] != "0000" else None)
                if not data:
                    obs.append(nota_intervalo(x.data_entre))
            # D-259 (29/12/2026; o QU-005 como regra comum, rsssf_sul.suspenso): jogo suspenso e completado em outro dia: a
            # data em que começou, com a nota "suspenso em ... e completado em ..." no lugar do texto da página (RC5-421)
            data, obs = suspenso(x, data, gm, esp, obs)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, publico,
                                  {"wikipedia": "Wikipédia (es)"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in (((r.get("aj_motivo") or   # ajustes_sul (parecer de 23/12/2026)
                                                                   "punição/bônus de pontos (tabela publicada)") if r["ajuste"] else ""),
                                                                   BONUS.get(e.temporada, {}).get(r["clube"], ""),
                                                                   OBS_CLASSIF.get((e.temporada, r["clube"]), "")) if x)])
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            so_tab = any(tb is x for x in p.get("so_tabela", []))   # ven-2: a tabela da fase sem jogos entra sempre
            if ch in vistas or (not so_tab and (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"))):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    pref = "wikipedia" if tb["fonte"].startswith("wiki") else "rsssf"
                    so_tabela[r["clube"]][f"{pref}:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("venez", "wiki")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if e.temporada in TOPS_FICHA:   # ven-2: o artilheiro da ficha da Wikipédia (2002/03 a 2016)
            jog, cls, ng = TOPS_FICHA[e.temporada]
            cs = [clube(c_, e.ano_inicio) or c_ for c_ in cls]
            # com dois clubes na temporada (2002/03 a 2004/05), fica o primeiro da ficha; o outro vai para o relatório
            L["artilheiros"].append([e.temporada, jog, cs[0] if cs else "", ng, "Wikipédia (es), ficha da temporada"])
            if len(cs) > 1:
                d["log"].append(f"artilheiro {jog} ({ng}) jogou por {' e '.join(cs)} na temporada (ficha da Wikipédia); "
                                f"o artilheiros.csv leva o primeiro")
        elif tops:
            for jog, ctxt, ng in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, "RSSSF (coltops.html)"])
        elif e.temporada in TOPS_ES:
            nomes, ng = TOPS_ES[e.temporada]
            autores_ed = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            for jog in nomes:
                L["artilheiros"].append([e.temporada, jog, _clube_do_autor(jog, autores_ed), ng,
                                         "Wikipédia em espanhol (Categoría Primera A, Títulos por temporada)"])
        # D-75 (16/12/2026; revisão de 23/12, item 8): artilheiro só onde duas fontes se conferem; a contagem dos gols com
        # autor de uma fonte só não entra mais (desligada aqui)
        elif False and gols_ed and autor_ed >= 0.95 * gols_ed:
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        # sem classificação (edições só com o campeão): o vice da lista da RSSSF (ou da ficha da Wikipédia, 2025 e 2026)
        v_lista = VICES.get(e.temporada, "")
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else (clube(v_lista, e.ano_inicio) or "" if v_lista else "")
        n_clubes = max(len(d["clubes"]), len(final))   # 1991/92 a 1993/94: os clubes da tabela
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes or None, e.pontos_vitoria,
                             (("sem jogos (só a tabela final)" if e.tabelas else "sem jogos (só o campeão e o vice)") if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["Wikipédia (es)"] if e.wiki else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])), e.obs])
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes da classificação final e campeão e vice das edições sem jogos (só a lista de campeões), como na par-2
    for d in eds:
        e = d["e"]
        for r in d["final"]:
            if r["clube"] in CLUBES:
                so_tabela[r["clube"]][f"tabela:{r['clube']}"].append(e.ano_inicio)
        for nome_ in (d["camp_txt"], VICES.get(e.temporada, "") if len(d["final"]) < 2 else ""):
            if nome_ and (c_ := clube(nome_, e.ano_inicio)):
                so_tabela[c_][f"lista:{nome_}"].append(e.ano_inicio)
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # clube com jogos que também é campeão/vice de lista num ano sem jogos: o nome da lista entra nesses anos (D-03)
    for c in set(so_tabela) & usados:
        com_nome = {a for anos in nomes_fonte[c].values() for a in anos}
        for nf, anos in so_tabela[c].items():
            if nf.startswith("lista:") and (sem := [a for a in anos if a not in com_nome]):
                nomes_fonte[c][nf] += sem
    for c in sorted(usados):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov, cid, "VEN", "|".join(partes)])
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
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            fase = tb["t"].fase if tb["fonte"].startswith(("venez", "wiki")) else ""
            n_tab = sum(r["j"] for r in tb["linhas"]) // 2
            n_fase = sum(1 for j in p["jogos"] if j["fase"] == fase)
            if n_tab > n_fase + 10:   # CO-022: tabela do ano inteiro (acumula as fases): não soma as outras fases de novo
                return max(n_tab, len(p["jogos"]))
            return n_tab + sum(1 for j in p["jogos"] if j["fase"] != fase)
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
    if not desc:   # ven-3 (2015): só as tabelas dos grupos, sem jogos
        return "sem jogos (só as tabelas dos grupos)"
    return "mata-mata" if all(x == "mata-mata" for x in desc) else " + ".join(desc)


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o motivo quando as fontes deixam ver."""
    p = d["p"]
    saida = []
    ok_por_clube = defaultdict(list)   # tabelas que fecham, por clube: (fonte, jogos do clube nela)
    for tb in p["tabelas"]:
        if tb.get("ok"):
            for r in tb["linhas"]:
                ok_por_clube[r["clube"]].append((tb["fonte"], r["j"]))
    og = d.get("ogol", {}).get("ligado", {})
    ligados = {id(p["jogos"][k]) for k in og}
    for fonte_l, clube_, pub, calc in d["difs"]:
        jogos_c = [j for j in p["jogos"] if clube_ in (j["m"], j["v"]) and j["j"]]
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        # CO-022: só vale "o erro é desta tabela" quando a outra tabela que fecha cobre os mesmos jogos do clube (em 1988 a
        # tabela col88:78 é a do Finalización, de outra fase)
        if (outra := next((f for f, jj in ok_por_clube.get(clube_, []) if jj == pub[0]), None)):
            txt += f" — a outra tabela publicada ({outra}) fecha com os jogos: o erro é desta tabela"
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
    linhas = ["# 3ª divisão venezuelana (Aspirantes, Segunda B, Tercera) — coleta de dados", "",
              "Gerado por `python coleta/ven-3/importar.py`. Pacote em `data/coleta/ven-3/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível de cada época, de 1999/00 a 2026. **Edições:** {n_ed}: o "
              "Torneo Aspirantes (1999/00 a 2005/06), a Segunda División B (2006/07 a 2011/12) e a Tercera División (2012/13 em "
              "diante), uma por título da lista de campeões da RSSSF (`venez3champ.html`; ela chama a Tercera de 4º nível o tempo "
              "todo, mas ela é o 3º desde que a Segunda B se juntou à Segunda em 2012). O \"Torneo de Nivelación\" da Tercera do "
              "1º semestre de 2012 correu junto com a última Segunda B (o 4º nível) e fica de fora. 2004/05 e 2012/13 a 2015 sem "
              "campeão único (sobe o 1º de cada grupo); 2020 a 2022 sem torneio (pandemia); 2025 fora (a lista da Wikipédia "
              "repete o campeão e o vice de 2024 e não há página da temporada); 2026 só com o campeão e o vice (lista da "
              "Wikipédia).", "",
              f"**Edições sem jogos ({n_sem}):** 1999/00 a 2003/04 (só o campeão e o vice da lista) e 2026.", "",
              "**Fora do escopo:** a 1ª fase da Tercera de 2019, 2023 e 2024 (ligas estaduais, com dezenas de clubes amadores): "
              "entra a fase nacional (a RSSSF dá o mata-mata final).", "",
              "**Sem classificação final:** 2004/05 e 2012/13 a 2015 (sem campeão único). 2016 a 2018 (as páginas da "
              "Wikipédia trazem só parte dos jogos dos grupos): classificação pela D-02 com os números das tabelas dos "
              "grupos (D-197 A, 24/12/2026).", "",
              "**Times reservas:** os times B dos clubes da 1ª (Caracas FC B, Deportivo Táchira B...) entram como clube à parte, "
              "\"<clube> (reservas)\", como na ven-2; o nome sem o \"B\" numa temporada em que o time principal jogava a 1ª ou a "
              "2ª divisão (conferido nos pacotes da ven-1 e da ven-2) também é o time B (2005/06, 2013/14, 2016-2018).", "",
              "**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/ven-1/rsssf/`): jogos e tabelas de 2004/05 "
              "a 2010/11 (e o Torneo de Ascenso y Permanencia de 2006, fase final de 2005/06) e as fases finais da Tercera de 2016, 2017, "
              "2019, 2023 e 2024 (a página de 2018 repete a final de 2017). Wikipédia em espanhol (`data/coleta/ven-3/wikipedia/`): "
              "jogos e tabelas da Segunda B de 2009/10 a 2011/12 e da Tercera de 2012/13 a 2018 (2018 inteira, com a final). A ESPN e o ogol não têm o 3º "
              "nível venezuelano.", "",
              "**Clubes:** a identidade segue a ven-1, a ven-copa e a ven-2 (`coleta/ven-2/clubes_ven2.py`), com as regras da "
              "ven-3 antes (`coleta/ven-3/clubes_ven3.py`); cidade e estado pelas listas de clubes da RSSSF e pelas tabelas de "
              "participantes da Wikipédia.", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). O \"Torneo Permanencia 2012\" (2011/12), que "
              "decidiu quem ficou na Segunda unificada, é uma fase da edição. Os desempates não contam na tabela. Pontos por "
              "vitória: 3.", "",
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
            if x and j["esp"] in ("wo_m", "wo_v", "awd", "abd", "anulado", "n/p"):
                rot = {"wo_m": "W.O./pontos para o mandante", "wo_v": "W.O./pontos para o visitante", "awd": "decidido fora de campo",
                       "abd": "abandonado/suspenso, sem valer", "anulado": "anulado", "n/p": "não jogado"}[j["esp"]]
                placar = f" {x.gm}-{x.gv}" if x.gm is not None else ""
                especiais.append(f"{rot} — {j['m']}{placar} {j['v']} ({x.data or 's/d'}){': ' + x.nota if x.nota else ''}")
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
    from campeoes_wiki import campeoes as campeoes_wiki
    WIKI.update(campeoes_wiki())
    from campeoes_wiki import artilheiros as artilheiros_wiki
    TOPS_FICHA.update(artilheiros_wiki())
    # VEN3-015 (D-75, 24/12/2026): 2006/07 sem artilheiro: a ficha da Wikipédia dá Ricardo Ettari com 16, a RSSSF (venez07)
    # 10 no Apertura e 15 no Clausura; as duas fontes não se conferem. O de 2008/09 (Jean Salazar, 11) bate com a RSSSF
    TOPS_FICHA.pop("2006/07", None)
    from ler_rsssf import vices
    VICES.update(vices())
    from campeoes_wiki import vices as vices_wiki   # 2025 e 2026: a lista da RSSSF vai até 2024
    for _t, _v in vices_wiki().items():
        VICES.setdefault(_t, _v)
    VICES.update(VICE_DECIDIDO)
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    # parecer de 23/12/2026, item 1: rebaixados pela Wikipédia (ficha "descendidos") e pela RSSSF ("Relegated:", linhas "-.",
    # regra no texto, nota da tabela), conferidos entre si e com a edição seguinte (rebaixados_sul.py); as divergências vão
    # para o log de cada edição no relatório
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao, abaixo=lambda e: "Tercera" if e.ano_inicio < 2012 else r"Regional|Estadal|Cuarta")
    for _t, _cs in _reb.marcar.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
    REBAIXADOS_FORA.update(_reb.fora)
    # VEN3-001: no Torneo de Ascenso y Permanencia de 2006 o "Relegated" é dos clubes da 2ª que não ficaram nela (caem PARA o
    # 3º nível): não é queda desta liga
    REBAIXADOS_FORA["2005/06"] = REBAIXADOS_FORA.get("2005/06", set()) | {c for (t, c), o in OBS_CLASSIF.items()
                                                                         if t == "2005/06" and o == _DA_2A}
    for _t, _cs in REB_POSICAO.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
        REBAIXADOS_FORA[_t] = REBAIXADOS_FORA.get(_t, set()) - _cs
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
