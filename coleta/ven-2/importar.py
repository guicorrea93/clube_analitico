"""Junta as fontes da 2ª divisão venezuelana (Segunda División, hoje Liga FUTVE 2) e grava o pacote em
data/coleta/ven-2/pacote/ e o relatório em docs/coleta/ven-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção da 2ª divisão das páginas anuais (data/coleta/ven-1/rsssf/, só leitura): base de jogos, fases,
  grupos, rodadas, datas e autores dos gols de 2000/01 a 2010/11; tabelas publicadas (conferência) de 1991/92 a 2010/11;
  a lista de campeões e vices (venez2champ.html, 1979-2024).
- Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py; páginas "Segunda División de Venezuela <ano>"): jogos e
  tabelas de 2011/12 a 2026; a ficha de cada página (2000/01 em diante) é a segunda fonte do campeão e do vice.
- A ESPN e o ogol não têm a 2ª divisão venezuelana.

Uso: python coleta/ven-2/importar.py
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
from clubes_ven2 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS, FASE_PELA_TABELA, REBAIXADOS_EXTRA, TOPS_CONFERIDOS  # noqa: E402
import ligafutve  # noqa: E402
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


def nivel_fase(f: str, temporada: str = "") -> int:
    if f in NIVEL_EDICAO.get(temporada, {}):
        return NIVEL_EDICAO[temporada][f]
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


# VEN2-010 (parte 3b): em 2005/06 e 2006/07 o título e o acesso saem da tabela do Clausura ("Championship Zone", a última
# fase de liga); a final do Apertura não passa à frente dela. Abaixo do campeão e do vice, a ordem da tabela do Clausura;
# depois os que não o jogaram
NIVEL_EDICAO: dict[str, dict[str, int]] = {"2005/06": {"Clausura": 1, "Apertura: Final": 0},
                                           "2006/07": {"Clausura": 1, "Apertura: Final": 0}}
# fonte do jogo e da tabela pelo prefixo do texto
_ROTULO = {"wikipedia": "Wikipédia (es)", "ligafutve": "Liga FUTVE", "soccerway": "Soccerway"}


def _base(texto: str) -> str:
    return "wikipedia" if texto.startswith("wiki") else "ligafutve" if texto.startswith("ligafutve") else \
        "soccerway" if texto.startswith("soccerway") else "rsssf"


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
    if e.temporada in FASE_PELA_TABELA:
        calc = campanha_pela_tabela(e, p, jogos, clubes, log)
    # ven-2: fases que só têm a tabela publicada (a fase regular de 2015 a 2019, 2024 e 2025, só com as fases finais em
    # jogos): os números dela entram na campanha dos clubes, somados aos jogos das outras fases
    if not e.sem_jogos:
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
    # campeão pela lista da RSSSF (colchamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def campanha_pela_tabela(e: Edicao, p: dict, jogos: list[dict], clubes: list[str], log: list[str]) -> dict:
    """VEN2-002 (parecer de 29/12/2026; D-02, D-74): a campanha com a fase FASE_PELA_TABELA[temporada] pelos números das
    tabelas oficiais da Liga FUTVE (uma por grupo) e as outras fases pelos jogos. Os clubes em que a tabela e os jogos da fase
    diferem levam a nota."""
    f_of = FASE_PELA_TABELA[e.temporada]
    tabs, grupos = [], set()
    for tb in p["tabelas"]:
        if tb["fonte"].startswith("ligafutve") and tb["t"].fase == f_of and tb["t"].grupo not in grupos:
            grupos.add(tb["t"].grupo)
            tabs.append(tb)
    da_tabela = {r["clube"]: [r[k] or 0 for k in ("j", "v", "e", "d", "gp", "gc")] for tb in tabs for r in tb["linhas"]}
    fase_j = [j for j in jogos if j["fase"] == f_of]
    nos_jogos = {x for j in fase_j for x in (j["m"], j["v"])}
    assert nos_jogos <= set(da_tabela) <= set(clubes), (e.temporada, nos_jogos - set(da_tabela), set(da_tabela) - set(clubes))
    calc = soma([j for j in jogos if j["fase"] != f_of], set(clubes))
    pelos_jogos = soma(fase_j, set(clubes))
    for c, x in da_tabela.items():
        y = calc[c]
        for k in range(6):
            y[k] += x[k]
        z = list(pelos_jogos.get(c) or [0] * 6)
        if z != x:
            OBS_CLASSIF[(e.temporada, c)] = (
                f"VEN2-002: na fase regular, os números da tabela oficial da Liga FUTVE ({x[0]} jogos, {x[1]}-{x[2]}-{x[3]}, "
                f"{x[4]}-{x[5]}); os jogos do pacote dão {z[0]} jogos, {z[1]}-{z[2]}-{z[3]}, {z[4]}-{z[5]} (faltam os W.O. 0-3 do "
                "CS Marítimo das rodadas 15 a 18, sem mando nem data nas fontes)")
    p["fonte_calc"] = ("calculada (fase regular pela tabela oficial da Liga FUTVE, as outras fases pelos jogos; fase alcançada, "
                       "ordem da fase final, pontos)")
    log.append("VEN2-002: a campanha da classificação usa a fase regular das tabelas oficiais da Liga FUTVE (" +
               "; ".join(f"{tb['t'].grupo or 'grupo único'}: {len(tb['linhas'])} clubes" for tb in tabs) + ") e os jogos das "
               f"outras fases; {sum(1 for c in da_tabela if (e.temporada, c) in OBS_CLASSIF)} clubes com números diferentes dos jogos")
    return calc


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
                           "fonte": p.get("fonte_calc") or "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        nf = {**NIVEL_FASE, **NIVEL_EDICAO.get(e.temporada, {})}
        fases = ordem_final.ordem_fases(p, p["jogos"], nf, eh_mata, pv)
        if e.temporada in FASE_PELA_TABELA:   # D-263: os grupos da fase regular são os da tabela oficial (completos)
            ordem_final.grupos_pela_tabela(fases, p["jogos"], FASE_PELA_TABELA[e.temporada])
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        # item 3 da parte 3b: os clubes do grupo do rebaixamento na ordem dele (tabela publicada), no fim (comum desde a parte
        # 3a: ordem_final.ordem_rebaixamento); só quando todas as tabelas publicadas do grupo fecham com os jogos (2017: a do
        # grupo Oriental não fecha, e a ordem dos jogos põe o Margarita à frente do Chicó, ao contrário da tabela: fica como
        # estava, pelos pontos da campanha)
        reb = [tb for tb in p["tabelas"] if "t" in tb and tb["t"].fase == "Grupo do rebaixamento"]
        cl_reb = {x for j in p["jogos"] if j["fase"] == "Grupo do rebaixamento" for x in (j["m"], j["v"])}
        if reb and all(tb.get("ok") for tb in reb) and cl_reb <= {r["clube"] for tb in reb for r in tb["linhas"]}:
            ordem_final.ordem_rebaixamento(p, linhas, nivel, nf, eh_mata, pv, com_jogos=True)
        elif reb:
            p.setdefault("log_punicoes", []).append(
                "grupo do rebaixamento fora da ordem dele (ordem_final.ordem_rebaixamento): a tabela publicada de "
                + ", ".join(f"{tb['t'].grupo or 'grupo único'} ({tb['fonte']}:{tb['t'].linha})" for tb in reb if not tb.get("ok"))
                + " não fecha com os jogos; a ordem fica pelos pontos da campanha")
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
OBS_CLASSIF: dict[tuple[str, str], str] = {}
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
        "slug": SLUG, "nome": "Segunda Divisão Venezuelana", "nome_curto": "Venezuelano 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "VEN", "pais_nome": "Venezuela", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Venezuelano 2ª divisão",
        "menu_painel": "Venezuela · 2ª divisão", "do_painel": "da 2ª divisão venezuelana", "o_painel": "a 2ª divisão venezuelana",
        "observacao": "2ª divisão venezuelana (Segunda División, hoje Liga FUTVE 2) de 1944 a 2026: a Segunda División amadora "
                      "de 1944 e o título de 1962 (só o campeão), e a profissional desde 1979, uma edição por título da lista da "
                      "RSSSF (1983, 1995/96 e 1999/00 sem torneio); 2025 e 2026 pela Wikipédia em espanhol. Times reservas dos "
                      "clubes da 1ª entram como clube à parte (\"<clube> (reservas)\"). Jogos de 2000/01 em diante (2010/11 sem o "
                      "Clausura; 2015, 2016, 2018, 2019, 2024 e 2025 só com as fases finais); antes, o campeão e o vice, com as "
                      "tabelas de 1991/92 a 1993/94."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        # VEN2-018 (parte 3b): com data em todas as fases, a ordem é a do 1º jogo de cada uma (Apertura e a sua final antes do
        # Clausura; no mesmo dia, a fase mais alta antes: 2017, o hexagonal e o grupo do rebaixamento); sem isso, como antes
        datas_f = {f: min((j["j"].data for j in p["jogos"] if j["fase"] == f and j["j"] and j["j"].data), default=None)
                   for f in fases}
        if all(datas_f[f] for f in fases if not f.startswith("Desempate")):
            ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate"), datas_f[f] or "", -nivel_fase(f, e.temporada)))
        else:
            ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate"), nivel_fase(f),
                                                   min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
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
        og = {"ligado": {}}   # a ESPN e o ogol não têm a 2ª divisão venezuelana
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
                pref = _base(x.texto)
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
            base = _base(x.texto) if x else "rsssf"
            fonte_id = ((f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else
                         f"{base}:{x.texto.split('_', 1)[1]}" if base in ("ligafutve", "soccerway") else f"rsssf:{x.texto}")
                        if x else ex["fonte_id"])
            if x and getattr(x, "sw_id", None):   # parte 3b: o jogo casado com o Soccerway (a data dele, VEN2-019)
                fonte_id += f" {x.sw_id}"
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
                                  _ROTULO.get(base, "RSSSF"), fonte_id,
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
                    pref = _base(tb["fonte"])
                    so_tabela[r["clube"]][f"{pref}:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("venez", "wiki", "ligafutve")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"Liga FUTVE ({ligafutve.PAGINAS[tb['fonte'][10:]][2]})"
                                                                     if tb["fonte"].startswith("ligafutve")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if e.temporada in TOPS_FICHA and e.temporada not in TOPS_CONFERIDOS:
            # VEN2-016 (D-75, parte 3b): sem 2ª fonte (2007/08: a RSSSF só tem o Apertura; 2010/11: só o Apertura; 2011/12
            # a 2016: a RSSSF não tem a temporada), o artilheiro da ficha não entra
            jog, cls, ng = TOPS_FICHA[e.temporada]
            d["log"].append(f"artilheiro da ficha da Wikipédia ({jog}, {ng} gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)")
        elif e.temporada in TOPS_FICHA:   # ven-2: o artilheiro da ficha da Wikipédia, conferido com a RSSSF (2002/03 a 2009/10)
            jog, cls, ng = TOPS_FICHA[e.temporada]
            cs = [clube(c_, e.ano_inicio) or c_ for c_ in cls]
            # com dois clubes na temporada (2002/03 a 2004/05), fica o primeiro da ficha; o outro vai para o relatório
            L["artilheiros"].append([e.temporada, jog, cs[0] if cs else "", ng,
                                     f"Wikipédia (es), ficha da temporada; RSSSF ({TOPS_CONFERIDOS[e.temporada]}, Topscorers)"])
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
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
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
            fase = tb["t"].fase if tb["fonte"].startswith(("venez", "wiki", "ligafutve")) else ""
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
    linhas = ["# 2ª divisão venezuelana (Segunda División, Liga FUTVE 2) — coleta de dados", "",
              "Gerado por `python coleta/ven-2/importar.py`. Pacote em `data/coleta/ven-2/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1944 a 2026. **Edições:** {n_ed}: a "
              "Segunda División amadora de 1944 (RSSSF, venez43.html: só o campeão, La Salle); 1962 (o Unión Deportiva Canarias, "
              "campeão pela Wikipédia em espanhol, sem outra fonte); de 1979 (a primeira edição profissional) a 2024, uma por "
              "título da lista de campeões da RSSSF (`venez2champ.html`; 1983, 1995/96 e 1999/00 sem torneio); 2025 e 2026 pela "
              "Wikipédia em espanhol (D-30). A Wikipédia dá o Llaneros de Guanare campeão de 1995/96, mas o Llaneros jogou a 1ª "
              "divisão naquela temporada (venez96.html da RSSSF): fica a lista da RSSSF. Os torneios do ano (Apertura e "
              "Clausura) são fases da edição anual, com o nome no prefixo da fase (\"Apertura: Final\").", "",
              f"**Edições sem jogos ({n_sem}):** 1944 a 1998/99: o campeão e o vice da lista; 1991/92 a 1993/94 com as tabelas "
              "da RSSSF.", "",
              "**Fora do escopo:** a Segunda División B e os Aspirantes (o 3º nível) e as séries que misturam os últimos da 2ª "
              "com os primeiros da 3ª (\"Torneo de Ascenso y Permanencia\" de 2005/06; \"Serie/Torneo de Promoción y "
              "Permanencia\" e \"Permanencia\" de 2012/13 a 2015), como os playoffs contra a 3ª divisão da 2ª argentina.", "",
              "**Times reservas:** os times B dos clubes da 1ª (Caracas FC B, Deportivo Táchira B, Mineros de Guayana B...) "
              "entram como clube à parte, \"<clube> (reservas)\", como na 2ª divisão argentina e na colombiana; o nome sem o "
              "\"B\" numa temporada em que o time principal jogava a 1ª (conferido no pacote da ven-1) também é o time B.", "",
              "**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/ven-1/rsssf/`): base de jogos de "
              "2000/01 a 2010/11, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). "
              "Wikipédia em espanhol (páginas \"Segunda División de Venezuela <ano>\", `data/coleta/ven-2/wikipedia/`): jogos e "
              "tabelas de 2011/12 a 2026; a ficha de cada página é a segunda fonte do campeão e do vice. A ESPN e o ogol não têm "
              "a 2ª divisão venezuelana.", "",
              "**Clubes:** a identidade segue a da ven-1 (`coleta/ven-1/clubes_ven.py`): nome novo na mesma cidade é o mesmo "
              "clube; licença comprada ou mudança de cidade é outro clube (detalhe em `coleta/ven-2/clubes_ven2.py`).", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "
              "\"Desempate da promoção (contra a 1ª divisão)\"; ela e os desempates não contam na tabela, e quem só joga "
              "desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a "
              "calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: "
              "2 até 1994/95 e 3 a partir de 1995/96.", "",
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
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao, abaixo=r"Tercera|Segunda Divisi.n B")
    for _t, _cs in _reb.marcar.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
    REBAIXADOS_FORA.update(_reb.fora)
    # VEN2-004 (parecer de 29/12/2026): os rebaixados que a regra comum não pega, com a prova na observação
    for _t, _cs in REBAIXADOS_EXTRA.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
        for _c, _nota in _cs.items():
            assert _c not in REBAIXADOS_FORA.get(_t, set()), (_t, _c)
            OBS_CLASSIF[(_t, _c)] = _nota
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
