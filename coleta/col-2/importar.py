"""Junta as fontes da 2ª divisão colombiana (Primera B) e grava o pacote em data/coleta/col-2/pacote/ e o relatório em
docs/coleta/col-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção "Second Level" das páginas anuais (data/coleta/col-1/rsssf/, só leitura): base de jogos, fases,
  grupos, rodadas, datas e autores dos gols de 1995/96, 1996/97, 2000-2010; tabelas publicadas (conferência) e o "Final
  Ranking" de 1991-1998 (ordem oficial da classificação).
- Wikipédia em espanhol (wikipedia_jogos.py, páginas "Primera B <ano> (Colombia)"): jogos de 1991, 1992, 1995, 1997-1999 e
  2011-2025, a fase regular de 2003 e a promoção de 2010; a ficha de cada página é a segunda fonte do campeão e do vice.
- A ESPN e o ogol não têm a Primera B.

Uso: python coleta/col-2/importar.py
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
from clubes_col2 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (Copa Concasa I e II, Torneo I e II, Copa
# Premier I e II, Apertura e Finalización) ficam no nível 0 e as fases dentro deles valem até 5: só a final do ano (sem
# prefixo) decide o título. Desempates, a promoção contra a 1ª divisão e a final extra de 2021 ficam no 0.
NIVEL_FASE = {"": 0, "Segunda fase": 1, "Desempate do 2º lugar": 0, "Desempate do acesso": 0, PROMOCAO: 0,
              "Desempate do título (final extra)": 0, "Quartas de final": 3, "Quadrangulares semifinais": 4, "Triangulares": 4,
              "Hexagonal final": 5, "Octogonal final": 5, "Semifinal": 5, "Quadrangular final": 6, "Final": 6}


def nivel_fase(f: str) -> int:
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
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
    # RC5-137 (26/12/2026): os jogos das fases "Desempate ..." ficam fora dos números da campanha (plano de coleta,
    # "Desempate fora da tabela"; como a par-2, PAR2-006); a ordem entre os empatados continua decidida por eles
    # (ordena_desempates)
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], nivel_fase(j["fase"]))
    # campeão pela lista da RSSSF (colchamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    log += p.pop("log_ordem", [])   # D-263 e D-74: a Tabla de reclasificación (ordem_da_pagina)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def ordem_da_pagina(e: Edicao, p: dict, clubes: list[str], calc: dict) -> dict | None:
    """D-263, item 4, e D-74 (Guilherme, 29/12/2026; RC5-455, RC5-457): a "Tabla de reclasificación" da Wikipédia em
    espanhol (a soma de todos os jogos do ano, com quadrangulares e finais, sem a promoção) é a classificação que a página
    publica: dentro da fase alcançada, vale a ordem dela (ordem_final.chave, fases.ordem_pagina). Só quando a tabela tem
    todos os clubes da edição e os jogos de cada um batem com os do pacote (a de 1991 a 1994 e a de 2002 são de uma parte
    do ano: ficam de fora sozinhas); o motivo vai para o log da edição."""
    import wiki_tabelas
    chave_wiki = e.wiki or e.temporada   # 2006-2009: a página baixada (data/coleta/col-2/wikipedia), sem jogos dela
    if not (wiki_tabelas.wj.PASTA / f"es_{chave_wiki}.txt").exists():
        return None
    ordem, prova = ordem_final.ordem_publicada(wiki_tabelas.tabelas(chave_wiki, so=r"(?i)reclasificaci"),
                                               lambda n: clube(n, e.ano_inicio), clubes,
                                               {c: x[0] for c, x in calc.items()})
    p.setdefault("log_ordem", []).append(
        f"D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación ({prova})" if ordem else
        f"D-263/D-74: Tabla de reclasificación não usada ({prova})")
    return ordem


# RC5-137 (26/12/2026): os desempates fora da campanha, com a ordem entre os empatados decidida por eles; a cópia local
# (que estava aqui e na bol-1, ven-1, arg-2, col-2 e uru-2) foi para o código comum em 29/12/2026
ordena_desempates = ordem_final.ordena_desempates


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
        # RC5-137: entre os empatados na tabela publicada, a ordem do desempate (1953 da uru-2: Progreso vice pelo
        # triangular; 2013/14 da arg-2: Independiente acima do Huracán)
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv)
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
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
        fases.ordem_pagina = ordem_da_pagina(e, p, clubes, calc)   # D-263 e D-74 (RC5-455, RC5-457)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv, fases)   # RC5-137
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
# D-57 a (04/12/2026, COL2-002): o vice de 2002 é o Alianza Petrolera, finalista da Primera B na lista homologada pela Dimayor
# (Wikipédia es: final Centauros 0-0 e 1-0); a RSSSF dá o Deportes Tolima B, time reserva que não podia subir
VICE_DECIDIDO = {"2002": "Alianza Petrolera"}
OBS_CLASSIF = {("2002", "Deportes Tolima (reservas)"): "finalista da \"Final Second Level\" da RSSSF com o Centauros; como "
                                                      "time reserva não subia, e o vice da Dimayor é o Alianza Petrolera (D-57)"}
REBAIXADOS: dict[str, set[str]] = {}
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte
# RC5-414 (29/12/2026): 2002. A ficha da Wikipédia em espanhol (es_2002.txt, linha 17, "Descendidos = Real Cartagena") fala do
# Real Cartagena da 1ª, que caiu para a B (RSSSF col02:1280, "Relegated: Real Cartagena", na parte da 1ª divisão), e o
# leitor comum a punha no time reserva da B. Quem caiu para a Primera C foi o El Cerrito: "Tabla del descenso" da Dimayor
# na mesma página (linha 621, "14. El Cerrito (D)", e linha 631, "Descenso a Primera C para la temporada 2003"), e o
# quadro "Descendido a la Primera C" da página de 2003 (es_2003.txt, linha 57, "El Cerrito ... Peor promedio acumulado en la
# Primera B"); ele não joga a col-2 de 2003. (O quadro "Descendidos a la Primera C: Ninguno" da página de 2002, linhas
# 57-60, é o das mudanças de antes da temporada, ao lado do "Ascendidos a la Primera B: Independiente Medellín B, Campeón
# de la Primera C 2001".) Linhas dos es_*.txt contadas a partir de 1.
REBAIXADOS_LISTA: dict[str, set[str]] = {"2002": {"Deportivo El Cerrito"}}
NAO_REBAIXADOS: dict[str, dict[str, str]] = {
    "2002": {"Real Cartagena (reservas)": "o \"Descendidos = Real Cartagena\" da ficha da Wikipédia é o Real Cartagena da 1ª "
                                          "divisão, que caiu para a B; o rebaixado da B para a Primera C foi o El Cerrito "
                                          "(Tabla del descenso, es_2002.txt:621) (RC5-414)"},
}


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
        "slug": SLUG, "nome": "Segunda Divisão Colombiana", "nome_curto": "Colombiano 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "COL", "pais_nome": "Colômbia", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Colombiano 2ª divisão",
        "menu_painel": "Colômbia · 2ª divisão", "do_painel": "da 2ª divisão colombiana", "o_painel": "a 2ª divisão colombiana",
        "observacao": "Categoría Primera B, 2ª divisão colombiana, de 1991 (a primeira temporada) a 2025: uma edição por título da "
                      "lista de campeões da RSSSF. 1995/96 e 1996/97 no calendário europeu, com o Torneo Adecuación de 1997 à "
                      "parte; 2021 e 2025 com dois torneios (I e II). Em 2002 a Primera B foi jogada junto com o Torneo Nacional de "
                      "Reservas: os times reservas dos clubes da 1ª entram como clube à parte (\"<clube> (reservas)\"). Jogos "
                      "completos de 1995/96, 2000, 2001 e 2003 a 2025; parciais nos outros anos; 1993 e 1994 só com a ordem final."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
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
        og = {"ligado": {}}   # a ESPN e o ogol não têm a Primera B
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
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("col", "wiki")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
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
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else ""   # 1989: sem campeão, sem vice
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["Wikipédia (es)"] if e.wiki else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])), e.obs])
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes que só estão no "Final Ranking" (sem jogos nem tabela: 1993, 1994, o Torneo Adecuación de 1997)
    for d in eds:
        for c, n in d["p"].get("ranking_nomes", {}).items():
            so_tabela[c][f"rsssf:{n}"].append(d["e"].ano_inicio)
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    for c in sorted(usados):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov, cid, "COL", "|".join(partes)])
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
            fase = tb["t"].fase if tb["fonte"].startswith(("col", "wiki")) else ""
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
    linhas = ["# 2ª divisão colombiana (Primera B) — coleta de dados", "",
              "Gerado por `python coleta/col-2/importar.py`. Pacote em `data/coleta/col-2/pacote/`.", "",
              f"**Escopo (ok do Guilherme, 02/12/2026):** a Categoría Primera B de 1991 (a primeira temporada; antes não houve 2ª "
              f"divisão nacional) a 2025. **Edições:** {n_ed}, uma por título da lista de campeões da RSSSF (`col2champ.html`): "
              "1995 foi o torneio de transição; 1995/96 e 1996/97 seguiram o calendário europeu e o Torneo Adecuación de 1997 é "
              "edição à parte; 2021 e 2025 tiveram dois torneios (2021-I e 2021-II; 2025-I e 2025-II, D-48). Os torneios do ano (Copa Concasa I e II, Torneo I e "
              "II, Copa Premier I e II, Apertura e Finalización) são fases da edição anual, com o nome no prefixo da fase "
              "(\"Apertura: Final\"). A final extra de 2021 (Atlético Huila, campeão de 2020, x Deportes Quindío, campeão da "
              "2021-I, ganha pelo Huila) é a fase \"Desempate do título (final extra)\" da 2021-I: não muda o campeão da lista.", "",
              f"**Edições sem jogos ({n_sem}):** 1993 e 1994 (nem a RSSSF nem a Wikipédia têm os jogos): entram com a ordem final "
              "da RSSSF (\"Final Ranking\") e o campeão.", "",
              "**2002:** a Primera B foi jogada junto com o Torneo Nacional de Reservas (Wikipédia em espanhol). Os times B dos "
              "clubes da 1ª entram como clube à parte, \"<clube> (reservas)\", como na 2ª divisão argentina; a final da RSSSF "
              "(\"Final Second Level\") foi Centauros x Deportes Tolima B.", "",
              "**Fontes:** RSSSF (seção \"Second Level\" das páginas anuais em `data/coleta/col-1/rsssf/`): base de jogos de "
              "1995/96, 1996/97 e 2000-2010, com fases, grupos, rodadas, datas e autores dos gols; tabelas publicadas (conferência) "
              "e o \"Final Ranking\" de 1991-1998 (ordem oficial da classificação). Wikipédia em espanhol (páginas \"Primera B "
              "<ano> (Colombia)\", `data/coleta/col-2/wikipedia/`): jogos de 1991, 1992, 1995, 1997-1999 e 2011-2025, a fase "
              "regular de 2003 (a RSSSF só traz as últimas rodadas) e a promoção de 2010; a ficha é a segunda fonte do campeão e "
              "do vice. A ESPN e o ogol não têm a Primera B.", "",
              "**Clubes:** a identidade segue o artigo da Wikipédia em espanhol (o mesmo artigo é o mesmo clube, salvo quando ele "
              "diz que o clube desapareceu ou foi fundado de novo): Academia Bogotana é o Girardot FC; Bello FC, o Atlético "
              "Bello; Itagüí FC e Florida Soccer, o Deportivo Antioquia; Unión Soacha, o Pumas de Casanare; Depor FC, o Atlético "
              "FC de Cali; Deportivo Rionegro, o Leones FC; Chicó FC, o Boyacá Chicó. A RSSSF diz que o Atlético Buenaventura "
              "virou o Unicosta em 1995 (mudança para Barranquilla); a Wikipédia os trata como clubes diferentes: ficam separados.", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "
              "\"Desempate da promoção (contra a 1ª divisão)\"; ela e os desempates não contam na tabela, e quem só joga "
              "desempates fica fora da classificação. A classificação é o \"Final Ranking\" da RSSSF quando existe (1991-1998); "
              "depois, a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o "
              "campeão e o vice da lista da RSSSF ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.", "",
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
    from ler_rsssf import vices
    VICES.update(vices())
    VICES.update(VICE_DECIDIDO)
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    # parecer de 23/12/2026, item 1: rebaixados pela Wikipédia (ficha "descendidos") e pela RSSSF ("Relegated:", linhas "-.",
    # regra no texto, nota da tabela), conferidos entre si e com a edição seguinte (rebaixados_sul.py); as divergências vão
    # para o log de cada edição no relatório
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao, listas=REBAIXADOS_LISTA,
                                   nao_marcar=NAO_REBAIXADOS)
    for _t, _cs in _reb.marcar.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
    REBAIXADOS_FORA.update(_reb.fora)
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
