"""Junta as fontes do campeonato nacional da Guiné e grava o pacote em data/coleta/gui-1/pacote/ e o relatório em
docs/coleta/gui-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): o campeão na lista guineachamp.html (sem vice); a página de cada temporada: jogos, rodadas, datas
  e autores dos gols onde há, e as tabelas, que são a conferência.
- Wikipédia em inglês: a lista de campeões por clube (2ª fonte). O ogol não tem a liga.

Uso: python coleta/gui-1/importar.py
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
from clubes_gui import CLUBES, OBS_CLUBE, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CONSERTA_TEXTO, EXPLICACOES  # noqa: E402
from edicoes import SEM_SISTEMA  # noqa: E402
from ler_rsssf import AJUSTE_FAIXA, campeoes, parcial, parcial_trecho  # noqa: E402
from rsssf_africa import chave, reposiciona_pelos_pontos, sem_marca, so_vencedor  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Eliminatórias": 1, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1,
              "Desempate do 6º lugar": 0, "Desempate do 9º lugar": 0, "Fase final": 2, "Hexagonal final": 3, "Mata-mata final": 3,
              "Quartas de final": 4, "Semifinal": 5, "Jogos de classificação": 0, "Jogos de classificação": 0, "Jogos de classificação": 0, "Final": 6, "Desempate do título": 6}
# título que não vem da lista da RSSSF: a fonte
FONTE_TITULO: dict[str, str] = {}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}

# classificação montada com mais de uma tabela publicada, na ordem ("página:linha"); os clubes que faltam vêm depois, pela
# posição no grupo e pelos pontos. 1ª fase em grupos + fase final: a fase final dá as primeiras posições
TABELAS_CLASS: dict[str, list[str]] = {}
# tabelas que fecham a classificação, depois dos clubes que só jogaram a 1ª fase
TABELAS_FIM: dict[str, list[str]] = {}
# ordem final decidida fora das tabelas: a lista inteira, ou só o topo (os outros clubes vêm depois, na ordem calculada)
ORDEM_FINAL: dict[str, list[str]] = {}
# rebaixamento que a tabela não diz (ou diz errado)
SITUACAO_FIXA: dict[str, dict[str, str]] = {
    # "13.UC Kankan 27 (-12) relegated", "14.Milo FC 24 (-13) relegated" (classificação incompleta, em minúscula)
    "2008/09": {c: "rebaixado" for c in ("UC Kankan", "Milo FC de Kankan")},
    # (GUI1-001) guinea05 l.241-244: "Relegated: Association Sportive des Mineurs [Sangarédi] / Gangan Football Club
    # [Kindia] / Club Industriel de Kamsar / Etoile de Guinée [Conakry]"
    "2004/05": {c: "rebaixado" for c in ("ASM Sangarédi", "Gangan FC", "CI Kamsar", "Etoile de Guinée")},
    # (GUI1-001) guinea08 l.210: "Relegated: Club Olympique de Kankande and AS du Kaloum Star." (o Kaloum, excluído na 1ª
    # rodada, fica fora da tabela, com a marca: D-38)
    "2008": {c: "rebaixado" for c in ("CO Kakandé", "AS Kaloum Star")},
    # (GUI1-001) guinea2016 l.308-313: "Relegation Playoff ... Ashanti GB 2-0 Flamme Olympique / NB: Flamme Olympique
    # relegated"
    "2015/16": {"Flamme Olympique": "rebaixado"},
}
# eliminados na 1ª fase de uma edição com classificação incompleta (D-74 A: a fase final em cima, depois os eliminados
# pela tabela da 1ª fase): temporada -> (página, linha inicial, linha final, o que é a tabela)
PARCIAL_FIM: dict[str, tuple[str, int, int, str]] = {
    "2004/05": ("guinea05", 181, 206, "tabelas da 1ª fase depois da rodada 16"),   # (GUI1-001)
}
# rebaixado pela página que a classificação incompleta não traz: temporada -> [(clube, posição, nota)] (GUI1-001)
REBAIXADO_SEM_LINHA: dict[str, list[tuple[str, int, str]]] = {
    # 14 clubes, o AS Kaloum Star excluído na 1ª rodada: o CO Kakandé é o último dos 13 na tabela de 3 de junho (guinea08
    # l.183, "13. CO Kankande 9"; a de 17 de junho põe o ASM Sangarédi em 13º, sem o resto) e o rebaixado pela tabela; o
    # Kaloum, excluído, fica em 14º
    "2008": [("CO Kakandé", 13, "rebaixado pela página (\"Relegated: Club Olympique de Kankande and AS du Kaloum Star\"); "
                                "o último na tabela de 3 de junho (13º, 9 pontos)"),
             ("AS Kaloum Star", 14, "rebaixado pela página; excluído na 1ª rodada, fica no fim")],
}
# vice que a lista de campeões não dá (D-115 A e GUI1-003): temporada -> (clube, fonte)
VICE: dict[str, tuple[str, str]] = {
    "2001": ("Satellite FC", "perdedor da final (RSSSF, guinea01, linha 61: Horoya 3-1 Satellite FC; a página "
                                        "de 2004/05: \"runners-up in 2001\")"),
    "2002": ("AS Kaloum Star", "perdedor da final (RSSSF, guinea02, linha 70: Satellite FC 3-2 AS Kaloum Star)"),
    "1980": ("Gbessia FC", "perdedor da final (lista de campeões da RSSSF, guineachamp.html: \"AS Kaloum Star 1-0 Gbessia FC\"; "
                           "D-115 A)"),
    "1982": ("Kakimbo FC", "perdedor da final (lista de campeões da RSSSF, guineachamp.html: \"AS Kaloum Star 2-1 Kakimbo "
                           "FC\"; D-115 A)"),
    "1983": ("Horoya AC", "perdedor da final (lista de campeões da RSSSF, guineachamp.html: \"Hafia FC 1-1 3-3 1-0 Horoya "
                          "AC\"; D-115 A)"),
}
# número de clubes pela página onde a classificação não traz todos (GUI1-014): temporada -> número (a fonte ao lado)
NUM_CLUBES: dict[str, int] = {
    "1998": 12,      # guinea98: dois grupos de 6
    "1999/00": 14,   # guinea00: dois grupos de 7 ("Teams:")
    "2001": 14,      # guinea01: "two groups (each one with seven teams)"
    "2002": 14,      # guinea02: "two groups (each one with seven teams)"
    "2003": 16,      # guinea03: as tabelas da rodada 7, dois grupos de 8
}
# fase principal com grupos que é a primeira de outras que a página não traz (GUI1-012): "Primeira fase", não "Fase única"
PRIMEIRA_FASE = {"1999/00"}
# edição com tão poucos jogos que a classificação calculada não diz nada: só o campeão da lista
SO_CAMPEAO: dict[str, str] = {
    t: "poucos jogos e nenhuma tabela final: só o campeão da lista" for t in ("1998", "1999/00", "2001", "2002", "2003")}

def anulados(temporada: str) -> dict[str, str]:
    """Clubes excluídos com os resultados anulados na edição (explicacoes.ANULA_CLUBE: (clube, motivo) ou lista deles):
    {clube: motivo}."""
    import explicacoes
    v = getattr(explicacoes, "ANULA_CLUBE", {}).get(temporada)
    if not v:
        return {}
    return {v[0]: v[1]} if isinstance(v[0], str) else {q: m for q, m in v}


def nome_fase(f: str, fases: set[str], temporada: str = "") -> str:
    """Nome da fase principal (""): "Primeira fase" quando há outra fase depois (a repescagem do rebaixamento não conta:
    a liga segue sendo a fase única, 2015/16) ou quando é a primeira de fases que a página não traz (PRIMEIRA_FASE)."""
    if f:
        return f
    outras = {x for x in fases - {""} if not x.startswith("Desempate do rebaixamento")}
    return "Primeira fase" if outras or temporada in PRIMEIRA_FASE else "Fase única"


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
    if e.temporada in VICE:
        vice_txt = VICE[e.temporada][0]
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
    if e.temporada in VICE:   # o vice que a lista não dá: a fonte é a final (GUI1-003, D-115 A)
        for r in final:
            if r["clube"] == vice and r["fonte"].startswith("lista de campeões"):
                r["fonte"] = VICE[e.temporada][1]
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
        return parcial_class(e, campeao, vice, clubes, log)
    if e.temporada in SO_CAMPEAO:
        return podio([], campeao, vice, log)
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
    # (os eliminados na mesma fase pelos pontos da campanha toda, depois o saldo e os gols pró, D-02 A; GUI1-010: antes
    # ficavam pela posição no grupo, intercalados)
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
            r = {"clube": c, **vazio, "fonte": "lista de campeões da RSSSF (guineachamp.html)"}
        else:
            linhas.remove(r)
        linhas.insert(min(pos, len(linhas)), r)
    # posição: a ordem da lista; a da página quando ela pula (2007: "15.Soumba FC", depois do 2º; GUI1-002); sem posição
    # o clube que jogou e está fora da classificação (D-38)
    k = 0
    for r in linhas:
        if r.get("fora"):
            r["pos"] = None
            continue
        k = max(k + 1, r.get("pos_pagina") or 0)
        r["pos"] = k
    return linhas


def parcial_class(e: Edicao, campeao: str | None, vice: str | None, clubes: list[str], log: list[str]) -> list[dict]:
    """Classificação incompleta da página (ler_rsssf.parcial): a ordem e a posição da página, com o que ela traz (2007:
    1º, 2º, 15º e 16º, GUI1-002). Depois, os eliminados na 1ª fase (PARCIAL_FIM: pela tabela da 1ª fase, D-74 A) e, por
    fim, os clubes que jogaram e estão fora dela, sem posição (a lista "Jogaram nesta edição, fora da classificação
    final", D-38)."""
    linhas = []
    vistos: set[str] = set()

    def linha(r: dict, fonte: str, obs: str = "") -> dict | None:
        c = clube(r["nome"], e.ano_inicio, r.get("cidade"))
        if not c:
            log.append(f"clube da classificação incompleta não reconhecido: {r['nome']}")
            return None
        tem = r["v"] is not None and r["pts"] is not None
        return {"clube": c, "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                "pts": r["pts"], "ajuste": (r["pts"] - pontos_de(e, r["v"], r["e"], r["d"])) if tem else None,
                "obs": (r.get("obs", "") + " " + obs).strip(), "fonte": fonte}

    for r in parcial(e):
        x = linha(r, f"RSSSF ({e.parcial[0]}, classificação incompleta)")
        if x and x["clube"] not in vistos:
            x["pos_pagina"] = r["pos"]
            vistos.add(x["clube"])
            linhas.append(x)
    if e.temporada in PARCIAL_FIM:
        pg, ini, fim, rot = PARCIAL_FIM[e.temporada]
        elim = []
        for r in parcial_trecho(pg, ini, fim):
            x = linha(r, f"RSSSF ({pg}, {rot}, linhas {ini} a {fim - 1})")
            if x and x["clube"] not in vistos:
                vistos.add(x["clube"])
                elim.append((x["pts"] is None, -(x["pts"] or 0), r["pos"], r["grupo"], x))
                x["nota"] = (f"eliminado na 1ª fase ({r['pos']}º do grupo {r['grupo']}"
                             + ("" if x["pts"] is not None else "; sem pontos na página") + ")")
        # (D-02 A: os eliminados pelos pontos; os sem pontos na página, pela posição no grupo, o grupo A antes do B)
        linhas += [x for *_, x in sorted(elim, key=lambda t: t[:4])]
    anul = anulados(e.temporada)
    # rebaixado que a página não põe na classificação incompleta: no fim, na posição de REBAIXADO_SEM_LINHA, com a nota
    # (o banco não aceita linha sem posição; como a linha_sem_posicao da CONCACAF, D-38 e D-134)
    for c, pos, nota in REBAIXADO_SEM_LINHA.get(e.temporada, []):
        if c in vistos:
            continue
        vistos.add(c)
        linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                       "ajuste": None, "obs": "", "pos_pagina": pos,
                       "nota": f"posição desconhecida; {nota}" + (f"; {anul[c]}" if c in anul else ""),
                       "fonte": f"RSSSF ({e.parcial[0]}, rebaixado fora da classificação incompleta)"})
    # os outros clubes que jogaram: fora da classificação (o painel os lista embaixo, D-38; não vão para o csv, que não
    # aceita linha sem posição, mas contam no número de clubes)
    for c in sorted(set(clubes) - vistos - {None}):
        linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                       "ajuste": None, "obs": "", "anulado": anul.get(c, ""), "fora": True,
                       "fonte": "jogou na edição; a página não dá a posição (lista fora da classificação final, D-38)"})
    return podio(linhas, campeao, vice, log)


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
        "slug": SLUG, "nome": "Campeonato Guineense", "nome_curto": "Guineense", "tipo": "liga", "nivel": 1,
        "pais": "GUI", "pais_nome": "Guiné", "regiao": None, "confederacao": "CAF", "rotulo_painel": "Guineense",
        "menu_painel": "Guiné · 1ª divisão", "do_painel": "do Campeonato Guineense",
        "o_painel": "o Campeonato Guineense",
        "observacao": "Campeonato nacional da Guiné de 1965 a 2025/26, como a lista de campeões da RSSSF "
                      "(Championnat National, Ligue 1): 54 campeões e 1997 cancelado. Sem o campeonato de antes da "
                      "independência (1937 a 1957); 1973 a 1977 e 1999 não tiveram campeonato; 2004 não teve, e o Fello "
                      "Star, vencedor da copa, é o campeão pela federação."},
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
            L["fases"].append([e.temporada, k, nome_fase(f, fases, e.temporada), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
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
                        # vitória sem placar, não W.O. (GUI1-011, o CIV1-014): o código próprio "vit_m"/"vit_v", com o
                        # vencedor no código, como o da revisão de 23/12 (Oceania e Europa) que o painel já mostra
                        esp = "vit_m" if j["esp"] == "wo_m" else "vit_v"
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
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases, e.temporada), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, None, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, None,
                                  "ogol" if base == "ogol" else "RSSSF", fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else autores.sem_nota(texto_autores),
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            usados.add(r["clube"])
            if r.get("fora"):   # jogou e está fora da classificação: o painel lista embaixo (D-38), sem linha no csv
                continue
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"],
                                             SITUACAO_FIXA.get(e.temporada, {}).get(r["clube"],
                                                 situacao(r, d["campeao"], r["pos"], bool(e.cancelada))),
                                             FONTE_TITULO.get(e.temporada, r["fonte"]) if r["pos"] == 1 else r["fonte"],
                                             r.get("anulado") or r.get("nota") or
                                             ("punição/bônus de pontos (tabela publicada)" if r["ajuste"] else "")])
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases, e.temporada), tb["t"].grupo, r["pos"], r["nome"],
                                                r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                                                f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: lista da Wikipédia; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng, *fonte in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or clube(re.sub(r"^(El|Al)[- ]", "", ctxt), e.ano_inicio)
                                         or ctxt, ng, fonte[0] if fonte else "Wikipédia (en)"])
        elif gols_ed and autor_ed >= 0.95 * gols_ed and not e.incompleta:   # (1993/94: só o jogo do título)
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else ""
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
        if e.temporada in SEM_SISTEMA:   # 1993 a 1997: sem tabela, o sistema de pontos não tem fonte (GUI1-014)
            sistema = "sistema de pontos sem fonte (só o campeão, sem tabela)"
        obs_ed = "; ".join(x for x in (e.cancelada, e.obs, sistema) if x)
        # número de clubes: o da classificação; onde ela só tem o campeão e o vice, o da página (NUM_CLUBES) ou vazio
        # (GUI1-014; antes ficava 1)
        reais = [r for r in final if not str(r["fonte"]).startswith(("lista de campeões", "perdedor da final"))]
        n_clubes = NUM_CLUBES.get(e.temporada) or (len(final) if reais else None)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes,
                             "" if e.temporada in SEM_SISTEMA else e.pontos_vitoria,
                             # empate e derrota só quando não são 1 e 0 (vazias valem 1 e 0)
                             *(e.pontos[1:] if e.pontos[1:] != (1, 0) and e.temporada not in SEM_SISTEMA else ("", "")),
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
        L["clubes"].append([c, prov or None, cid or None, "GUI", "|".join(partes), OBS_CLUBE.get(c, "")])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte", "observacao"], L["clubes"])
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
    linhas = ["# Campeonato Guineense (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/gui-1/importar.py`. Pacote em `data/coleta/gui-1/pacote/`.", "",
              f"**Edições:** {len(eds)}, de 1965 a 2025/26, como a lista de campeões da RSSSF (`guineachamp.html`, "
              "\"since independence\"): 54 campeões e 1997 (cancelado, sem campeão). Temporadas como as páginas (o "
              "\"1988\" da lista é a 1987/88, o \"2005\" a 2004/05 e o \"2013\" a 2012/13). Pesquisa de 16/12/2026, "
              "aprovada pelo Guilherme em 16/12.", "",
              "**Decisões do Guilherme (16/12):** onde a Wikipédia en diverge (1965, 1969, 1970, 1973 a 1977, 1982), vale a "
              "RSSSF, com nota (como a D-44); 2004 entra sem jogos, com o Fello Star (vencedor da copa, campeão pela "
              "federação).", "",
              "**Fora do pacote:** o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973 a 1977 "
              "e 1999), a copa, a supercopa e as divisões de baixo.", "",
              "**Fontes:** RSSSF (lista de campeões, sem vice; página de 1968/69, 1987/88, 1992 e de cada temporada de 1998 "
              "em diante: até 2008 poucos jogos e tabelas incompletas, a temporada inteira de 2008/09 em diante); Wikipédia "
              "em inglês (lista de campeões, 2ª fonte). O ogol não tem a liga.", "",
              "**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/gui-1/clubes_gui.py`.", "",
              "**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de "
              "grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido "
              "(\"bt\", \"lt\") entra sem placar, com o resultado especial \"vit_m\"/\"vit_v\" (vitória sem placar, não "
              "W.O.); empate sem placar (\"drw\", \"tie\") entra sem placar, com o resultado "
              "especial \"emp\" (a conferência conta o empate, sem gols). \"[tba]\" e \"[Apr ??]\" sozinhos na linha são "
              "cabeçalho de data sem dia: os jogos de baixo ficam sem data (não são autores de gols, GUI1-007). Clubes que "
              "jogaram e estão fora de uma classificação incompleta ficam sem posição, na lista embaixo (D-38).", "",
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
                if j["esp"] in ("wo_m", "wo_v") and x.gm is None and so_vencedor(x.nota):   # (GUI1-011)
                    rot = "vitória sem placar (só o vencedor), do " + ("mandante" if j["esp"] == "wo_m" else "visitante")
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
        paginas = {t[0] for t in e.trechos}
        faixas = [f"texto da página corrigido — {pg}, linha {n}: {motivo}"
                  for (pg, n), (*_, motivo) in sorted(CONSERTA_TEXTO.items()) if pg in paginas]
        faixas += [f"ajustado — {pg}, linhas {a} a {b}: {motivo}" for pg, a, b, _c, motivo in AJUSTE_FAIXA if pg in paginas]
        itens = EXPLICACOES.get(e.temporada, []) + [x for x in (e.cancelada, e.incompleta, e.obs) if x] + fontes + extras + faixas + \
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
