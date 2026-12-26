"""Junta as fontes do campeonato nacional do Congo (Brazzaville) e grava o pacote em data/coleta/cgo-1/pacote/ e o
relatório em docs/coleta/cgo-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): o campeão e o vice na lista kongchamp.html (o 3º de 1967 a 1977/78); a página de cada temporada:
  jogos, rodadas, datas e autores dos gols onde há, e as tabelas, que são a conferência.
- Wikipédia em inglês: a lista de campeões (2ª fonte). O ogol não tem a liga.
- Soccerway (soccerway.py): os jogos das poules de 2011 e 2012 (a RSSSF só traz as tabelas) e, de 2013 em diante, a
  conferência dos jogos (data vazia na RSSSF vem dele; placar diferente na observação).
- Wikipédia fr (artigo de cada temporada, data/coleta/cgo-1/wikipedia/fr_*.json): o artilheiro, só onde bate com o da
  RSSSF (D-75; wiki_tabelas.artilheiros).

Uso: python coleta/cgo-1/importar.py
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
from clubes_cgo import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import AJUSTA_JOGO, EXPLICACOES  # noqa: E402
from ler_rsssf import TERCEIROS, campeoes, linhas as linhas_pag, parcial  # noqa: E402
from rsssf_africa import chave, reposiciona_pelos_pontos, sem_marca, so_vencedor  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Eliminatórias": 1, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1,
              "Desempate do 6º lugar": 0, "Desempate do 9º lugar": 0, "Fase final": 2, "Hexagonal final": 3, "Mata-mata final": 3,
              "Quartas de final": 4, "Semifinal": 5, "Jogos de classificação": 0, "Jogos de classificação": 0, "Jogos de classificação": 0, "Final": 6, "Desempate do título": 6}
# título que não vem da lista da RSSSF: a fonte
FONTE_TITULO: dict[str, str] = {}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
# edições sem o número de clubes (RC5-233): só o pódio da lista de campeões ou poucos resultados
SEM_NUM_CLUBES = {"1961", "1967", "1968", "1969", "1970/71", "1973", "1975", "1976", "1977/78", "1994", "1995", "1996",
                  "1997", "1998", "2000"}

# classificação montada com mais de uma tabela publicada, na ordem ("página:linha"); os clubes que faltam vêm depois, pela
# fase alcançada e pelos pontos (D-02). 1ª fase em grupos + fase final: a fase final dá as primeiras posições
# (2010: as duas tabelas da 2ª fase juntas pelos pontos, D-02; sem tabela que abra a classificação, CGO1-013/020)
TABELAS_CLASS: dict[str, list[str]] = {"2010": []}
# tabelas que fecham a classificação, depois dos clubes que só jogaram a 1ª fase
TABELAS_FIM: dict[str, list[str]] = {}
# ordem final decidida fora das tabelas: a lista inteira, ou só o topo (os outros clubes vêm depois, na ordem calculada)
# (2005: os dois finalistas foram declarados perdedores da final e o título foi para o AS Police, vencedor do jogo do 3º
# lugar: o Club 57, o derrotado desse jogo, logo depois dele, e os dois finalistas em seguida, sem vice; D-102 A, CGO1-001)
ORDEM_FINAL: dict[str, list[str]] = {
    "2005": ["AS Police de Brazzaville", "Club 57", "Saint Michel de Ouenzé", "Diables Noirs"],
}
# edição sem vice (a lista da RSSSF não dá e nenhuma fonte diz quem foi): a nota vai na edição
SEM_VICE: dict[str, str] = {
    "2005": ("sem vice: os dois finalistas (Saint Michel de Ouenzé e Diables Noirs) foram declarados perdedores depois dos "
             "distúrbios na final (abandonada aos 87', 2-2); título dado ao AS Police, vencedor do jogo do 3º lugar "
             "(decisão D-102)"),
}
# observação na linha da classificação
OBS_CLASS: dict[str, dict[str, str]] = {
    "2005": {"Saint Michel de Ouenzé": "finalista desclassificado (declarado perdedor da final, abandonada por distúrbios)",
             "Diables Noirs": "finalista desclassificado (declarado perdedor da final, abandonada por distúrbios)"},
}
# rebaixamento que a tabela não diz (ou diz errado): a lista da página (CGO1-003): quem perdeu a repescagem
# ("Relegation Playoff" + o resultado dela), os "Excluded" de 2012 ("all clubs except those marked Excluded admitted to
# 2013 championship"; a Wikipédia fr: "dix clubs sont relégués") e as notas "... relegated"
SITUACAO_FIXA: dict[str, dict[str, str]] = {
    "1984": {"US Comirail": "rebaixado"},        # "Léopard (Dolisie) beat US Comirail Makabana" (repescagem)
    "1986": {"Telesport": "rebaixado"},          # "SUCO Nkayi beat Telesport (Brazzaville)" (repescagem)
    "1989": {"AS Kronembourg": "rebaixado"},     # "Kotoko de Mfoa 1-1 2-1 Kronembourg" (repescagem)
    "2010": {"FC Bilombé": "rebaixado"},         # "10.FC Bilombé ... Relegated" (Poule de Pointe-Noire)
    "2012": {c: "rebaixado" for c in ("Saint Michel de Loukoléla", "Ajax de Ouenzé", "AS Police de Brazzaville",
                                       "Arc-en-Ciel Morandzambé", "V.Club Mokanda", "Pigeon Vert", "Olympic de Nkayi",
                                       "JS Bougainvillées", "ASICO Sport de Dolisie", "Olympic Vision")},
    "2013": {"FC Cuvette": "rebaixado"},         # "NB: FC Cuvette relegated, V. Club Mokanda promoted" (repescagem)
    "2017": {"FC Nathaly's": "rebaixado"},       # "Nico-Nicoyé avoided relegation in the playoff, FC Nathaly's were relegated"
}
# edição com tão poucos jogos que a classificação calculada não diz nada: só o campeão da lista
SO_CAMPEAO: dict[str, str] = {}
# clubes da página que não entraram ("declined to enter"): ficam fora da classificação; os jogos "n/p" do calendário
# ficam (D-36) (2025, CGO1-012)
NAO_ENTRARAM: dict[str, set[str]] = {
    "2025": {"FC Kondzo", "Bana Nouvelle Génération", "AS Cheminots de Pointe-Noire", "Kouilou Football Académie",
             "AS Ponténégrine"},
}
# eliminados da 1ª fase sem tabela lida (a página só dá jogos e pontos, ou só a lista): depois dos clubes da fase final,
# na ordem da página (D-74; 2010: a Poule de Pointe-Noire com os pontos, a de Brazzaville só com os nomes, CGO1-013)
FIM_CLASS: dict[str, list[tuple[str, int | None, int | None, str]]] = {
    "2010": [("Munisport", 9, 15, ""), ("La Mancha", 9, 11, ""), ("AS Cheminots", 9, 9, ""), ("AS Ponténégrine", 9, 8, ""),
             ("JS les Bougainvillées", 9, 4, ""), ("US Saint-Pierre", 9, 3, ""), ("FC Bilombé", 9, 0, "Relegated"),
             ("Patronage Sainte-Anne", None, None, ""), ("AS Kondzo", None, None, ""), ("CARA", None, None, ""),
             ("Etoile du Congo", None, None, ""), ("Ajax de Ouenzé", None, None, ""), ("AS Police", None, None, "")],
}
FONTE_FIM = {"2010": ("RSSSF (kong2010, Première Phase, Poule de Pointe-Noire, linhas 52 a 59: jogos e pontos)",
                     "RSSSF (kong2010, Première Phase, Poule de Brazzaville, \"Other participants\", linhas 34 a 39: só o nome)")}
# participantes que a página lista sem resultado (ou com a tabela que o leitor não lê): no fim da classificação, sem
# números, na ordem da página (D-37) (CGO1-027). Lista de grupos: (página, linha inicial, linha final) — "Group X" e uma
# linha por clube ("Etoile du Congo (Brazzaville)", ou " 1.Clube  J V E D P [departamento]"); o grupo vai também para os
# jogos da 1ª fase, que vêm antes das tabelas
GRUPOS_LISTA: dict[str, tuple[str, int, int]] = {"2005": ("kong05", 32, 61), "2006": ("kong06", 14, 43)}
# (2004: os de Pointe-Noire, "Participants from Pointe-Noire: Muni sport, Mancha, V.Club Mokanda and Abeilles"; os de
# Brazzaville a página dá como "assumed" e não entram)
PARTICIPANTES: dict[str, list[str]] = {"2004": ["Munisport", "CS La Mancha", "V.Club Mokanda", "Abeilles"]}
# nomes que a lista de grupos escreve de outro jeito (2005: "AS Police de Pointe-Noire" é o ASP dos jogos)
NOMES_LISTA: dict[str, dict[str, str]] = {"2005": {"AS Police de Pointe-Noire": "AS Ponténégrine"}}
# grafias do mesmo jogador nas páginas: uma só, a mais completa (CGO1-026)
JOGADORES: dict[str, str] = {
    "Eric Niemba": "Éric Niemba",
    "Rudy Guelor Bebhey Ndey": "Rudy Guelord Bhebey Ndey", "Guelor Bebhey Ndey": "Rudy Guelord Bhebey Ndey",
    "Guelord Bebhey Ndey": "Rudy Guelord Bhebey Ndey", "Guelor Rudy Bebhey-Ndey": "Rudy Guelord Bhebey Ndey",
    "Rudy Guelord Bhebey": "Rudy Guelord Bhebey Ndey",
    "Dimi Mounkali": "Dimitri Mounkali", "Dimi Moukali": "Dimitri Mounkali",
    "Ulrich Lepaye": "Ulrich Lépaye",
    "Losseni Komara": "Losséni Koumara",
    "Okielé": "Okiélé", "Okiéli": "Okiélé",
}


def grupos_lista(e: Edicao) -> list[tuple[str, str, dict | None]]:
    """Lista de grupos da página (GRUPOS_LISTA): [(grupo, clube, números ou None)]; números da linha " 1.Clube  2 2 0 0
    6": {j, v, e, d, pts} (a página não dá os gols)."""
    if e.temporada not in GRUPOS_LISTA:
        return []
    pg, a, b = GRUPOS_LISTA[e.temporada]
    nomes = NOMES_LISTA.get(e.temporada, {})
    saida, grupo = [], ""
    for l in linhas_pag(pg)[a:b]:
        s = l.strip()
        if (m := re.match(r"^Group ([A-Z])\b", s)):
            grupo = m.group(1)
            continue
        if not grupo or not s or s.startswith(("NB", "pointe", "Pointe")) or l.startswith("    "):
            continue
        nums = None
        if (m := re.match(r"^\d{1,2}\.(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*(?:\[.*)?$", s)):
            nome = m.group(1).strip()
            j, v, em, d, pts = (int(x) for x in m.groups()[1:])
            nums = {"j": j, "v": v, "e": em, "d": d, "pts": pts}
        else:
            nome = s
        c = nomes.get(nome) or clube(nome, e.ano_inicio)
        if c:
            saida.append((grupo, c, nums))
    return saida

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
    # jogos da 1ª fase sem grupo, nos anos em que a lista de grupos vem depois deles (2005, 2006): o grupo da lista
    gl = {c: g for g, c, _ in grupos_lista(e)}
    for j in jogos:
        if j["fase"] == "" and gl.get(j["m"]) and gl.get(j["v"]):
            j["grupo"] = gl[j["m"]] if gl[j["m"]] == gl[j["v"]] else ""
    final = classificacao(e, p, calc, nivel, campeao, vice, clubes, difs, wk, log)
    sw = sw_conferir(e, p, log)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases, "wiki": wk, "sw": sw}


def sw_conferir(e: Edicao, p: dict, log: list[str]) -> dict[int, dict]:
    """Soccerway x pacote. 2011 e 2012 (os jogos das poules vêm dele): cada clube contra a tabela da RSSSF (os jogos são
    parte da temporada: nenhum número pode passar o da tabela). 2013 em diante: casa cada jogo do Soccerway com o do pacote
    (mesmo par, data até 4 dias; o jogo sem data no pacote, pelo par com o mesmo mando) e devolve os que pedem algo: data
    vazia no pacote (vem do Soccerway, D-61) ou placar diferente (fica o da RSSSF, a outra versão na observação):
    {índice do jogo: {id, data, gm, gv (na ordem do pacote), invertido}} (CGO1-019, CGO1-024)."""
    import soccerway
    from ler_rsssf import SOCCERWAY_POULES
    jogos = p["jogos"]
    if e.temporada in SOCCERWAY_POULES:
        sw = [j for j in jogos if j["j"] and j["j"].texto.startswith("soccerway:")]
        cs = soma(sw, {x for j in sw for x in (j["m"], j["v"])})
        tabs = [tb for tb in p["tabelas"] if tb["t"].fase == "" and not tb.get("parcial")]
        esperado = sum(r["j"] for tb in tabs for r in tb["linhas"]) // 2
        passa = [f"{r['clube']} (tabela {[r[k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc')]}, Soccerway {cs.get(r['clube'])})"
                 for tb in tabs for r in tb["linhas"]
                 if any(a > b for a, b in zip(cs.get(r["clube"], [0] * 6), [r[k] for k in ("j", "v", "e", "d", "gp", "gc")]))]
        log.append(f"Soccerway: {len(sw)} jogos das poules (as tabelas da RSSSF somam {esperado}; o Soccerway mostra só o fim "
                   "da temporada), conferidos com as tabelas: " + ("nenhum clube passa dos números da tabela" if not passa else
                                                                    "passam dos números da tabela: " + "; ".join(passa)))
        return {}
    dia = outras_fontes._dia
    usados: set[int] = set()
    saida: dict[int, dict] = {}
    casados = 0
    for g in soccerway.jogos(e.temporada):
        if g["m"].startswith("?") or g["v"].startswith("?"):
            continue
        dg = dia(g["data"])
        cands = [k for k, j in enumerate(jogos) if k not in usados and j["j"] and {j["m"], j["v"]} == {g["m"], g["v"]}]
        com = sorted((abs(dia(jogos[k]["j"].data) - dg), jogos[k]["m"] != g["m"], k) for k in cands
                     if jogos[k]["j"].data and dg)
        com = [x for x in com if x[0] <= 4]
        sem = [k for k in cands if not jogos[k]["j"].data and jogos[k]["m"] == g["m"]]
        k = com[0][2] if com else sem[0] if len(sem) == 1 else None
        if k is None:
            continue
        usados.add(k)
        casados += 1
        j = jogos[k]
        inv = j["m"] != g["m"]
        gm, gv = (g["gv"], g["gm"]) if inv else (g["gm"], g["gv"])
        dif = j["esp"] == "" and g["gm"] is not None and j["gm"] is not None and (gm, gv) != (j["gm"], j["gv"])
        sem_dia = not j["j"].data or bool(j["j"].data_iv)   # (o jogo de intervalo da página vai sem data, D-228)
        # (também o mando invertido e a data diferente, que vão para a observação do jogo: CGO1-024)
        outra_data = bool(g["data"] and j["j"].data and not sem_dia and g["data"][:10] != j["j"].data)
        if (sem_dia and g["data"]) or dif or inv or outra_data:
            saida[k] = {"id": g["id"], "data": g["data"], "gm": gm, "gv": gv, "invertido": inv,
                        "sem_data": sem_dia and bool(g["data"]), "dif": dif}
    if casados:
        log.append(f"Soccerway: {casados} jogos casados com o pacote; {sum(x['sem_data'] for x in saida.values())} sem data "
                   f"no pacote (a data vem do Soccerway, D-61); {sum(x['dif'] for x in saida.values())} com placar diferente "
                   "(fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)")
    return saida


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
    if e.sem_jogos and not p["tabelas"] and e.temporada in TERCEIROS:   # o playoff de 1967 a 1977/78: o 3º da lista
        linhas = podio([], campeao, vice, log)
        terc = clube(TERCEIROS[e.temporada], e.ano_inicio)
        if terc and terc not in {r["clube"] for r in linhas}:
            linhas.append({"clube": terc, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                           "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (kongchamp.html)", "pos": len(linhas) + 1})
        return linhas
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
    # clubes que faltam: das outras tabelas (grupos), pela fase alcançada e, entre os eliminados da mesma fase, pelos
    # pontos, saldo e gols pró (D-02; antes era a posição no grupo primeiro, e os grupos ficavam intercalados, CGO1-020);
    # no empate de tudo, a posição no grupo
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
    for c in sorted(set(clubes) - vistos - NAO_ENTRARAM.get(e.temporada, set()), key=lambda c: (-nivel[c], -pts_c(c), c)):
        x = calc.get(c, [0] * 6)
        linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pts_c(c),
                       "ajuste": 0, "obs": "", "anulado": anul.get(c, ""),
                       "fonte": ("fora da tabela publicada: resultados anulados" if c in anul else
                                 "calculada (fora das tabelas publicadas)") if p["tabelas"] else
                       "calculada com os jogos que a página traz (fase alcançada, pontos)"})
    vazio = {"v": None, "e": None, "d": None, "gp": None, "gc": None, "ajuste": None}
    na = {r["clube"] for r in linhas}
    # eliminados da 1ª fase sem tabela lida (FIM_CLASS): jogos e pontos da página, ou só o nome
    for nome, j_, pts_, obs_ in FIM_CLASS.get(e.temporada, []):
        c = clube(nome, e.ano_inicio)
        assert c, (e.temporada, nome)
        if c not in na:
            na.add(c)
            linhas.append({"clube": c, **vazio, "j": j_, "pts": pts_, "obs": obs_,
                          "fonte": FONTE_FIM[e.temporada][0 if j_ is not None else 1]})
    # participantes sem resultado na página (D-37): no fim, sem números (a lista de grupos de 2005 dá J V E D P, sem gols)
    lista = [(c, nums, f"RSSSF ({GRUPOS_LISTA[e.temporada][0]}, lista do grupo {g})") for g, c, nums in grupos_lista(e)]
    lista += [(clube(n, e.ano_inicio), None, f"RSSSF ({e.trechos[0][0]}, lista de participantes)")
              for n in PARTICIPANTES.get(e.temporada, [])]
    for c, nums, fonte in lista:
        assert c, e.temporada
        if c not in na:
            na.add(c)
            x = {"clube": c, **vazio, "j": None, "pts": None, "obs": "", "fonte": fonte + ", sem resultado conhecido"}
            if nums:
                x.update(nums, ajuste=nums["pts"] - pontos_de(e, nums["v"], nums["e"], nums["d"]), fonte=fonte + ", sem os gols")
            linhas.append(x)
    # jogo do 3º lugar ("Jogos de classificação"): o vencedor fica acima do perdedor (D-02)
    for j in p["jogos"]:
        if j["fase"] != "Jogos de classificação" or j["esp"]:
            continue
        x = j["j"]
        gm, gv = (j["gm"], j["gv"]) if j["gm"] is not None and j["gm"] != j["gv"] else \
            (x.pen_m, x.pen_v) if x and x.pen_m is not None else (None, None)
        if gm is None or gm == gv:
            continue
        venc, perd = (j["m"], j["v"]) if gm > gv else (j["v"], j["m"])
        iv = next((k for k, r in enumerate(linhas) if r["clube"] == venc), None)
        ip = next((k for k, r in enumerate(linhas) if r["clube"] == perd), None)
        if iv is not None and ip is not None and iv > ip and nivel[venc] == nivel[perd]:
            linhas.insert(ip, linhas.pop(iv))
    # o 3º da lista de campeões (1967 a 1977/78; 1976 tem só a final na página)
    if e.temporada in TERCEIROS and (terc := clube(TERCEIROS[e.temporada], e.ano_inicio)) and terc not in na:
        linhas.append({"clube": terc, **vazio, "j": None, "pts": None, "obs": "",
                       "fonte": "lista de campeões da RSSSF (kongchamp.html): 3º colocado"})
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
            r = {"clube": c, **vazio, "fonte": "lista de campeões da RSSSF (kongchamp.html)"}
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
        c = e.nomes.get(r["nome"]) or clube(r["nome"], e.ano_inicio, r.get("cidade"))
        if not c:
            log.append(f"clube da classificação incompleta não reconhecido: {r['nome']}")
            continue
        tem = r["v"] is not None and r["pts"] is not None
        linhas.append({"clube": c, "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                       "pts": r["pts"], "ajuste": (r["pts"] - pontos_de(e, r["v"], r["e"], r["d"])) if tem else None,
                       "obs": r.get("obs", ""), "fonte": f"RSSSF ({e.parcial[0]}, classificação incompleta)"})
    return podio(linhas, campeao, vice, log)


def situacao(r: dict, campeao: str | None, k: int, cancelada: bool, sem_vice: bool = False) -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and not cancelada and not sem_vice:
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
        "slug": SLUG, "nome": "Campeonato Congolês", "nome_curto": "Congolês", "tipo": "liga", "nivel": 1,
        "pais": "CGO", "pais_nome": "Congo", "regiao": None, "confederacao": "CAF", "rotulo_painel": "Congolês",
        "menu_painel": "Congo · 1ª divisão", "do_painel": "do Campeonato Congolês",
        "o_painel": "o Campeonato Congolês",
        "observacao": "Campeonato nacional do Congo (Brazzaville) de 1961 a 2025, como a lista de campeões da RSSSF: 49 "
                      "campeões e 4 edições sem campeão (1994, 2014 e 2015 abandonados; 2025, um torneio \"ad hoc\" "
                      "abandonado); playoff entre os campeões regionais ou liga nacional, conforme o ano. Sem o "
                      "campeonato do Moyen-Congo (1953 e 1958) e o Stanley Pool, de antes da independência."},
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
            texto_autores = x.gols_texto if x else ""
            aj = AJUSTA_JOGO.get((e.temporada, x.texto)) if x else None
            if aj:   # (nota que o leitor tomou por autor; local de um cabeçalho)
                texto_autores = aj.get("gols_texto", texto_autores)
                if aj.get("obs"):
                    obs.append(aj["obs"])
            sep = None
            if x and gm is not None and esp == "" and autores.eh_autores(texto_autores):
                sep = autores.separar(texto_autores, gm, gv)
            if gm is not None:
                gols_ed += gm + gv
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, JOGADORES.get(g["jogador"], g["jogador"]), g["minuto"], g["acrescimo"],
                                          g["tipo"], "RSSSF"])
                        autor_ed += 1
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = f"Estádio do {loc_clube}" if loc_clube else local
            # (só o nome da cidade, como a coluna do local de 1991/92: vai para a cidade, não para o estádio)
            cidade = local if local and not loc_clube and not re.search(r"stad|estádio|ground|field|park", local, re.I) else None
            estadio = None if cidade else estadio
            rodada, data = (x.rodada, None if x.data_iv and x.data == x.data_iv else x.data) if x else (ex.get("rodada"), ex.get("data"))   # (D-228: intervalo da página, sem data)
            if eh_mata(j["fase"]) or j["fase"] == "Jogos de classificação":
                rodada = None   # (o "Round N" da 1ª fase não vale no mata-mata, CGO1-023)
            base = ("ogol" if x.texto.startswith("ogol:") else "soccerway" if x.texto.startswith("soccerway:") else "rsssf")                 if x else ex.get("base", "rsssf")
            fonte_id = (x.texto if base in ("ogol", "soccerway") else f"rsssf:{x.texto}") if x else ex["fonte_id"]
            # (2013 em diante: o Soccerway confere o jogo; data vazia no pacote vem dele, D-61; placar diferente na
            # observação, CGO1-024)
            swc = d["sw"].get(idx[id(j)])
            if swc:
                fonte_id += f" soccerway:{swc['id']}"
                if not data and swc["data"] and (not x or x.aceita_data(swc["data"])):   # (D-228)
                    data = swc["data"]
                    obs.append("data do Soccerway (a RSSSF não dá)")
                if (swc["gm"], swc["gv"]) != (gm, gv) and swc["gm"] is not None and gm is not None and \
                        f"also reported {swc['gm']}-{swc['gv']}" in " ".join(obs):
                    obs.append("o Soccerway também dá a versão \"also reported\"; fica o placar da RSSSF (as tabelas fecham "
                               "com ele)")
                elif (swc["gm"], swc["gv"]) != (gm, gv) and swc["gm"] is not None and gm is not None:
                    obs.append(f"o Soccerway dá {swc['gm']}-{swc['gv']}{' (e o mando ao outro clube)' if swc['invertido'] else ''}; "
                               "fica o placar da RSSSF (as tabelas fecham com ele)")
                elif swc["invertido"]:   # (CGO1-024)
                    obs.append("o Soccerway dá o mando ao outro clube; fica o da RSSSF")
                if data and swc["data"] and swc["data"][:10] != data:   # (CGO1-024)
                    obs.append(f"o Soccerway dá {swc['data'][8:10]}/{swc['data'][5:7]}/{swc['data'][:4]}; fica a data da RSSSF")
            go = og["ligado"].get(idx[id(j)])
            if go and base != "ogol":
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" and (not x or x.aceita_data(go["data"])) else None)  # (D-228)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, None, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, None,
                                  {"ogol": "ogol", "soccerway": "Soccerway"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else autores.sem_nota(texto_autores),
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            usados.add(r["clube"])
            # (2015: os pontos são os do "[p:]" da página; os pelos resultados ficam na observação, CGO1-006)
            mp = re.search(r"\[pelos resultados: (\d+)\]", r.get("obs") or "")
            nota_pts = (f"pontos da página (\"[p:]\", \"actual number of points (reportedly) obtained\"); pelos resultados, "
                        f"{mp.group(1)}" if mp else "punição/bônus de pontos (tabela publicada)" if r["ajuste"] else "")
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"],
                                             SITUACAO_FIXA.get(e.temporada, {}).get(r["clube"],
                                                 situacao(r, d["campeao"], r["pos"], bool(e.cancelada), e.temporada in SEM_VICE)),
                                             FONTE_TITULO.get(e.temporada, r["fonte"]) if r["pos"] == 1 else r["fonte"],
                                             "; ".join(x for x in (r.get("anulado") or nota_pts,
                                                                   OBS_CLASS.get(e.temporada, {}).get(r["clube"], "")) if x)])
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
        elif gols_ed and autor_ed >= 0.95 * gols_ed and not e.incompleta:   # (1993/94: só o jogo do título)
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] and e.temporada not in SEM_VICE else ""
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
        obs_ed = "; ".join(x for x in (e.cancelada, e.obs, SEM_VICE.get(e.temporada, ""), sistema) if x)
        # (edições só com o pódio da lista ou poucos resultados: a página não diz quantos jogaram, o número fica vazio, e não
        # o de linhas da classificação, 2 ou 3; RC5-233, como a zam-1 no ZAM1-023)
        n_clubes = None if e.temporada in SEM_NUM_CLUBES else len(final) or len(d["clubes"])
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes, e.pontos_vitoria,
                             # empate e derrota só quando não são 1 e 0 (vazias valem 1 e 0)
                             *(e.pontos[1:] if e.pontos[1:] != (1, 0) else ("", "")),
                             formato_, d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["ogol"] if e.ogol is not None or og["ligado"] else [])
                                       + (["Soccerway"] if d["sw"] or any(j["j"] and j["j"].texto.startswith("soccerway:")
                                                                          for j in p["jogos"]) else [])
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
        L["clubes"].append([c, prov or None, cid or None, "CGO", "|".join(partes)])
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
    linhas = ["# Campeonato Congolês (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/cgo-1/importar.py`. Pacote em `data/coleta/cgo-1/pacote/`.", "",
              f"**Edições:** {len(eds)}, de 1961 a 2025, como a lista de campeões da RSSSF (`kongchamp.html`, \"since "
              "independence\"): 49 campeões e 4 sem campeão (1994, 2014 e 2015 abandonados; 2025, o \"ad hoc tournament\" "
              "abandonado). Ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83 e de 2018/19 a 2023/24. Pesquisa de "
              "16/12/2026, aprovada pelo Guilherme em 16/12.", "",
              "**Fora do pacote:** o campeonato do Moyen-Congo (1953 e 1958) e o Stanley Pool (1923-50), de antes da "
              "independência; os anos sem campeonato (1962-66, 1972, 1974, 1992-93, 1999); as ligas regionais (a de "
              "Brazzaville, LIFOBRA, e as departamentais), a copa, a supercopa, as divisões de baixo e as repescagens.", "",
              "**Fontes:** RSSSF (lista de campeões, com o vice e, de 1967 a 1977/78, o 3º; página de cada temporada de "
              "1976 em diante: jogos, tabelas, classificação só com pontos de 1979 a 1991); Wikipédia em inglês (lista de "
              "campeões, 2ª fonte); Soccerway (os jogos das poules de 2011 e 2012, que a RSSSF não traz, e a conferência "
              "dos jogos de 2013 em diante: a data que falta na RSSSF vem dele, o placar diferente vai na observação); "
              "Wikipédia fr (o artilheiro, só onde bate com o da RSSSF, D-75). O ogol não tem a liga.", "",
              "**Pontos:** 2 por vitória até 1991 (a Wikipédia fr e a soma das tabelas), 3 de 2002 em diante.", "",
              "**Clubes:** o nome mais usado (a RSSSF recente), com a cidade quando o nome se repete (\"Inter Club de "
              "Brazzaville\", \"AS Cheminots de Pointe-Noire\"). Regras em `coleta/cgo-1/clubes_cgo.py`.", "",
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
