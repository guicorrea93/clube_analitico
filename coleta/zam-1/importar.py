"""Junta as fontes do campeonato nacional da Zâmbia e grava o pacote em data/coleta/zam-1/pacote/ e o relatório em
docs/coleta/zam-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): o campeão na lista zambchamp.html (sem vice); a página de cada temporada: jogos, rodadas, datas
  e autores dos gols onde há, e as tabelas, que são a conferência.
- Wikipédia em inglês: a lista de campeões por clube (2ª fonte). O ogol não tem a liga.

Uso: python coleta/zam-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import outras_fontes  # noqa: E402
import wiki_tabelas  # noqa: E402
from clubes_zam import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, NUM_CLUBES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import EXPLICACOES, NOTA_CLASS, OBS_SOCCERWAY  # noqa: E402
from ler_rsssf import campeoes, parcial  # noqa: E402
from rsssf_africa import chave, reposiciona_pelos_pontos, sem_marca, so_vencedor  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Eliminatórias": 1, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1,
              "Desempate do 6º lugar": 0, "Desempate do 9º lugar": 0, "Fase final": 2, "Hexagonal final": 3, "Mata-mata final": 3,
              "Quartas de final": 4, "Semifinal": 5, "Jogos de classificação": 0, "Jogos de classificação": 0, "Jogos de classificação": 0, "Final": 6, "Desempate do título": 6}
# título que não vem da lista da RSSSF: a fonte
FONTE_TITULO: dict[str, str] = {}
WIKI: dict[str, str] = {}
# artilheiros (D-75: só onde duas fontes se conferem; ZAM1-012): a lista da RSSSF conferida com a Wikipédia en (artigo da
# liga, "Top goalscorers") ou com o zambianfootball.co.zm (60 anos da liga: 1962, 1972, 1995). 2003 a 2008: as listas da
# RSSSF somam gols de copa, de jogos internacionais e de seleção (decisão D-108, ZAM1-D3, opção A, 16/12: entram com a
# nota). Sem artilheiro onde as fontes não se conferem (2009 a 2012, 2016, 2017, 2021/22 em diante) e onde só uma fonte
# traz a lista (1976, 1988); a contagem dos gols com autor não entra (fonte única)
_F2 = "RSSSF e Wikipédia (en)"
_FCOPA = "RSSSF e Wikipédia (en); inclui gols de copa, de jogos internacionais e de seleção (RSSSF)"
_FZF = "RSSSF e zambianfootball.co.zm (gols na liga)"
TOPS: dict[str, list] = {
    "1962": [("Ron Jervis", "Mufulira United", 45, _FZF)],   # zambianfootball: "Mufulira United's Ron Jervis ... 45 league goals"
    "1972": [("Godfrey Chitalu", "Kabwe Warriors", 49, _FZF)],   # "Godfrey Chitalu scored 107 goals, 49 of which were in the league"
    # (1995: a RSSSF dá a do ano, "Season: Denis Lota 23", e a da liga, "League: Aaron Lubunda 18"; o zambianfootball, a da liga)
    "1995": [("Aaron Lubunda", "City of Lusaka", 18, _FZF)],
    "2002": [("Rotson Kilambe", "Zanaco", 17, _F2), ("Zacchariah Simukonda", "Red Arrows", 17, _F2)],
    "2003": [("Francis Kombe", "Power Dynamos", 18, _FCOPA), ("John Lomani", "Power Dynamos", 18, _FCOPA),
             ("Musonda Mweuke", "Kabwe Warriors", 18, _FCOPA)],
    "2004": [("Jimmy Mumba", "Green Buffaloes", 15, _FCOPA + "; lista de 11/12")],
    "2005": [("Dube Phiri", "Red Arrows", 28, _FCOPA + "; Young Arrows e Red Arrows na RSSSF")],
    "2006": [("Winstone Kalengo", "Zanaco", 28, _FCOPA)],
    "2007": [("Rainford Kalaba", "Zesco United", 23, _FCOPA + "; lista de 18/11")],
    "2008": [("Roger Kola", "Zanaco", 13, _FCOPA)],
    "2013": [("Reynold Kampamba", "Nkana", 18, _F2)],
    "2014": [("Jackson Mwanza", "Zesco United", 15, _F2)],
    "2015": [("Winston Kalengo", "Zesco United", 18, _F2)],
    "2018": [("Idris Mbombo", "Nkana", 20, _F2)],
    # (2019: a RSSSF dá também Adams Zikiru, 10, que a Wikipédia não tem)
    "2019": [("Laudit Mavugo", "NAPSA Stars", 10, _F2), ("Austin Muwowo", "Forest Rangers", 10, _F2)],
    # (2019/20 e 2020/21: o clube da RSSSF; a Wikipédia dá Power Dynamos e Green Buffaloes)
    "2019/20": [("James Chamanga", "Red Arrows", 16, _F2 + " (clube da RSSSF)")],
    "2020/21": [("Moses Phiri", "Zanaco", 17, _F2 + " (clube da RSSSF)")],
}
# vice que a lista de campeões não traz (zambchamp.html não tem vice): o da página da temporada (ZAM1-001) ou da decisão
# D-107 (ZAM1-D2, opção A, 16/12: 1962, ZAM1-005)
VICE: dict[str, str] = {
    "1962": "City of Lusaka",       # "City of Lusaka (runners-up)"; zambianfootball e Wikipédia en: "ahead of City of Lusaka"
    "1963": "Roan United",          # "Roan United [runners-up]"
    "1964": "Roan United",          # "Runners-up: Roan United"
    "1982": "Mufulira Blackpool",   # "Top Final Table: 1.Nkana Red Devils 2.Mufulira Blackpool"
}
# classificação dita em texto pela página (sem tabela), com a posição da página (sem renumerar: ZAM1-001 e ZAM1-006):
# temporada -> [(posição, nome, {números que a página dá}, nota)]. Nas edições com classificação incompleta (parcial) as
# linhas vêm depois das da tabela
_N0 = {}
CLASS_PAGINA: dict[str, list[tuple[int, str, dict, str]]] = {
    "1963": [(1, "Mufulira Wanderers", _N0, ""), (2, "Roan United", _N0, ""), (7, "Mufulira Blackpool", _N0, "")],
    "1964": [(1, "City of Lusaka", _N0, ""), (2, "Roan United", _N0, ""), (7, "Mufulira Blackpool", _N0, "")],
    "1966": [(12, "Kabwe United", {"v": 2, "e": 2, "pts": 6}, "\"Bottom Team\" (6 pontos: 2 vitórias, 2 empates)")],
    "1975": [(1, "Green Buffaloes", _N0, ""),
             (13, "Kabwe Warriors", {"j": 26, "v": 6, "e": 7, "d": 13, "pts": 19},
              "13º de 14; não caiu porque a liga passou de 14 para 16 clubes")],
    "1976": [(1, "Mufulira Wanderers", _N0, ""), (3, "Ndola United", _N0, "")],
}
_PAGINA = lambda t: f"zamb{int(t[:4]) % 100:02d}"
# edição com tão poucos jogos que a classificação calculada não diz nada: só o campeão da lista (o vencedor do único
# jogo conhecido não é o vice: ZAM1-001)
SO_CAMPEAO: dict[str, str] = {t: "um jogo conhecido" for t in ("1967", "1971", "1973")}
# edição em que, depois dos jogos de classificação, os outros clubes vão pelos pontos das tabelas dos grupos (D-02 A;
# 2019, duas séries: ZAM1-008)
PELOS_PONTOS: set[str] = {"2019"}
# nome da época (D-106, ZAM1-D1, opção A, 16/12): vai no nomes_fonte como "epoca:" (anos: o ano_inicio das temporadas)
EPOCAS: dict[str, list[tuple[str, int, int]]] = {
    "Kabwe Warriors": [("Broken Hill Warriors", 1962, 1965)],       # "later renamed Kabwe Warriors" (renomeado em 1966)
    "Konkola Blades": [("Bancroft North End", 1962, 1964)],         # "Bancroft North End (now called Konkola Blades)"
    "NAPSA Stars": [("Profund Warriors", 1987, 2011)],              # "renamed NAPSA Stars ahead of the 2012 season"
    "Prison Leopards": [("FC Leopards", 2025, 2025)],               # "Prison Leopards were renamed FC Leopards"
    "Kalulushi Modern Stars": [("Chibuluma Modern Stars", 2001, 2001)],   # "new name for Kalulushi Modern Stars"
    "Kafue Celtic": [("Lusaka Celtic", 2004, 2006)],                # "Lusaka Celtic moved to Kafue and were renamed"
}

# classificação montada com mais de uma tabela publicada, na ordem ("página:linha"); os clubes que faltam vêm depois, pela
# posição no grupo e pelos pontos. 1ª fase em grupos + fase final: a fase final dá as primeiras posições
TABELAS_CLASS: dict[str, list[str]] = {
    "1999": ["zamb99:310"],   # a "Last Table Known" (depois da última rodada; falta um jogo adiado)
}
# tabelas que fecham a classificação, depois dos clubes que só jogaram a 1ª fase
TABELAS_FIM: dict[str, list[str]] = {}
# ordem final decidida fora das tabelas: a lista inteira, ou só o topo (os outros clubes vêm depois, na ordem calculada)
ORDEM_FINAL: dict[str, list[str]] = {
    # 2019: final (Zesco United 0-0 Green Eagles, 3-1 nos pênaltis) e jogo do 3º lugar (Zanaco 1-3 Buildcon, 29/06); os
    # outros pelos pontos (D-02 A; ZAM1-008)
    "2019": ["Zesco United", "Green Eagles", "Buildcon", "Zanaco"],
}
# rebaixamento que a tabela não diz (ou diz errado)
SITUACAO_FIXA: dict[str, dict[str, str]] = {
    # "Relegated: Ndola Wanderers, Nkwazi, Kalulushi Modern Stars and Mufulira Blackpool" (a tabela não marca)
    "1999": {c: "rebaixado" for c in ("Ndola Wanderers", "Nkwazi", "Kalulushi Modern Stars", "Mufulira Blackpool")},
    # "Relegated: Konkola Blades, Kabwe United" (a "Final Ranking" não marca; ZAM1-004)
    "1986": {c: "rebaixado" for c in ("Konkola Blades", "Kabwe United")},
}

def anulados(temporada: str) -> dict[str, str]:
    """Clubes excluídos com os resultados anulados na edição (explicacoes.ANULA_CLUBE: (clube, motivo) ou lista deles):
    {clube: motivo}."""
    import explicacoes
    v = getattr(explicacoes, "ANULA_CLUBE", {}).get(temporada)
    if not v:
        return {}
    return {v[0]: v[1]} if isinstance(v[0], str) else {q: m for q, m in v}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p", "emp": "emp"}.get(esp, "")


def wiki_por_clube(e: Edicao) -> dict[str, list[int]]:
    """Tabela da Wikipédia da temporada: clube -> [J, V, E, D, GP, GC] (a primeira linha de cada clube)."""
    saida: dict[str, list[int]] = {}
    for tb in wiki_tabelas.tabelas(e.temporada):
        for r in tb:
            c = clube(r["nome"], e.ano_inicio) or clube(re.sub(r"^(El|Al)[- ]", "", r["nome"]), e.ano_inicio)
            if c:
                saida.setdefault(c, [r[k] for k in ("j", "v", "e", "d", "gp", "gc")])
    return saida


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    difs = conferir_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    clubes = sorted({x for j in jogos for x in (j["m"], j["v"]) if x} |
                    {r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"] and (e.sem_jogos or e.incompleta)})
    calc = soma(jogos, set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    camp_txt, vice_txt = ("", "") if e.cancelada else cps.get(e.temporada, ("", ""))
    camp_txt = e.campeao_rsssf or camp_txt
    vice_txt = VICE.get(e.temporada, vice_txt)
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    vice = clube(vice_txt, e.ano_inicio) if vice_txt else None
    for txt, c in ((camp_txt, campeao), (vice_txt, vice)):
        if txt and not c:
            log.append(f"clube da lista de campeões da RSSSF não reconhecido: {txt}")
    # campeão com nome reconhecido (senão a edição ficava "sem campeão" sem aviso, NGA1-001) e conferido com a 2ª fonte,
    # a lista de campeões da Wikipédia (WIKI): divergência e nome não reconhecido vão para o log
    if camp_txt and not campeao:
        raise SystemExit(f"{e.temporada}: campeão da lista da RSSSF não reconhecido: {camp_txt!r} (falta regra no clubes_*.py)")
    wcamp = WIKI.get(e.temporada) or ""
    wcamp = wcamp if isinstance(wcamp, str) else wcamp[0]   # (no egy-1 a lista é só o nome)
    if wcamp and campeao:
        wc = clube(wcamp, e.ano_inicio)
        if wc is None:
            log.append(f"campeão da Wikipédia não reconhecido: {wcamp} (RSSSF: {campeao})")
        elif wc != campeao:
            log.append(f"campeão diferente na Wikipédia: {wc} (RSSSF: {campeao})")
    wk = wiki_por_clube(e)
    final = classificacao(e, p, calc, nivel, campeao, vice, clubes, difs, wk, log)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases, "wiki": wk}


def pontos_de(e: Edicao, v: int, emp: int, d: int) -> int:
    pv, pe, pd = e.pontos
    return v * pv + emp * pe + d * pd


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, vice: str | None, clubes: list[str],
                  difs: list, wk: dict, log: list[str]) -> list[dict]:
    """Classificação final pela tabela publicada (ordem oficial, pontos com punições): a que traz todos os clubes; ou as
    de TABELAS_CLASS, emendadas; ou, com grupos, as dos grupos pela posição. A linha que não fecha com os jogos fica com
    os números dos jogos quando a tabela da Wikipédia confirma os jogos (erro de digitação da tabela da RSSSF). Sem
    tabela, calculada (fase alcançada, pontos, saldo, gols pró). Com só a classificação incompleta da página (posição, às
    vezes jogos e pontos), ela é a classificação. O campeão da lista oficial fica em 1º e o vice (desde 1956/57) em 2º."""
    if e.parcial:
        return parcial_class(e, campeao, vice, log)
    if e.temporada in SO_CAMPEAO:
        return podio([], campeao, vice, log)
    if e.temporada in CLASS_PAGINA:
        return podio(linhas_da_pagina(e, log), campeao, vice, log)
    tabs = [tb for tb in p["tabelas"] if not tb.get("acumulada") and not tb.get("parcial") and not tb.get("desempate")]
    por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in tabs}
    partes: list[dict] = []
    if e.temporada in TABELAS_CLASS:
        partes = [por_id[k] for k in TABELAS_CLASS[e.temporada] if k in por_id]
    else:
        todos = next((tb for tb in tabs if {r["clube"] for r in tb["linhas"]} >= set(clubes) - {None}), None)
        # sem tabela com todos os clubes: a última tabela da fase final dá as primeiras posições (na RD Congo a fase final
        # muda de nome todo ano: "Final Stage", "Second Group Phase", "Playoff Stage"...)
        final = [tb for tb in tabs if tb["t"].fase == "Fase final"]
        if todos:
            partes = [todos]
        elif final:
            partes = [final[-1]]
    linhas: list[dict] = []
    vistos: set[str] = set()
    errada = {(c, tuple(pub)) for _, c, pub, calc_ in difs if wk.get(c) == calc_}

    def da_tabela(r: dict, tb: dict, nota: str = "") -> dict:
        nums = [r[k] for k in ("j", "v", "e", "d", "gp", "gc")]
        fonte = f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"
        if (r["clube"], tuple(nums)) in errada:
            nums = calc[r["clube"]]
            fonte += "; números dos jogos (a tabela da Wikipédia confirma os jogos)"
        pts = r["pts"] if (r["clube"], tuple([r[k] for k in ("j", "v", "e", "d", "gp", "gc")])) not in errada else             pontos_de(e, nums[1], nums[2], nums[3])
        return {"clube": r["clube"], "j": nums[0], "v": nums[1], "e": nums[2], "d": nums[3], "gp": nums[4], "gc": nums[5],
                "pts": pts, "ajuste": pts - pontos_de(e, nums[1], nums[2], nums[3]), "obs": (r.get("obs", "") + " " + nota).strip(),
                "fonte": fonte}

    for tb in partes:
        da, pub = [], []
        for r in tb["linhas"]:
            if r["clube"] and r["clube"] not in vistos:
                vistos.add(r["clube"])
                da.append(da_tabela(r, tb))
                pub.append(r["pts"])
        linhas.extend(reposiciona_pelos_pontos(da, pub))   # linha com os números dos jogos: posição dos pontos
    # clubes que faltam: das outras tabelas (grupos), pela posição no grupo e pelos pontos
    fim = [por_id[k] for k in TABELAS_FIM.get(e.temporada, []) if k in por_id]
    do_fim = {r["clube"] for tb in fim for r in tb["linhas"]}
    resto = []
    for tb in tabs:
        for k, r in enumerate(tb["linhas"], 1):
            if r["clube"] and r["clube"] not in vistos | do_fim and (not clubes or r["clube"] in clubes):
                resto.append((nivel[r["clube"]], r.get("pos") or k, r["pts"], r["gp"] - r["gc"], r["gp"], r, tb))
                vistos.add(r["clube"])
    from rsssf_africa import ordena_eliminados  # noqa: E402
    for *_, r, tb in ordena_eliminados(resto):   # D-02 (CIV1-019): pontos entre tabelas, a ordem da página dentro
        linhas.append(da_tabela(r, tb))
    for tb in fim:
        for r in tb["linhas"]:
            if r["clube"] and r["clube"] not in vistos:
                vistos.add(r["clube"])
                linhas.append(da_tabela(r, tb))
    # clubes sem tabela: calculados; o clube excluído com os resultados anulados (explicacoes.ANULA_CLUBE) fica no fim,
    # com o motivo na observação (RSA1-006)
    anul = anulados(e.temporada)
    pts_c = lambda c: pontos_de(e, *calc.get(c, [0] * 6)[1:4])
    for c in sorted(set(clubes) - vistos, key=lambda c: (-nivel[c], -pts_c(c), c)):
        x = calc.get(c, [0] * 6)
        linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pts_c(c),
                       "ajuste": 0, "obs": "", "anulado": anul.get(c, ""),
                       "fonte": ("fora da tabela publicada: resultados anulados" if c in anul else
                                 "calculada (fora das tabelas publicadas)") if p["tabelas"] else
                       "calculada com os jogos que a página traz (fase alcançada, pontos)"})
    # mata-mata decidido depois da liga (final, desempate do título): campeão e finalista em cima
    # (só quando a final decide o título: a "final" do grupo do rebaixamento não sobe ninguém)
    finalistas = [c for c in clubes if nivel[c] >= 6]
    finalistas = finalistas if campeao in finalistas else []
    if e.temporada in PELOS_PONTOS:   # (a ordem estável: no empate de pontos, saldo e gols pró, a da tabela)
        linhas.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
    if e.temporada in ORDEM_FINAL:
        ordem = ORDEM_FINAL[e.temporada]
        assert set(ordem) <= {r["clube"] for r in linhas}, e.temporada
        linhas.sort(key=lambda r: ordem.index(r["clube"]) if r["clube"] in ordem else len(ordem))
    for c in sorted(finalistas, key=lambda c: c != campeao):
        r = next((r for r in linhas if r["clube"] == c), None)
        if r:
            linhas.remove(r)
            linhas.insert(0 if c == campeao else 1, r)
    return podio(linhas, campeao, vice, log)


def podio(linhas: list[dict], campeao: str | None, vice: str | None, log: list[str]) -> list[dict]:
    """Campeão em 1º e vice da lista (desde 1956/57) em 2º; sem classificação nenhuma, só os dois."""
    vazio = {"j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None, "ajuste": None, "obs": ""}
    for pos, c in ((1, vice), (0, campeao)):
        if not c:
            continue
        r = next((r for r in linhas if r["clube"] == c), None)
        # vice da lista que a tabela publicada põe em outro lugar (média de pontos, confronto direto, lista que resume
        # errado): fica a ordem da tabela, com aviso (MAR1-001); só a classificação calculada cede à lista
        resto = [x for x in linhas if x["clube"] != campeao]
        if pos == 1 and r is not None and resto and resto[0] is not r and r.get("pts") is not None and \
                resto[0].get("pts") is not None and not str(r.get("fonte", "")).startswith("calculada") and \
                not str(resto[0].get("fonte", "")).startswith("calculada") and \
                min(r.get("j") or 0, resto[0].get("j") or 0) >= len(linhas) - 1:   # tabela de pelo menos um turno
            log.append(f"vice da lista da RSSSF ({c}) não é o 2º da tabela publicada ({resto[0]['clube']}): fica a "
                       "ordem da tabela")
            continue
        if r is None:
            r = {"clube": c, **vazio, "fonte": "lista de campeões da RSSSF (zambchamp.html)" if pos == 0 else
                 f"vice pela RSSSF ({VICE_FONTE})"}
        else:
            linhas.remove(r)
        linhas.insert(min(pos, len(linhas)), r)
    # posição da página (classificação incompleta ou dita em texto, com buracos: "1.Mufulira Wanderers . 3.Broken Hill
    # Warriors"): fica a da página quando o campeão e o vice não mudaram a ordem dela; senão, 1, 2, 3... (ZAM1-006)
    pags = [r.get("pos_pag") for r in linhas]
    usa_pag = bool(linhas) and all(pags) and pags == sorted(pags) and len(set(pags)) == len(pags)
    for k, r in enumerate(linhas, 1):
        r["pos"] = r["pos_pag"] if usa_pag else k
    return linhas


VICE_FONTE = "página da temporada"


def parcial_class(e: Edicao, campeao: str | None, vice: str | None, log: list[str]) -> list[dict]:
    """Classificação incompleta da página (ler_rsssf.parcial): a ordem e a posição da página, com o que ela traz; depois,
    as linhas ditas em texto (CLASS_PAGINA)."""
    linhas = []
    for r in parcial(e):
        c = clube(r["nome"], e.ano_inicio, r.get("cidade"))
        if not c:
            log.append(f"clube da classificação incompleta não reconhecido: {r['nome']}")
            continue
        tem = r["v"] is not None and r["pts"] is not None
        linhas.append({"clube": c, "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                       "pts": r["pts"], "ajuste": (r["pts"] - pontos_de(e, r["v"], r["e"], r["d"])) if tem else None,
                       "obs": r.get("obs", ""), "fonte": f"RSSSF ({e.parcial[0]}, classificação incompleta)",
                       "pos_pag": r.get("pos")})
    return podio(linhas + linhas_da_pagina(e, log), campeao, vice, log)


def linhas_da_pagina(e: Edicao, log: list[str]) -> list[dict]:
    """Linhas da classificação que a página dá em texto (CLASS_PAGINA), com a posição e os números que ela traz."""
    saida = []
    for pos, nome, nums, nota in CLASS_PAGINA.get(e.temporada, []):
        c = clube(nome, e.ano_inicio)
        assert c, (e.temporada, nome)
        x = {k: nums.get(k) for k in ("j", "v", "e", "d", "gp", "gc", "pts")}
        completo = None not in (x["v"], x["e"], x["d"], x["pts"])
        saida.append({"clube": c, **x, "ajuste": (x["pts"] - pontos_de(e, x["v"], x["e"], x["d"])) if completo else None,
                      "obs": nota, "nota_pagina": nota, "fonte": f"RSSSF ({_PAGINA(e.temporada)}, texto da página)",
                      "pos_pag": pos})
    return saida


def situacao(r: dict, campeao: str | None, k: int, cancelada: bool) -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and not cancelada:
        return "vice"
    if re.search(r"(?<!not )\brelegated\b", r.get("obs", ""), re.I) and not cancelada:   # temporada cancelada: sem rebaixamento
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
    PACOTE.mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Campeonato Zambiano", "nome_curto": "Zambiano", "tipo": "liga", "nivel": 1,
        "pais": "ZAM", "pais_nome": "Zâmbia", "regiao": None, "confederacao": "CAF", "rotulo_painel": "Zambiano",
        "menu_painel": "Zâmbia · 1ª divisão", "do_painel": "do Campeonato Zambiano",
        "o_painel": "o Campeonato Zambiano",
        "observacao": "Campeonato nacional da Zâmbia de 1962 a 2025/26, como a lista de campeões da RSSSF (National "
                      "Football League, Premier League, Super League): ano civil até 2019, duas metades de 2019/20 em "
                      "diante. Sem a liga da Rodésia e Niassalândia de 1961 e os campeonatos regionais de antes de 1962."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        linha_de = lambda j: j["j"].linha if j["j"] else 10 ** 6
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0), min((linha_de(j) for j in p["jogos"] if j["fase"] == f), default=0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = eh_mata(f) and f != "Desempate do grupo B"
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = outras_fontes.ogol(e, p["jogos"])
        d["ogol"] = og
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            if j["j"] and j["j"].texto.startswith("ogol:"):
                continue   # o próprio jogo do ogol (ano em que ele é a base)
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                if clube(g[nm], e.ano_inicio):
                    nomes_fonte[j[lado]][f"ogol:{g[nm]}"].append(e.ano_inicio)
            x = j["j"]
            if (g["gols_mandante"], g["gols_visitante"]) != (x.gm, x.gv) and x.gm is not None and g["gols_mandante"] is not None:
                d["log"].append(f"placar diferente no ogol — {j['m']} x {j['v']} ({x.data}): RSSSF {x.gm}-{x.gv}, ogol "
                                f"{g['gols_mandante']}-{g['gols_visitante']}; fica o da RSSSF")
            dd, dr = outras_fontes._dia(g["data"]), outras_fontes._dia(x.data)
            if dr and dd and abs(dr - dd) > 3:
                d["log"].append(f"data diferente no ogol — {j['m']} x {j['v']}: RSSSF {x.data}, ogol {g['data']}; fica a da RSSSF")
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                pref = "ogol" if x.texto.startswith("ogol:") else "rsssf"
                nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pref}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    esp = "awd"
                else:
                    if x and so_vencedor(x.nota):   # "A bt B": a página diz só quem venceu
                        obs.append(f"vitória do {venc} sem placar conhecido (a página diz só quem venceu)")
                        esp = "vit_m" if j["esp"] == "wo_m" else "vit_v"   # vitória sem placar, não W.O. (CIV1-014)
                    else:
                        obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            elif x and j["esp"] == "awd" and j["gm"] is None:   # derrota dada aos dois ("awarded 0-3 against both")
                obs.append("decidido fora de campo")
            if j["esp"] == "emp":   # "A drw B": empate sem placar conhecido (RC5-084)
                obs.append("empate sem placar conhecido (a página diz só que foi empate)")
                gm = gv = None
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            if x and sem_marca(x.nota):
                obs.append(sem_marca(x.nota))
            if ex and ex.get("obs"):
                obs.append(ex["obs"])
            if x and (sw := OBS_SOCCERWAY.get((e.temporada, x.texto))):   # outra data ou outro mando no Soccerway (ZAM1-022)
                obs.append(sw)
            texto_autores = x.gols_texto if x else ""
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
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = f"Estádio do {loc_clube}" if loc_clube else local
            # (só o nome da cidade, como a coluna do local de 1991/92: vai para a cidade, não para o estádio)
            cidade = local if local and not loc_clube and not re.search(r"stad|estádio|ground|field|park", local, re.I) else None
            estadio = None if cidade else estadio
            rodada, data = (x.rodada, None if x.data_iv and x.data == x.data_iv else x.data) if x else (ex.get("rodada"), ex.get("data"))   # (D-228: intervalo da página, sem data)
            base = ("ogol" if x.texto.startswith("ogol:") else "rsssf") if x else ex.get("base", "rsssf")
            fonte_id = (x.texto if base == "ogol" else f"rsssf:{x.texto}") if x else ex["fonte_id"]
            go = og["ligado"].get(idx[id(j)])
            if go and base != "ogol":
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" and (not x or x.aceita_data(go["data"])) else None)  # (D-228)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, None, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, None,
                                  "ogol" if base == "ogol" else "RSSSF", fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else autores.sem_nota(texto_autores),
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            usados.add(r["clube"])
            # linha da tabela em que vitórias, empates e derrotas não somam os jogos ("[soma]", ler_rsssf.FROUXA): fica como
            # a página publica, sem ajuste de pontos (a diferença é da conta da página, não punição; ZAM1-002, 003, 007)
            soma_errada = "[soma]" in (r.get("obs") or "") and r["v"] is not None
            ajuste = None if soma_errada else r["ajuste"]
            nota = (f"V+E+D = {r['v'] + r['e'] + r['d']} na página ({r['j']} jogos): a linha fica como a página publica"
                    if soma_errada else r.get("nota_pagina") or NOTA_CLASS.get((e.temporada, r["clube"])) or "")
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], ajuste,
                                             SITUACAO_FIXA.get(e.temporada, {}).get(r["clube"],
                                                 situacao(r, d["campeao"], r["pos"], bool(e.cancelada))),
                                             FONTE_TITULO.get(e.temporada, r["fonte"]) if r["pos"] == 1 else r["fonte"],
                                             r.get("anulado") or nota or ("punição/bônus de pontos (tabela publicada)" if ajuste else "")])
        # tabelas publicadas (as da página da RSSSF)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                if r["clube"]:
                    nomes_fonte[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases), tb["t"].grupo, r["pos"], r["nome"],
                                                r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                                                f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: as listas conferidas por duas fontes (TOPS, D-75); sem elas, nenhum (a contagem dos gols com autor é
        # fonte única: ZAM1-012)
        for jog, ctxt, ng, *fonte in TOPS.get(e.temporada, []):
            c = clube(ctxt, e.ano_inicio)
            assert c, (e.temporada, ctxt)
            L["artilheiros"].append([e.temporada, jog, c, ng, fonte[0] if fonte else "Wikipédia (en)"])
        # edição
        final = d["final"]
        # vice: o 2º da classificação (com a posição da página: sem 2º conhecido, sem vice); nunca o da classificação
        # calculada com os poucos jogos que a página traz (ZAM1-001)
        r2 = next((r for r in final if r["pos"] == 2), None)
        vice = r2["clube"] if r2 and d["campeao"] and not str(r2["fonte"]).startswith("calculada com os jogos") else ""
        if e.cancelada:
            formato_ = "temporada não terminada" + (f" ({e.incompleta})" if e.incompleta else "")
        elif e.sem_jogos:
            formato_ = ("sem jogos (só a tabela final)" if e.tabelas or e.hist else "sem jogos (só a classificação incompleta)"
                        if e.parcial else "sem jogos (só o campeão)" if not vice else "sem jogos (só o campeão e o vice)")
        else:
            formato_ = e.incompleta or formato(ordem_f, L["fases"], e.temporada)
        d["formato"] = formato_
        pv, pe, pd = e.pontos
        sistema = f"pontos {pv}-{pe}-{pd} (vitória, empate, derrota)" if pd or pe != 1 else ""
        obs_ed = "; ".join(x for x in (e.cancelada, e.obs, sistema) if x)
        n_clubes = NUM_CLUBES[e.temporada] if e.temporada in NUM_CLUBES else len(final) or len(d["clubes"])   # (ZAM1-023)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes, e.pontos_vitoria,
                             # empate e derrota só quando não são 1 e 0 (vazias valem 1 e 0)
                             *(e.pontos[1:] if e.pontos[1:] != (1, 0) else ("", "")),
                             formato_, d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["ogol"] if e.ogol is not None or og["ligado"] else [])
                                       + (["Wikipédia"] if d["wiki"] else [])), obs_ed])
        n_tab = 0 if (e.sem_jogos or e.incompleta) else len(vistas)
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 (f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, ('-', ''))[0]})"
                                  if d["campeao"] else "sem campeão: " + (e.cancelada or "-")) +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in sorted(u for u in usados if u):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        partes += [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}" for n, a, b in EPOCAS.get(c, [])]
        L["clubes"].append([c, prov or None, cid or None, "ZAM", "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate", "pontos_derrota",
                         "formato", "campeao", "vice",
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
    p, e = d["p"], d["e"]
    if e.sem_jogos or e.incompleta:
        return len(p["jogos"])
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and \
                {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            # (o jogo interrompido e não completado fica no pacote, sem valer na tabela)
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] != tb["t"].fase or
                                                                 j["esp"] in ("abd", "anulado", "n/p"))
    return len(p["jogos"])


def formato(ordem_f: list[str], linhas_fases: list[list], temporada: str) -> str:
    desc = []
    for r in linhas_fases:
        if r[0] != temporada:
            continue
        t = {"liga": "pontos corridos", "grupos": f"{r[4]} grupos", "mata_mata": "mata-mata"}[r[3]]
        if r[2].startswith("Desempate"):
            t = "desempate"
        elif r[2] == "Jogos de classificação":
            t = "jogos de classificação"
        elif r[2] in ("Fase final", "Grupo do rebaixamento"):
            t = "grupos do título e do rebaixamento" if r[2] == "Grupo do rebaixamento" else "fase final"
        if not desc or desc[-1] != t:
            desc.append(t)
    if "grupos do título e do rebaixamento" in desc and "fase final" in desc:
        desc.remove("fase final")
    return "mata-mata" if desc and all(x == "mata-mata" for x in desc) else " + ".join(desc)


def candidatos(d: dict) -> list[str]:
    """Jogo entre dois clubes que não fecham cujo placar, trocado, faz os dois fecharem com a tabela publicada (a correção
    não é aplicada: fica no relatório como o provável jogo da diferença)."""
    # (fora os clubes em que a tabela da Wikipédia confirma os jogos: ali o erro é da tabela)
    divs = {c: (pub, calc) for _, c, pub, calc in d["difs"] if d["wiki"].get(c) != calc}
    res = lambda x, y: (x > y) - (x < y)
    saida = []
    cs = list(divs)
    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            da = [x - y for x, y in zip(*divs[a])]
            db = [x - y for x, y in zip(*divs[b])]
            if da[0] or db[0]:
                continue
            for j in d["p"]["jogos"]:
                if {j["m"], j["v"]} != {a, b} or j["gm"] is None:
                    continue
                dm, dv = (da, db) if j["m"] == a else (db, da)
                ngm, ngv = j["gm"] + dm[4], j["gv"] + dv[4]
                if dm[4] != dv[5] or dv[4] != dm[5] or ngm < 0 or ngv < 0 or (ngm, ngv) == (j["gm"], j["gv"]):
                    continue
                novo, velho = res(ngm, ngv), res(j["gm"], j["gv"])
                if dm[1] == (novo == 1) - (velho == 1) and dm[2] == (novo == 0) - (velho == 0):
                    x = j["j"]
                    saida.append(f"provável jogo da diferença: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({x.data if x else 's/d'}, "
                                 f"{x.texto if x else 'extra'}); com {ngm}-{ngv} as linhas dos dois clubes fechariam com a tabela. "
                                 "Não corrigido: só a tabela indica o placar")
    return saida


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o que a tabela da Wikipédia diz."""
    saida = []
    for fonte_l, clube_, pub, calc in d["difs"]:
        w = d["wiki"].get(clube_)
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        if w == calc:
            txt += " — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)"
        elif w == pub:
            txt += " — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos"
        elif w:
            txt += f" — a Wikipédia traz {w}"
        elif pub[0] != calc[0]:
            txt += f" — {'faltam' if calc[0] < pub[0] else 'sobram'} {abs(pub[0] - calc[0])} jogo(s) do clube na fonte dos jogos"
        else:
            txt += " — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)"
        saida.append(txt)
    return saida + candidatos(d)


def relatorio(eds: list[dict]) -> None:
    linhas = ["# Campeonato Zambiano (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/zam-1/importar.py`. Pacote em `data/coleta/zam-1/pacote/`.", "",
              f"**Edições:** {len(eds)}, de 1962 a 2025/26, como a lista de campeões da RSSSF (`zambchamp.html`): ano "
              "civil até 2019, duas metades de 2019/20 em diante (o \"2020\" da lista é a 2019/20). Pesquisa de "
              "16/12/2026, aprovada pelo Guilherme em 16/12.", "",
              "**Fora do pacote:** a liga da Rodésia e Niassalândia de 1961 (interrompida), os campeonatos das federações "
              "regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.", "",
              "**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada, fora 1992 e 1996: poucos jogos ou "
              "só a tabela até 1998, a temporada inteira de 1999 em diante e em 1972); Wikipédia em inglês (lista de "
              "campeões por clube, 2ª fonte). O ogol não tem a liga.", "",
              "**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/zam-1/clubes_zam.py`.", "",
              "**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de "
              "grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido "
              "(\"bt\", \"lt\") entra sem placar; empate sem placar (\"drw\", \"tie\") entra sem placar, com o resultado "
              "especial \"emp\" (a conferência conta o empate, sem gols).", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['final']) or len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | "
                      f"{d['campeao'] or '—'} | {d.get('formato', '')} |")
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
        fontes = []
        if e.ogol is not None:
            fontes.append(f"ogol: base dos jogos ({sum(1 for j in d['p']['jogos'] if j['j'] and j['j'].texto.startswith('ogol:'))} jogos)")
        elif og.get("ligado"):
            fontes.append(f"ogol: {len(og['ligado'])} jogos casados (edição {og['edicao']} do ogol, {og.get('n', 0)} jogos)")
        extras = [f"jogo acrescentado à mão — {j['m']} {j['gm']}-{j['gv']} {j['v']}: {j['extra'].get('obs') or j['extra']['fonte_id']}"
                  for j in d["p"]["jogos"] if j.get("extra")]
        itens = EXPLICACOES.get(e.temporada, []) + [x for x in (e.cancelada, e.incompleta, e.obs) if x] + fontes + extras + \
            diagnostico(d) + d["log"] + especiais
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
    WIKI.update(wiki_tabelas.campeoes())   # temporada -> (campeão, vice)
    TOPS.update(wiki_tabelas.artilheiros())
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:10s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
