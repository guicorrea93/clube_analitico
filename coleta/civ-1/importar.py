"""Junta as fontes do campeonato nacional da Costa do Marfim e grava o pacote em data/coleta/civ-1/pacote/ e o relatório
em docs/coleta/civ-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): o campeão na lista ivochamp.html (de 1960 a 1996 é quase tudo o que há; o vice só em 1976); a
  tabela de alguns anos (1981, 1991, 1994, 1995, 2011, 2012); jogos, rodadas, datas e autores dos gols de 1997 em
  diante. As tabelas publicadas são a conferência.
- Wikipédia em inglês: a lista de campeões (2ª fonte) e a tabela final das temporadas que têm artigo (terceira fonte).
  O ogol não tem a liga.

Uso: python coleta/civ-1/importar.py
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
from clubes_civ import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import EXPLICACOES  # noqa: E402
from ler_rsssf import campeoes, parcial  # noqa: E402
from ler_rsssf import linhas as linhas_pag  # noqa: E402
from rsssf_africa import chave, reposiciona_pelos_pontos, sem_marca, so_vencedor  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
# (o desempate do 2º lugar de 2000 vem depois da fase final, entre dois clubes dela: mesmo nível, ordem da página, CIV1-001)
NIVEL_FASE = {"": 0, "Eliminatórias": 1, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 2,
              "Desempate do 6º lugar": 0, "Desempate do 9º lugar": 0, "Fase final": 2, "Mata-mata final": 3,
              "Quartas de final": 4, "Semifinal": 5, "Jogos de classificação": 0, "Jogos de classificação": 0, "Jogos de classificação": 0, "Final": 6, "Desempate do título": 6}
# título que não vem da lista da RSSSF: a fonte
FONTE_TITULO: dict[str, str] = {}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}

# classificação montada com mais de uma tabela publicada, na ordem ("página:linha"); os clubes que faltam vêm depois, pela
# posição no grupo e pelos pontos. 1ª fase em grupos + fase final: a fase final dá as primeiras posições
TABELAS_CLASS: dict[str, list[str]] = {}
# tabelas que fecham a classificação, depois dos clubes que só jogaram a 1ª fase
TABELAS_FIM: dict[str, list[str]] = {"2011": ["ivo2011:71"], "2012": ["ivo2012:70"]}   # grupo do rebaixamento (11º a 14º)
# ordem final decidida fora das tabelas: a lista inteira, ou só o topo (os outros clubes vêm depois, na ordem calculada)
ORDEM_FINAL: dict[str, list[str]] = {
    # 2000: Africa e Sabé empatados em 16 pontos na fase final; o desempate do 2º lugar (Africa 2-2 Sabé, 3-0 nos pênaltis,
    # 28/11) dá o 2º ao Africa ("Sabé and Africa are to play off for second place"; a vaga na Copa da CAF foi dele,
    # Wikipédia fr). Os números ficam os da fase final; o desempate fica fora da tabela (plano 2.2). CIV1-001
    "2000": ["ASEC Mimosas", "Africa Sports", "Sabé Sports"],
    # 2023/24: com o SOL 3-0 ASI da última rodada (Soccerway e tabelas da Wikipédia; a RSSSF dá 2-0), o SOL (32-31) passa o
    # CO Korhogo (31-31), os dois com 40 pontos (CIV1-008)
    "2023/24": ["FC San-Pédro", "Stade d'Abidjan", "Racing Club d'Abidjan", "ASEC Mimosas", "Stella Club d'Adjamé", "Zoman FC",
                "AFAD Djékanou", "SOA", "SOL FC", "CO Korhogo"],
}
# rebaixamento que a tabela não diz (ou diz errado); "" tira a marca
SITUACAO_FIXA: dict[str, dict[str, str]] = {
    # as tabelas dos grupos da 1ª fase só têm pontos e saldo (não entram como tabela): "7. Daloa 13 -3 Relegated"; o "Bassam"
    # é o JS Bassam (D-76)
    "1997": {c: "rebaixado" for c in ("Réveil Club de Daloa", "AS Oumé", "JS Bassam", "Lazer")},
    # "[relegated]" nas listas dos grupos (só a ordem e os pontos)
    "1999": {c: "rebaixado" for c in ("AS Indenié", "SC Gagnoa", "Réveil Club de Daloa", "Issia Wazi", "AS Oumé",
                                      "Rio Sports d'Anyama")},
    # 2001: "Relegated" na página, mas ninguém caiu: a liga passou de 12 para 16 clubes em 2002 (Wikipédia fr 2001:
    # "Relégués en 2e division: Aucun (passage de 12 à 16 clubs)"; os dois estão na tabela de 2002, ivo02). CIV1-002
    "2001": {"Toumodi FC": "", "Réveil Club de Daloa": ""},
}
# observação da linha da classificação (no lugar da automática)
OBS_CLASS: dict[str, dict[str, str]] = {
    "1976": {"Alliance Bouaké": "nome na época: Gonfreville Alliance de Bouaké (lista de campeões da RSSSF; D-77 a)"},
    "2000": {"Africa Sports": "2º pelo desempate do 2º lugar com o Sabé (2-2, 3-0 nos pênaltis, 28/11); os dois com 16 pontos "
                              "na fase final",
             "Sabé Sports": "3º: perdeu o desempate do 2º lugar para o Africa Sports (2-2, 0-3 nos pênaltis, 28/11)"},
    "2001": {c: "rebaixado em campo; ficou com o aumento da liga para 16 clubes em 2002" for c in ("Toumodi FC",
                                                                                                  "Réveil Club de Daloa")},
    "2004": {"Africa Sports": "-6 pts por decisão da FIFA (salário não pago do ex-técnico suíço Christian Zermatten)"},
}
# edição com tão poucos jogos que a classificação calculada não diz nada: só o campeão da lista
SO_CAMPEAO: dict[str, str] = {"1987/88": "a página só traz as rodadas 2 e 16 (de 30), sem tabela: a classificação fica só "
                                         "com o campeão da lista; os outros 15 clubes que jogaram ficam na lista \"jogaram "
                                         "nesta edição\" (D-38)"}
# edição sem jogos nem tabela, só com os participantes (CIV1-020): (página, [(início, fim) da fase final], [(início, fim) de
# cada grupo da 1ª fase]); a classificação é parcial e sem números: 1º o campeão, depois os da fase final e depois os
# eliminados na 1ª fase, em ordem alfabética (a ordem não é conhecida: sem vice, D-37)
PARTICIPANTES: dict[str, tuple[str, list[tuple[int, int]], list[tuple[int, int]]]] = {
    "1993": ("ivo93", [(40, 41), (44, 51)], [(15, 23), (28, 36)])}
# 1ª fase em grupos com só a lista da página (posição e pontos, às vezes o saldo): os eliminados entram com a ordem e os
# pontos publicados (classificação parcial, sem os números calculados com os jogos, que a página diz incompletos); CIV1-004.
# (página, início, fim) do trecho das listas
GRUPOS_PARCIAIS: dict[str, tuple[str, int, int]] = {"1997": ("ivo97", 13, 40), "1999": ("ivo99", 12, 50)}
# jogos que faltam na página (a edição tem os outros): formato e esperados (CIV1-005)
JOGOS_FALTAM: dict[str, tuple[int, str]] = {"1999": (9, "jogos incompletos (faltam 9 jogos da 1ª fase)")}
# local escrito na nota do jogo (1998: a "Super Division" foi jogada em sedes: "[played in San Pedro]", "[Champroux]",
# "[Abidjan, Stade Houphouët-Boigny]"): regex da nota -> (estádio, cidade); CIV1-022
LOCAIS: dict[str, list[tuple[str, str | None, str]]] = {"1998": [
    (r"(?:played at )?(?:Stade )?Champroux(?:, Abidjan)?", "Stade Champroux", "Abidjan"),
    (r"(?:played in )?San Pedro", None, "San-Pédro"),
    (r"(?:played in )?Bouake", None, "Bouaké"),
    (r"(?:played in )?Daloa", None, "Daloa"),
    (r"Abidjan, Stade Houphou[eë]t-Boigny", "Stade Félix Houphouët-Boigny", "Abidjan")]}
# cidade do clube na época, quando não é a do cadastro (a tabela de 1998 dá "SOA (Abidjan)"): para o "campo neutro"
CIDADE_EPOCA: dict[str, dict[str, str]] = {"1998": {"SOA": "Abidjan"}}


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
    if e.temporada in PARTICIPANTES:
        return participantes_class(e, campeao, log)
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
    # eliminados na 1ª fase com só a lista dos grupos (posição e pontos): a ordem e os pontos da página (CIV1-004)
    if e.temporada in GRUPOS_PARCIAIS:
        for r in grupos_parciais(e, log):
            if r["clube"] not in vistos:
                vistos.add(r["clube"])
                linhas.append(r)
    # clubes que faltam: das outras tabelas (grupos), pela fase alcançada e, na mesma fase, pelos pontos, saldo e gols pró
    # (D-02; antes ia pela posição no grupo, CIV1-019)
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
            r = {"clube": c, **vazio, "fonte": "lista de campeões da RSSSF (ivochamp.html)"}
        else:
            linhas.remove(r)
        linhas.insert(min(pos, len(linhas)), r)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


def parcial_class(e: Edicao, campeao: str | None, vice: str | None, log: list[str]) -> list[dict]:
    """Classificação incompleta da página (ler_rsssf.parcial): a ordem da página, com o que ela traz."""
    linhas = []
    for r in parcial(e):
        c = clube(r["nome"], e.ano_inicio, r.get("cidade"))
        if not c:
            log.append(f"clube da classificação incompleta não reconhecido: {r['nome']}")
            continue
        tem = r["v"] is not None and r["pts"] is not None
        linhas.append({"clube": c, "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                       "pts": r["pts"], "ajuste": (r["pts"] - pontos_de(e, r["v"], r["e"], r["d"])) if tem else None,
                       "obs": r.get("obs", ""), "fonte": f"RSSSF ({e.parcial[0]}, classificação incompleta)"})
    return podio(linhas, campeao, vice, log)


def grupos_parciais(e: Edicao, log: list[str]) -> list[dict]:
    """Os clubes das listas dos grupos da 1ª fase (GRUPOS_PARCIAIS: " 4. San Pedro  16  + 3", " 5.RFC Daoukro (Daoukro)  26
    [*18]", " 4.SOA (Abidjan)"), sem números de jogos: a posição, os pontos (quando a página dá) e a observação. A ordem: com
    os pontos de todos, pelos pontos e pelo saldo (D-02); sem eles (1999: o grupo B só tem a ordem), pela posição no grupo,
    o grupo A antes do B."""
    pagina, ini, fim = GRUPOS_PARCIAIS[e.temporada]
    ls = linhas_pag(pagina)
    grupo, saida = "", []
    for i in range(ini, fim):
        l = ls[i]
        if (mg := re.match(r"^\s*Group ([A-Z])\s*$", l)):
            grupo = mg.group(1)
            continue
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m or not grupo:
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "").strip()
        c = clube(nome, e.ano_inicio)
        if not c:
            log.append(f"clube da lista do grupo {grupo} não reconhecido: {nome}")
            continue
        mp = re.match(r"(\d+)\b", resto)
        sem_col = re.sub(r"\[[^\]]*\]", "", resto)
        gd = re.search(r"([+-])\s*(\d+)", sem_col)
        saldo = (int(gd.group(2)) * (1 if gd.group(1) == "+" else -1)) if gd else None
        desistiu = bool(re.search(r"\bwithdrew\b", resto, re.I))
        nota = f"1ª fase, grupo {grupo} ({m.group(1)}º): " + (
            "desistiu (\"withdrew\")" if desistiu else
            f"só a posição, os pontos e o saldo ({saldo:+d}) na página" if mp and saldo is not None else
            "só a posição e os pontos na página (faltam resultados que mudam os pontos)" if mp else
            "só a posição na página (faltam resultados demais para a tabela)")
        saida.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                      "pts": int(mp.group(1)) if mp else None, "ajuste": None, "obs": resto, "nota": nota,
                      "fonte": f"RSSSF ({pagina}, linha {i}; lista do grupo {grupo}, classificação parcial)",
                      "_pos": int(m.group(1)), "_grupo": grupo, "_saldo": saldo if saldo is not None else 0,
                      "_desistiu": desistiu})
    todos_pts = all(r["pts"] is not None for r in saida if not r["_desistiu"])
    if todos_pts:
        saida.sort(key=lambda r: (r["_desistiu"], -(r["pts"] or 0), -r["_saldo"], r["clube"]))
    else:
        saida.sort(key=lambda r: (r["_desistiu"], r["_pos"], r["_grupo"]))
    return saida


def participantes_class(e: Edicao, campeao: str | None, log: list[str]) -> list[dict]:
    """Classificação parcial, sem números, da lista de participantes (PARTICIPANTES): o campeão, os outros da fase final e
    os eliminados na 1ª fase, em ordem alfabética dentro de cada bloco (a página não dá a ordem)."""
    pagina, finais, grupos = PARTICIPANTES[e.temporada]
    ls = linhas_pag(pagina)
    nomes = lambda trechos: [re.sub(r"^\s*\d+\.\s*|\s*\(Champion\)\s*$", "", ls[i]).strip() for a, b in trechos
                             for i in range(a, b) if ls[i].strip()]
    vazio = {"j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None, "ajuste": None, "obs": ""}
    def resolve(ns: list[str]) -> list[str]:
        saida = []
        for n in ns:
            c = clube(n, e.ano_inicio)
            if not c:
                raise SystemExit(f"{e.temporada}: participante não reconhecido: {n!r} (falta regra no clubes_civ.py)")
            saida.append(c)
        return saida
    final = resolve(nomes(finais))
    primeira = [c for c in resolve(nomes(grupos)) if c not in final]
    linhas = [{"clube": campeao, **vazio, "fonte": "lista de campeões da RSSSF (ivochamp.html)"}] if campeao else []
    for c in sorted((c for c in final if c != campeao), key=chave):
        linhas.append({"clube": c, **vazio, "fonte": f"RSSSF ({pagina}, participantes da fase final)",
                       "nota": "fase final (ordem desconhecida: a página só dá os participantes)"})
    for c in sorted(primeira, key=chave):
        linhas.append({"clube": c, **vazio, "fonte": f"RSSSF ({pagina}, participantes da 1ª fase)",
                       "nota": "eliminado na 1ª fase (ordem desconhecida: a página só dá os participantes)"})
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


def linha_da_pagina(x) -> str:
    """A linha da página do jogo lido ("ivo97:52"); vazio para os jogos de outra fonte."""
    pg, _, n = x.texto.partition(":")
    return linhas_pag(pg)[int(n)] if n.isdigit() and not pg.startswith(("ogol", "soccerway")) else ""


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
        "slug": SLUG, "nome": "Campeonato Marfinense", "nome_curto": "Marfinense", "tipo": "liga", "nivel": 1,
        "pais": "CIV", "pais_nome": "Costa do Marfim", "regiao": None, "confederacao": "CAF", "rotulo_painel": "Marfinense",
        "menu_painel": "Costa do Marfim · 1ª divisão", "do_painel": "do Campeonato Marfinense",
        "o_painel": "o Campeonato Marfinense",
        "observacao": "Campeonato nacional da Costa do Marfim de 1960 a 2025/26, como a lista de campeões da RSSSF "
                      "(Championnat National; Ligue 1 desde 2008): ano civil até 2012, duas metades de 2012/13 em "
                      "diante. Sem a era colonial (1956 e 1958)."},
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
                pref = "ogol" if x.texto.startswith("ogol:") else "soccerway" if x.texto.startswith("soccerway:") else "rsssf"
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
                    # "A bt B" e "A w-l B [+3 GD]" (jogo disputado, a tabela conta o saldo): a página diz só quem venceu;
                    # W.O. é só o "w/o" e o "awarded" (CIV1-014)
                    if x and (so_vencedor(x.nota) or (re.search(r"\s(w-l|l-w)\s", linha_da_pagina(x)) and
                                                      not re.search(r"award|w/o|forfeit|walk ?over", x.nota, re.I))):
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
            # local escrito na nota (LOCAIS): vai para o estádio e a cidade; "campo neutro" quando não é a cidade do mandante
            est_nota = cid_nota = None
            nota = sem_marca(x.nota) if x else ""
            if x and nota and j["fase"] == "Fase final":
                for rx, est_, cid_ in LOCAIS.get(e.temporada, []):
                    if (ml := re.match(rf"^\[?{rx}[\])]?(.*)$", nota)):
                        est_nota, cid_nota = est_, cid_
                        resto_ = ml.group(1).strip(" ];")   # (sem o "; " que sobra antes do "data entre ...", RC5-229)
                        nota = "; ".join(o for o in (
                            "campo neutro" if CIDADE_EPOCA.get(e.temporada, {}).get(j["m"], CLUBES.get(j["m"], ("", ""))[0]) != cid_
                            else "",
                            re.sub(r"^\(also reported (\d+-\d+)\)$", r"também noticiado \1", resto_)) if o)
                        break
            if nota:
                obs.append(nota)
            if ex and ex.get("obs"):
                obs.append(ex["obs"])
            if j.get("obs"):   # observação da correção (explicacoes.CORRIGE)
                obs.append(j["obs"])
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
            if est_nota or cid_nota:
                estadio = est_nota
            publico = autores.publico(texto_autores) if texto_autores else None   # "att: 50,000"
            rodada, data = (x.rodada, None if x.data_iv and x.data == x.data_iv else x.data) if x else (ex.get("rodada"), ex.get("data"))   # (D-228: intervalo da página, sem data)
            base = (x.texto.split(":", 1)[0] if x.texto.startswith(("ogol:", "soccerway:")) else "rsssf") if x else \
                ex.get("base", "rsssf")
            fonte_id = (x.texto if base != "rsssf" else f"rsssf:{x.texto}") if x else ex["fonte_id"]
            go = og["ligado"].get(idx[id(j)])
            if go and base != "ogol":
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" and (not x or x.aceita_data(go["data"])) else None)  # (D-228)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, None, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cid_nota, publico,
                                  {"ogol": "ogol", "soccerway": "Soccerway"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else autores.sem_nota(texto_autores),
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            usados.add(r["clube"])
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"],
                                             SITUACAO_FIXA.get(e.temporada, {}).get(r["clube"],
                                                 situacao(r, d["campeao"], r["pos"], bool(e.cancelada) or
                                                          e.temporada in PARTICIPANTES)),
                                             FONTE_TITULO.get(e.temporada, r["fonte"]) if r["pos"] == 1 else r["fonte"],
                                             OBS_CLASS.get(e.temporada, {}).get(r["clube"]) or r.get("anulado") or r.get("nota")
                                             or ("punição/bônus de pontos (tabela publicada)" if r["ajuste"] else "")])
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
        # artilheiros: lista da Wikipédia; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng, *fonte in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or clube(re.sub(r"^(El|Al)[- ]", "", ctxt), e.ano_inicio)
                                         or ctxt, ng, fonte[0] if fonte else "Wikipédia (en)"])
        elif gols_ed and autor_ed >= 0.95 * gols_ed:
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] and e.temporada not in PARTICIPANTES else ""
        if e.cancelada:
            formato_ = "temporada não terminada" + (f" ({e.incompleta})" if e.incompleta else "")
        elif e.temporada in PARTICIPANTES:
            formato_ = "sem jogos (só os participantes e o campeão)"
        elif e.temporada in JOGOS_FALTAM:
            formato_ = JOGOS_FALTAM[e.temporada][1]
        elif e.sem_jogos:
            formato_ = ("sem jogos (só a tabela final)" if e.tabelas or e.hist else "sem jogos (só a classificação incompleta)"
                        if e.parcial else "sem jogos (só o campeão)" if not vice else "sem jogos (só o campeão e o vice)")
        else:
            formato_ = e.incompleta or formato(ordem_f, L["fases"], e.temporada)
        d["formato"] = formato_
        pv, pe, pd = e.pontos
        sistema = f"pontos {pv}-{pe}-{pd} (vitória, empate, derrota)" if pd or pe != 1 else ""
        obs_ed = "; ".join(x for x in (e.cancelada, e.obs, sistema) if x)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(final) or len(d["clubes"]), e.pontos_vitoria,
                             # empate e derrota só quando não são 1 e 0 (vazias valem 1 e 0)
                             *(e.pontos[1:] if e.pontos[1:] != (1, 0) else ("", "")),
                             formato_, d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.temporada in PARTICIPANTES else []) +
                                       (["ogol"] if e.ogol is not None or og["ligado"] else []) +
                                       (["Soccerway"] if e.soccerway else [])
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
        L["clubes"].append([c, prov or None, cid or None, "CIV", "|".join(partes)])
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
    if e.temporada in JOGOS_FALTAM:   # (sem tabela de todos os clubes: os lidos e os que faltam)
        return len(p["jogos"]) + JOGOS_FALTAM[e.temporada][0]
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
    linhas = ["# Campeonato Marfinense (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/civ-1/importar.py`. Pacote em `data/coleta/civ-1/pacote/`.", "",
              f"**Edições:** {len(eds)}, de 1960 a 2025/26, como a lista de campeões da RSSSF (`ivochamp.html`, "
              "\"since independence\"): ano civil até 2012 (com três páginas de duas metades: 1963/64, 1986/87 e "
              "1987/88) e duas metades de 2012/13 em diante. Pesquisa de 09/12/2026, aprovada pelo Guilherme em 15/12.", "",
              "**Fora do pacote:** a era colonial (1956 e 1958, \"before independence\"), 2026/27 (em andamento), a "
              "copa, a supercopa e as divisões de baixo.", "",
              "**Fontes:** RSSSF (lista de campeões, com o vice só em 1976; páginas por ano: a final de 1963/64 e de "
              "1984, a tabela de alguns anos, os jogos de 1997 em diante); Wikipédia em inglês (lista de campeões e "
              "tabela das temporadas que têm artigo). O ogol e a ESPN não têm a liga.", "",
              "**Clubes:** o nome mais usado no país, com a sigla (\"ASEC Mimosas\", \"Africa Sports\", \"Stade "
              "d'Abidjan\", \"SOA\"); o nome da cidade sozinho é o clube dela na 1ª divisão do ano. Regras em "
              "`coleta/civ-1/clubes_civ.py`.", "",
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
        if e.soccerway:
            fontes.append(f"Soccerway: base dos jogos ({sum(1 for j in d['p']['jogos'] if j['j'] and j['j'].texto.startswith('soccerway:'))}"
                          " jogos do feed da página de resultados, coleta/civ-1/soccerway.py; decisão D-78)")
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
