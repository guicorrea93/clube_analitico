"""Junta as fontes do campeonato nacional do Níger e grava o pacote em data/coleta/nig-1/pacote/ e o relatório em
docs/coleta/nig-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): o campeão na lista nigerchamp.html (sem vice) e a página de cada temporada (niger88 ...
  niger2026): jogos, rodadas, datas e autores dos gols onde há, e as tabelas, que são a conferência. De 1966 a 1987 e em
  1990 não há página: só o campeão.
- ogol (Campeonato do Níger): data e placar de cada jogo de 2016/17 a 2022/23 (menos 2019/20), para conferir
  (outras_fontes).
- Wikipédia: a lista de campeões do artigo "Super Ligue (Niger)" (en; 2ª fonte do campeão; o "Palmarès" do artigo fr é
  conferido junto) e as tabelas dos artigos de temporada em inglês de 2015/16 a 2018/19 (3ª fonte da tabela).
- Pesquisa de pendências de fonte (25/12/2026), só no relatório e nas notas dos jogos (explicacoes.NOTA_JOGO): a
  FENIFOOT (2ª fonte de 2025/26: a tabela e os jogos) e a RFI (2ª fonte do topo de 2010/11 e o intervalo da 30ª rodada).

Uso: python coleta/nig-1/importar.py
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
from clubes_nig import CLUBES, PAIS, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import EXPLICACOES, NOTA_JOGO  # noqa: E402
from ler_rsssf import campeoes, parcial  # noqa: E402
from rsssf_africa import chave, reposiciona_pelos_pontos, sem_marca, so_vencedor  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Eliminatórias": 1, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1,
              "Desempate do 6º lugar": 0, "Desempate do 9º lugar": 0, "Fase final": 2, "Segunda fase": 2, "Terceira fase": 3, "Hexagonal final": 3, "Mata-mata final": 3,
              "Quartas de final": 4, "Semifinal": 5, "Jogos de classificação": 0, "Jogos de classificação": 0, "Jogos de classificação": 0, "Final": 6, "Desempate do título": 6}
# título que não vem da lista da RSSSF: a fonte
FONTE_TITULO: dict[str, str] = {}
WIKI: dict[str, str] = {}
WIKI_FR: dict[str, str] = {}
TOPS: dict[str, list] = {}

# classificação montada com mais de uma tabela publicada, na ordem ("página:linha"); os clubes que faltam vêm depois, pela
# posição no grupo e pelos pontos. 1ª fase em grupos + fase final: a fase final dá as primeiras posições
TABELAS_CLASS: dict[str, list[str]] = {}
# tabelas que fecham a classificação, depois dos clubes que só jogaram a 1ª fase
TABELAS_FIM: dict[str, list[str]] = {}
# ordem final decidida fora das tabelas: a lista inteira, ou só o topo (os outros clubes vêm depois, na ordem calculada)
ORDEM_FINAL: dict[str, list[str]] = {
    # a final (Sahel 4-0 AS-FNIS) e o jogo do 3º lugar (Urana 1-0 Akokana); depois os grupos da Super Division pela
    # posição e pelos pontos, e os que ficaram na 1ª fase
    "2004": ["Sahel SC", "AS GNN", "Urana FC", "Akokana FC", "US Gendarmerie Nationale", "AS FAN", "AS Police de Niamey",
             "AS Douanes de Niamey", "Zumunta AC", "Espoir FC", "Jangorzo FC", "Dan Gourmou FC", "Alkali Nassara"],
}
# vice que a página da temporada dá (a lista de campeões da RSSSF não tem vice)
VICE_PAGINA: dict[str, str] = {"2006/07": "Espoir FC"}   # "NB: Espoir FC (Zinder) finished second behind Sahel SC"
# classificação incompleta que pula posições ("..." no lugar dos clubes que faltam) com o vice da nota da página fora
# dela: fica a posição da página de quem vem depois (o vice empurra só os de cima, sem pulo). 2006/07: a tabela depois
# da 28ª rodada (pesquisa de 25/12/2026: AS-FNIS 8º, AS Douane 10º, Olympic 11º, Entente 13º, ... ASAF 16º)
POS_DA_PAGINA: set[str] = {"2006/07"}
# rebaixamento que a tabela não diz (ou diz errado)
SITUACAO_FIXA: dict[str, dict[str, str]] = {
    # os dois que perderam a repescagem dos quintos ("Relegated" na tabela dela)
    "2008": {"Zumunta AC": "rebaixado", "Dan Baskoré": "rebaixado"},
    "2009": {"Espoir FC": "rebaixado", "Kandadji Sport": "rebaixado"},
    # "Relegated: AS Madaoua, Dan Gourmou, Askia" e "Relegated: ASAF, Entente FC, Niima du Manga"
    "2010": {c: "rebaixado" for c in ("AS Madaoua", "Dan Gourmou FC", "Askia FC", "ASAF", "Entente FC", "Niima FC")},
}
# edição com tão poucos jogos que a classificação calculada não diz nada: só o campeão da lista
SO_CAMPEAO: dict[str, str] = {"1988": "a página só traz a tabela depois da 10ª rodada e os jogos da 11ª"}
# convidados fora da disputa do título ("hors concours"): ficam na posição da tabela, sem situação
FORA_DO_TITULO: dict[str, dict[str, str]] = {}
# edições em que o 2º da classificação não é o vice (a fase final não está na página, ou a tabela é de antes do fim)
SEM_VICE: set[str] = {"2004/05", "2012/13"}
# edições com a fase final fora da página (só o campeão): os grupos da página são a "Primeira fase"
PRIMEIRA_FASE: set[str] = {"2004/05"}
# número de clubes quando a classificação não traz todos (a página lista os participantes)
NUM_CLUBES: dict[str, int] = {"1988": 14, "1993": 12, "2005/06": 14, "2006/07": 16}
# observação de uma linha da classificação (o que a página diz do clube)
OBS_LINHA: dict[tuple[str, str], str] = {
    ("1991", "Sahel SC"): "a página: \"47 (46?)\" (as contas 3-2-1 dão 46)",
    ("1991", "Zumunta AC"): "a página: \"44 (45?)\" (as contas 3-2-1 dão 45)",
    ("1991", "Espoir FC"): "a página: \"30 (31?)\" (as contas 3-2-1 dão 31)",
    ("1991", "Alkali Nassara"): "desclassificado (\"disqualified\"), sem números",
    ("2006/07", "Espoir FC"): "2º pela nota da página (\"Espoir FC (Zinder) finished second behind Sahel SC\"), sem números",
    ("2010", "Askia FC"): "excluído (\"apparently excluded\"), sem números",
}
# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece na lista de campeões e nas páginas da RSSSF, quando é outro que o de hoje (anos: o ano_inicio das temporadas)
EPOCAS: dict[str, list[tuple[str, int, int]]] = {
    "Olympic FC": [("Secteur 6", 1966, 1970)],   # "Olympic FC was formed in 1974 from Secteur 6"
    "Sahel SC": [("Secteur 7", 1973, 1973)],     # "Sahel SC was formed in 1974 from Secteur 7"
    "AS GNN": [("AS-FNIS", 2001, 2010)],         # "AS-FNIS ... renamed ASGNN (Garde Nationale Nigérienne) in 2010"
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
    vice_txt = vice_txt or ("" if e.cancelada else VICE_PAGINA.get(e.temporada, ""))
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    vice = clube(vice_txt, e.ano_inicio) if vice_txt else None
    for txt, c in ((camp_txt, campeao), (vice_txt, vice)):
        if txt and not c:
            log.append(f"clube da lista de campeões da RSSSF não reconhecido: {txt}")
    # campeão com nome reconhecido (senão a edição ficava "sem campeão" sem aviso, NGA1-001) e conferido com a 2ª fonte,
    # a lista de campeões da Wikipédia (WIKI): divergência e nome não reconhecido vão para o log
    if camp_txt and not campeao:
        raise SystemExit(f"{e.temporada}: campeão da lista da RSSSF não reconhecido: {camp_txt!r} (falta regra no clubes_*.py)")
    # (e o palmarès da Wikipédia fr, WIKI_FR, conferido do mesmo jeito)
    for lingua, lista in (("en", WIKI), ("fr", WIKI_FR)):
        wcamp = lista.get(e.temporada) or ""
        wcamp = wcamp if isinstance(wcamp, str) else wcamp[0]   # (no egy-1 a lista é só o nome)
        if campeao and not wcamp:
            log.append(f"a lista da Wikipédia ({lingua}) não dá campeão (RSSSF: {campeao})")
        if wcamp and campeao:
            wc = clube(wcamp, e.ano_inicio)
            if wc is None:
                log.append(f"campeão da Wikipédia ({lingua}) não reconhecido: {wcamp} (RSSSF: {campeao})")
            elif wc != campeao:
                log.append(f"campeão diferente na Wikipédia ({lingua}): {wc} (RSSSF: {campeao})")
        if wcamp and not campeao:
            log.append(f"a Wikipédia ({lingua}) dá campeão ({wcamp}); a RSSSF não")
    wk = wiki_por_clube(e)
    final = classificacao(e, p, calc, nivel, campeao, vice, clubes, difs, wk, log)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases, "wiki": wk}


def pontos_de(e: Edicao, v: int, emp: int, d: int, fase: str | None = None) -> int:
    """Pontos pela campanha, no sistema da edição ou no da fase (Edicao.sistema_fase: 2003, 3-1-0 na fase final)."""
    pv, pe, pd = e.sistema_fase.get(fase, e.pontos) if fase is not None else e.pontos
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
    tabs = [tb for tb in p["tabelas"] if not tb.get("acumulada") and not tb.get("parcial") and not tb.get("desempate")]
    por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in tabs}
    partes: list[dict] = []
    if e.temporada in TABELAS_CLASS:
        partes = [por_id[k] for k in TABELAS_CLASS[e.temporada] if k in por_id]
    else:
        todos = next((tb for tb in tabs if {r["clube"] for r in tb["linhas"]} >= set(clubes) - {None}), None)
        # sem tabela com todos os clubes: a última tabela da fase final dá as primeiras posições (no Níger, 2003, 2005/06 e
        # 2008: a "Super Division" ou a "Super Ligue"; os outros clubes vêm dos grupos, pela posição e pelos pontos)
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
        pts = r["pts"] if (r["clube"], tuple([r[k] for k in ("j", "v", "e", "d", "gp", "gc")])) not in errada else             pontos_de(e, nums[1], nums[2], nums[3], tb["t"].fase)
        return {"clube": r["clube"], "j": nums[0], "v": nums[1], "e": nums[2], "d": nums[3], "gp": nums[4], "gc": nums[5],
                "pts": pts, "ajuste": pts - pontos_de(e, nums[1], nums[2], nums[3], tb["t"].fase), "obs": (r.get("obs", "") + " " + nota).strip(),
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
    # (com ORDEM_FINAL a ordem decidida vale: em 2002/03 a primeira final, a do título cassado, não sobe ninguém)
    finalistas = finalistas if campeao in finalistas and e.temporada not in ORDEM_FINAL else []
    if e.temporada in ORDEM_FINAL:
        ordem = ORDEM_FINAL[e.temporada]
        assert set(ordem) <= {r["clube"] for r in linhas}, e.temporada
        linhas.sort(key=lambda r: ordem.index(r["clube"]) if r["clube"] in ordem else len(ordem))
    for c in sorted(finalistas, key=lambda c: c != campeao):
        r = next((r for r in linhas if r["clube"] == c), None)
        if r:
            linhas.remove(r)
            linhas.insert(0 if c == campeao else 1, r)
    return podio(linhas, campeao, vice, log, set(FORA_DO_TITULO.get(e.temporada, {})))


def podio(linhas: list[dict], campeao: str | None, vice: str | None, log: list[str], fora: set[str] = frozenset()) -> list[dict]:
    """Campeão em 1º e vice da lista (desde 1956/57) em 2º; sem classificação nenhuma, só os dois. O campeão que só tem
    acima dele convidados fora da disputa do título (FORA_DO_TITULO) fica onde a tabela o põe."""
    vazio = {"j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None, "ajuste": None, "obs": ""}
    # (o campeão primeiro: com o vice primeiro, ele entrava na 2ª posição antes de o campeão subir, e acabava em 3º
    # quando o campeão estava abaixo dele; visto na moz-1, 1988)
    for pos, c in ((0, campeao), (1, vice)):
        if not c:
            continue
        r = next((r for r in linhas if r["clube"] == c), None)
        if pos == 0 and r is not None and fora and all(x["clube"] in fora for x in linhas[:linhas.index(r)]):
            continue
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
            r = {"clube": c, **vazio, "fonte": "lista de campeões da RSSSF (nigerchamp.html)"}
        else:
            linhas.remove(r)
        linhas.insert(min(pos, len(linhas)), r)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


def parcial_class(e: Edicao, campeao: str | None, vice: str | None, log: list[str]) -> list[dict]:
    """Classificação incompleta da página (ler_rsssf.parcial): a ordem da página, com o que ela traz. Com mais de um
    trecho (2001: a tabela da Super League e as dos dois grupos da 1ª fase), o primeiro dá as primeiras posições e os
    clubes que faltam vêm dos outros, pela posição no grupo e pelos pontos."""
    linhas, resto, vistos = [], [], set()
    for r in parcial(e):
        c = clube(r["nome"], e.ano_inicio, r.get("cidade"))
        if not c:
            log.append(f"clube da classificação incompleta não reconhecido: {r['nome']}")
            continue
        if c in vistos:
            continue
        vistos.add(c)
        tem = r["v"] is not None and r["pts"] is not None
        x = {"clube": c, "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
             "pts": r["pts"], "ajuste": (r["pts"] - pontos_de(e, r["v"], r["e"], r["d"])) if tem else None,
             "obs": r.get("obs", ""), "fonte": f"RSSSF ({r['pagina']}, linha {r['linha']}, classificação incompleta)",
             "pos_pag": r.get("pos"), "nome_fonte": r["nome"]}
        (linhas if r.get("bloco", 0) == 0 else resto).append(x)
    if resto:   # (as posições dos grupos não continuam as da primeira tabela)
        resto.sort(key=lambda x: (x["pos_pag"] or 99, -(x["pts"] or 0)))
        for x in linhas + resto:
            x["pos_pag"] = None
        linhas += resto
    linhas = podio(linhas, campeao, vice, log)
    # a página pula posições ("1.Lobatse CS Gunners / 2. / 3. / . / 11.Centre Chiefs / 12.Comets", 1994): fica a posição
    # da página, quando o campeão continua em 1º (sem isso os dois últimos viravam 4º e 5º; é o GUI1-002)
    pags = [r.get("pos_pag") for r in linhas]
    if all(pags) and pags[0] == 1 and pags == sorted(pags) and pags != list(range(1, len(pags) + 1)):
        for r in linhas:
            r["pos"] = r["pos_pag"]
    elif e.temporada in POS_DA_PAGINA:   # (o vice da nota entra sem posição da página: POS_DA_PAGINA)
        ant = 0
        for r in linhas:
            r["pos"] = ant = max(ant + 1, r.get("pos_pag") or 0)
    return linhas


def situacao(r: dict, campeao: str | None, vice: str | None, cancelada: bool, fora: dict[str, str]) -> str:
    if r["clube"] == campeao:
        return "campeao"
    if r["clube"] in fora:
        return ""
    if r["clube"] == vice and not cancelada:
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
        "slug": SLUG, "nome": "Campeonato Nigerino", "nome_curto": "Nigerino", "tipo": "liga", "nivel": 1,
        "pais": "NIG", "pais_nome": "Níger", "regiao": None, "confederacao": "CAF", "rotulo_painel": "Nigerino",
        "menu_painel": "Níger · 1ª divisão", "do_painel": "do Campeonato Nigerino",
        "o_painel": "o Campeonato Nigerino",
        "observacao": "Campeonato nacional do Níger (Championnat National, Ligue 1, Superligue) de 1966 a 2025/26, como "
                      "a lista de campeões da RSSSF: 55 campeões e 2019/20 sem campeão (abandonada e anulada pela "
                      "Covid-19). A era colonial (1952/53 a 1955/56) e os anos sem campeonato (1972, 1979, 1995 e 2002) "
                      "ficam de fora. De 1966 a 1987 e em 1990, só o campeão."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        # (edição com fase final sem jogos na página: os grupos são a "Primeira fase", não a "Fase única")
        fases_n = fases | ({"Fase final"} if e.temporada in PRIMEIRA_FASE else set())
        linha_de = lambda j: j["j"].linha if j["j"] else 10 ** 6
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0), min((linha_de(j) for j in p["jogos"] if j["fase"] == f), default=0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = eh_mata(f) and f != "Desempate do grupo B"
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases_n), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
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
            if x and (nj := NOTA_JOGO.get((e.temporada, x.texto))):   # outra fonte (explicacoes.NOTA_JOGO)
                obs.append(nj)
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
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases_n), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, None, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, None,
                                  "ogol" if base == "ogol" else "RSSSF", fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else autores.sem_nota(texto_autores),
                                  "; ".join(o for o in obs if o)])
        # classificação final (o vice é o primeiro depois do campeão que não é convidado fora da disputa do título)
        final = d["final"]
        fora = FORA_DO_TITULO.get(e.temporada, {})
        vice = next((r["clube"] for r in final if r["clube"] != d["campeao"] and r["clube"] not in fora), "") \
            if len(final) > 1 and d["campeao"] and e.temporada not in SEM_VICE else ""
        d["vice"] = vice
        for r in final:
            usados.add(r["clube"])
            if r.get("nome_fonte"):   # (a grafia da classificação incompleta, nos anos sem jogos)
                nomes_fonte[r["clube"]][f"rsssf:{r['nome_fonte']}"].append(e.ano_inicio)
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"],
                                             SITUACAO_FIXA.get(e.temporada, {}).get(r["clube"],
                                                 situacao(r, d["campeao"], vice, bool(e.cancelada), fora)),
                                             FONTE_TITULO.get(e.temporada, r["fonte"]) if r["pos"] == 1 else r["fonte"],
                                             OBS_LINHA.get((e.temporada, r["clube"])) or r.get("anulado") or
                                             fora.get(r["clube"]) or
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases_n), tb["t"].grupo, r["pos"], r["nome"],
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
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial,
                             NUM_CLUBES.get(e.temporada) or len(final) or len(d["clubes"]), e.pontos_vitoria,
                             # empate e derrota só quando não são 1 e 0 (vazias valem 1 e 0)
                             *(e.pontos[1:] if e.pontos[1:] != (1, 0) else ("", "")),
                             formato_, d["campeao"] or "", vice,
                             # (a RSSSF sempre: a lista de campeões, e nos anos sem página é a única fonte)
                             "; ".join(["RSSSF"] + (["ogol"] if e.ogol is not None or og["ligado"] else [])
                                       + (["Wikipédia"] if d["wiki"] else [])), obs_ed])
        # (edição com jogos incompletos: só as tabelas conferidas, as das fases completas de Edicao.confere)
        conferidas = len({id(tb) for tb in p["tabelas"] if tb.get("ok") is not None})
        n_tab = 0 if e.sem_jogos else conferidas if e.incompleta else len(vistas)
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 (f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, ('-', ''))[0]})"
                                  if d["campeao"] else "sem campeão: " + (e.cancelada or "-")) +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes (com o nome da lista de campeões, que nos anos sem página é a única grafia, e o nome da época, D-03)
    for d in eds:
        if d["campeao"] and d["camp_txt"]:
            nomes_fonte[d["campeao"]][f"rsssf:{d['camp_txt']}"].append(d["e"].ano_inicio)
            usados.add(d["campeao"])
    for c in sorted(u for u in usados if u):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        partes += [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}" for n, a, b in EPOCAS.get(c, [])]
        L["clubes"].append([c, prov or None, cid or None, PAIS.get(c, "NIG"), "|".join(partes)])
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
            # (2005: sem grupo do título; o título no mata-mata)
            if r[2] == "Grupo do rebaixamento" and not any(x[0] == temporada and x[2] == "Fase final" for x in linhas_fases):
                t = "grupo do rebaixamento"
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
    linhas = ["# Campeonato Nigerino (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/nig-1/importar.py`. Pacote em `data/coleta/nig-1/pacote/`.", "",
              f"**Edições:** {len(eds)}, de 1966 a 2025/26, como a lista de campeões da RSSSF (`nigerchamp.html`, "
              "\"Championships (55; since independence)\"): 55 com campeão e 2019/20 sem campeão (\"abandoned and annulled "
              "on May 5; no champions declared\"). Temporadas como a lista: ano civil de 1966 a 1996, 1997/98, ano civil "
              "de 1999 a 2004, 2004/05 a 2006/07 em duas metades, ano civil em 2008, 2009 e 2010, duas metades de 2010/11 "
              "em diante (as sobreposições \"2004\" e \"2004/05\", \"2010\" e \"2010/11\" são reais). Pesquisa de "
              "22/12/2026, aprovada pelo Guilherme em 23/12.", "",
              "**Decisões do Guilherme (23/12, opção A em todas):** a era colonial (1952/53 a 1955/56) fica de fora; "
              "2019/20 entra sem campeão, com os jogos e a tabela da interrupção; o Secteur 6 e o Secteur 7 são o Olympic "
              "FC e o Sahel SC, com o nome da época; o AS-FNIS é o AS GNN (troca de nome em 2010); o rótulo de 1988 é "
              "\"1988\" (a página diz \"1987/88\"); os anos com dados parciais entram com o que a página tem.", "",
              "**Fora do pacote:** a era colonial, 1960 a 1965 (nada conhecido), 1972, 1979 e 1995 (\"no "
              "competition\"), 2002 (cancelado por falta de dinheiro), 2026/27 (em andamento), a Coupe Nationale, a Super "
              "Coupe, as copas da liga de Niamey de 2001, a 2ª divisão, as ligas regionais e a repescagem com a 2ª "
              "divisão.", "",
              "**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1988 a 1999 só a tabela, a "
              "ordem dos primeiros ou a final; jogos de 2001 em diante, incompletos até 2012/13); ogol (Campeonato do "
              "Níger: os jogos de 2016/17 a 2022/23, menos 2019/20, para conferir data e placar); Wikipédia (a lista de "
              "campeões do artigo en, 2ª fonte do campeão, e o palmarès do fr; as tabelas dos artigos de temporada de "
              "2015/16 a 2018/19, 3ª fonte); a FENIFOOT (2ª fonte de 2025/26, a tabela e os jogos) e a RFI (2ª fonte do "
              "topo de 2010/11 e o intervalo da 30ª rodada), da pesquisa de pendências de fonte de 25/12/2026.", "",
              "**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas "
              "da lista de títulos (o nome da época vai no `nomes_fonte` como `epoca:`); Olympic FC = Secteur 6, Sahel SC "
              "= Secteur 7 e AS GNN = AS FNIS confirmados na pesquisa de 25/12/2026 (a RFI também dá AS GNN = AS FNIS). "
              "Regras em "
              "`coleta/nig-1/clubes_nig.py`.", "",
              "**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3-2-1 "
              "(vitória, empate, derrota) em 1991, 1992, 2001 e na 1ª fase de 2003, como as páginas dizem). Jogo com só o "
              "vencedor conhecido (\"bt\", \"lt\") entra sem placar; empate sem placar (\"drw\") entra sem placar, com o "
              "resultado especial \"emp\" (a conferência conta o empate, sem gols).", "",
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
    WIKI_FR.update(wiki_tabelas.campeoes_fr())
    TOPS.update(wiki_tabelas.artilheiros())
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:10s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
