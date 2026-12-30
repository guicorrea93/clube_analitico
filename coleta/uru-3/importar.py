"""Junta as fontes do 3º nível uruguaio e grava o pacote em data/coleta/uru-3/pacote/ e o relatório em docs/coleta/uru-3.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): as páginas do 3º nível de 1999 a 2008/09 (data/coleta/uru-3/rsssf/uru3-*) e a seção do 3º nível
  das páginas anuais da uru-1 (só leitura) de 1996-1998 e 2009/10 em diante: base de jogos, fases, rodadas, datas e autores
  dos gols; tabelas publicadas (conferência; 1994 só tabelas); as listas de campeões uruexchamp.html (División Extra,
  1913-1941) e uru3champ.html (1942 em diante), na edição.
- A Wikipédia, a ESPN e o ogol não entram (sem páginas do 3º nível baixadas).

Uso: python coleta/uru-3/importar.py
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
from clubes_uru3 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, ESPERA_OK, EXPLICACOES, EXTRAS, SEM_VICE, SOBRAS_DO_JOGO_DE_CIMA, TOPS_RSSSF, TRADUZ_OBS  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 2ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (Apertura, Clausura, Intermedio, Competencia)
# ficam no nível 0; desempates (acesso, título, rebaixamento) e a promoção contra a 1ª divisão também.
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Intermedio": 0, "Competencia": 0, "Segunda fase": 1, "Grupo do rebaixamento": 0,
              "Fase final": 4, "Quartas de final": 3, "Semifinal": 5, "Final": 6, "Desempate do título": 6, "Desempate do acesso": 0,
              "Desempate do rebaixamento": 0, PROMOCAO: 0}


def nivel_fase(f: str) -> int:
    # torneio dentro da temporada: vale vaga no playoff de acesso, não o título (parte 3b, 25/12/2026: também o mata-mata do
    # Apertura e do Clausura de 2024 e 2025 e o do Torneo Inicial de 2026, URU3-005 e URU3-007)
    if f.startswith(("Competencia", "Apertura: ", "Clausura: ", "Torneo Inicial: ")):
        return 0
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
ES_GOL: dict[str, list[str]] = {}   # URU3-013: goleadores da Wikipédia es (campeoes_wiki.edicoes_es), a 2ª fonte do artilheiro
BONUS: dict[str, dict[str, str]] = {}   # CO-016: temporada -> clube -> observação do bônus da fase final
# RC5-035 (11/12/2026): observação da linha do clube quando as fontes divergem no lugar (temporada -> clube -> texto)
BONUS["1953"] = {"Progreso": "vice pelo triangular de desempate da RSSSF (Miramar 3, Progreso 2, Sud América 1 ponto; os três "
                             "tinham 18); a Wikipédia em espanhol dá o Sud América em 2º e o Progreso em 3º"}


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


def _mesmos_nomes(rsssf: list[str], es: list[str]) -> bool:
    """Os artilheiros das duas fontes são os mesmos: mesmo número e, um a um, o mesmo prenome e um sobrenome em comum
    ("Raúl Gervasio Traverso" = "Raúl Traverso"; "Martín Álvarez" = "Martín Álvarez Camargo"), ou o nome da es inteiro dentro
    do da RSSSF ("Fabián Dorado" = "José Fabián Dorado")."""
    sem = lambda s: "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch)).split()
    if len(rsssf) != len(es):
        return False
    resto = [sem(x) for x in rsssf]
    for n in es:
        a = sem(n)
        k = next((k for k, b in enumerate(resto) if a and b and (a[0] == b[0] and set(a[1:]) & set(b[1:]) or
                                                            len(a) >= 2 and set(a) <= set(b))), None)
        if k is None:
            return False
        resto.pop(k)
    return True


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


# RC5-420 (29/12/2026): palavras em inglês que ainda sobram numa observação (vão para o relatório)
_INGLES = re.compile(r"\b(aet|pen|not played|awarded|award|due to|suspended|dns|originally|since|finished|annulled|"
                     r"abandoned|forfeited|fielded|failing|failure|failed|stood|unchanged|revoked|ineligibl\w*|win)\b", re.I)


def obs_pt(obs: str, pid: str, log: list[str]) -> str:
    """Observação do jogo em português (RC5-420): tira o fim da nota do jogo de cima que caiu neste
    (explicacoes.SOBRAS_DO_JOGO_DE_CIMA) e traduz o texto da RSSSF (explicacoes.TRADUZ_OBS)."""
    if obs in SOBRAS_DO_JOGO_DE_CIMA:
        return ""
    for rx, novo in TRADUZ_OBS:
        obs = re.sub(rx, novo, obs)
    if _INGLES.search(obs):
        log.append(f"observação ainda com inglês (RC5-420): {pid}: {obs}")
    return obs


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
    # URU3-008 (parte 3b, 25/12/2026): também o Clausura em séries (2017, 2024, 2025: os jogos das duas séries caíam todos no
    # grupo "B", o último título "Serie B" da página)
    for fase in {f for f in {j["fase"] for j in p["jogos"]} if f in ("", "Clausura") or f.split(": ")[-1] == "Quadrangulares semifinais"}:
        ts = tabs.get(fase, [])
        disjuntas = len(ts) >= 2 and all(not (a & b) for k, (_, a) in enumerate(ts) for _, b in ts[k + 1:])
        nome = {c: (g or "ABCDEFGH"[k]) for k, (g, cs) in enumerate(ts) for c in cs} if disjuntas else {}
        if not nome:   # col-2: sem tabelas de grupo (2021-I, 2021-II), fica o grupo dos títulos da página
            continue
        # URU3-008: o clube que não está em nenhuma tabela (2026: o Cooper, "excluded for financial reasons", na linha "-." da
        # Serie A, sem números lidos) fica no grupo de todos os seus adversários
        js_f = [j for j in p["jogos"] if j["fase"] == fase]
        for c in sorted({x for j in js_f for x in (j["m"], j["v"]) if x and x not in nome}):
            gs = {nome.get(j["v"] if j["m"] == c else j["m"]) for j in js_f if c in (j["m"], j["v"])}
            if len(gs) == 1 and None not in gs:
                nome[c] = gs.pop()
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
    # URU3-018 (parte 3b, 25/12/2026): nem os que só têm jogos não disputados ("n/p"; 2006, Huracán Buceo e Villa Española,
    # excluídos depois das duas primeiras rodadas: "-. excluded" na tabela de uru3-06)
    clubes = sorted({x for j in jogos if not j["fase"].startswith("Desempate") and j["esp"] != "n/p"
                     for x in (j["m"], j["v"]) if x})
    rk_cru = ranking(e)
    rk = [(pos, clube(n, e.ano_inicio), nota) for pos, n, nota in rk_cru]
    p["ranking_nomes"] = {c: n for (_, n, _), (_, c, _) in zip(rk_cru, rk) if c}
    for pos, c, nota in rk:
        if c is None:
            log.append(f"clube do Final Ranking não reconhecido na posição {pos}")
    clubes = sorted(set(clubes) | {c for _, c, _ in rk if c})
    p["ranking"] = [(pos, c, nota) for pos, c, nota in rk if c]
    if e.sem_jogos and p["tabelas"]:   # edição sem jogos (1957-1959, 2005, 2006): os clubes são os da maior tabela
        maior = max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))
        clubes = sorted({r["clube"] for r in maior["linhas"] if r["clube"]})
    p["anual"] = _tabla_anual(e, p)
    if not jogos and p["anual"]:   # URU3-009 (2011/12): só a "Table Anual" na página: os clubes são os dela
        clubes = sorted({r["clube"] for r in p["anual"]["linhas"] + p["anual"]["fora"] if r["clube"]})
    if e.temporada == "1994":   # URU3-004: as duas tabelas da Primera C (os 10 da First Stage e a Liguilla Final)
        p["classif_1994"] = _classif_1994(e)
        clubes = sorted(r["clube"] for r in p["classif_1994"])
    # URU3-010 (parte 3b, 25/12/2026; o RC5-137): as fases de desempate (do título, do 2º lugar, do acesso, a promoção contra
    # a 2ª divisão) ficam fora da campanha, pelo plano de coleta (2.2); a ordem continua decidida por elas
    calc = soma([j for j in jogos if not j["fase"].startswith("Desempate")], set(clubes))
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
    log += p.pop("log_espera", [])     # parte 3b: vice que espera o ok do Guilherme (explicacoes.ESPERA_OK)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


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
    # D-02: a tabela publicada só quando tem todos os jogos da edição (a anual); a de um torneio só não é a classificação
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    # parte 3b do parecer de 23/12/2026 (URU3-002): a regra do 3º acesso copiada da uru-2 (URU2-001: de 2009/10 em diante as
    # semifinais e a final valem só o acesso) não vale no 3º nível, onde a final decide o título (uru2011: "Final ... between
    # winners Tabla Anual and winners semifinal"; uru2020: a Segunda Fase em mata-mata). Saiu: as fases de mata-mata contam
    # pela D-02, e onde a página publica a "Tabla Anual" a ordem é a dela (URU3-003, abaixo)
    nf = NIVEL_FASE
    anual = p.get("anual")
    if e.temporada == "1994":   # URU3-004 (D-74): a Liguilla Final e, abaixo, os outros 6 da First Stage
        pub = None
        linhas = [dict(r) for r in p["classif_1994"]]
        return _fecha(e, p, linhas, campeao)
    if not p["jogos"] and anual:   # URU3-009 (2011/12): sem jogos na página, a "Table Anual" é a classificação
        pub = {**anual, "linhas": anual["linhas"] + anual["fora"]}
    elif e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
        if pub is None and p["tabelas"]:   # CO-003 (1987, 1991-1995): a maior tabela da página (a da temporada inteira)
            pub = max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))
    elif anual or any(nivel[c] > 0 for c in clubes):
        # D-02 (A), CO-002: com fase final, a ordem é a da fase alcançada e, dentro dela, os pontos da campanha toda (números =
        # soma de todos os jogos da edição); campeão e vice da lista em cima. Não a tabela da 1ª fase
        pub = None
    linhas = []
    if pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc,
                           "obs": r.get("obs", ""),
                           "fonte": f"Wikipédia (es) ({pub['fonte'][5:]})" if pub["fonte"].startswith("wiki") else f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": notas.get(c, ""),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        fases = ordem_final.ordem_fases(p, p["jogos"], nf, eh_mata, pv)
        chave_d02 = lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"])
        if anual:
            # URU3-003 (parte 3b): a página publica a "Tabla Anual" (a tabela oficial, que dá o título e o acesso: a soma das
            # fases de liga de cada clube; 2011/12 em diante): a ordem é a dela (D-74 A), e os clubes que ela não ordena (os
            # eliminados depois do Apertura, "-." ou fora da tabela) ficam abaixo, pela D-02. Era só onde havia a Liguilla
            # Final (2013/14 a 2015/16); 2018, 2019, 2023, 2024 e 2025 saíam pela fase alcançada
            pos_anual = {r["clube"]: k for k, r in enumerate(anual["linhas"]) if r["clube"]}
            linhas.sort(key=lambda r: (0, pos_anual[r["clube"]]) if r["clube"] in pos_anual else (1, *chave_d02(r)))
        else:
            linhas.sort(key=chave_d02)
            if e.ano_inicio >= 2009:   # o vencedor do desempate do 2º lugar fica acima do perdedor (2021)
                ordem_final.aplica_desempates(linhas, p["jogos"], lambda f: f.startswith("Desempate") and "rebaixamento" not in f)
    return _fecha(e, p, linhas, campeao)


def _fecha(e: Edicao, p: dict, linhas: list[dict], campeao: str | None) -> list[dict]:
    """O campeão da lista em 1º; o vice que espera o ok do Guilherme fica o de antes (ESPERA_OK); as posições."""
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # (CO-001, o vice da lista da RSSSF logo abaixo do campeão: as listas do 3º nível não têm vice, VICES vazio)
    # regra da revisão de 25/12/2026: nada que mude campeão ou vice entra sem o ok do Guilherme. Nas edições de ESPERA_OK o
    # conserto está feito, mas o vice continua o de antes (None: a edição continua sem classificação); o vice que a fonte
    # dá vai para o relatório e para as perguntas ao Guilherme
    if e.temporada in ESPERA_OK:
        velho = ESPERA_OK[e.temporada]
        novo = linhas[1]["clube"] if len(linhas) > 1 else ""
        if velho is None:
            p.setdefault("log_espera", []).append(
                f"classificação pela fonte ({len(linhas)} clubes; vice {novo}) fora do pacote até o ok do Guilherme "
                f"(explicacoes.ESPERA_OK, pergunta de 25/12/2026)")
            return []
        if novo != velho and any(r["clube"] == velho for r in linhas):
            v = next(r for r in linhas if r["clube"] == velho)
            linhas.remove(v)
            linhas.insert(1, v)
            p.setdefault("log_espera", []).append(
                f"vice pela fonte: {novo}; fica {velho}, o de antes, até o ok do Guilherme (explicacoes.ESPERA_OK, pergunta "
                f"de 25/12/2026)")
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


def _tabla_anual(e: Edicao, p: dict) -> dict | None:
    """URU3-003, URU3-009: a tabela publicada com o título "Tabla Anual"/"Table Anual" (2011/12 em diante), a última da
    edição com esse título. A RSSSF lê só as linhas com posição ou empatadas com a de cima; as "-." (eliminados depois do
    Apertura, "included unranked") ficam fora dela."""
    if e.ano_inicio < 2009:
        return None
    achada = None
    for tb in p["tabelas"]:
        pag = tb.get("fonte") or ""
        if not pag or pag.startswith("wiki"):
            continue
        ls = linhas_rsssf(pag)
        acima = [x.strip() for x in ls[max(0, tb["t"].linha - 8):tb["t"].linha] if x.strip()]
        if any(re.match(r"(?i)^Tabl[ae] Anual\b", x) for x in acima) and all(r["clube"] for r in tb["linhas"]):
            achada = tb
    if achada is None:
        return None
    # as linhas "-." logo abaixo (sem posição: os eliminados depois do Apertura, ou o Parque del Plata de 2011/12, que desistiu
    # depois dele): ficam em "fora", fora da ordem, com os números (a classificação de 2011/12, sem jogos, precisa delas)
    ls = linhas_rsssf(achada["fonte"])
    rx = re.compile(r"^\s*\S?-\.(\S.*?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(-?\d+)\b")
    fora, i, vistos = [], achada["t"].linha, {r["clube"] for r in achada["linhas"]}
    while i < len(ls) and (ls[i].strip() or i == achada["t"].linha):
        if (m := rx.match(ls[i])) and (c := clube(m.group(1).strip(), e.ano_inicio)) and c not in vistos:
            j, v, e_, d, gp, gc, pts = (int(x) for x in m.groups()[1:])
            fora.append({"pos": None, "nome": m.group(1).strip(), "clube": c, "j": j, "v": v, "e": e_, "d": d, "gp": gp, "gc": gc,
                         "pts": pts, "obs": "sem posição na Tabla Anual (\"-.\")"})
            vistos.add(c)
        i += 1
    return {**achada, "fora": fora}


def _classif_1994(e: Edicao) -> list[dict]:
    """URU3-004 (D-74 A, parte 3b): a classificação de 1994 pelas duas tabelas da Primera C (uru94, linhas 521-542): os 4 da
    Liguilla Final na ordem dela, depois os outros 6 da First Stage na ordem dela. Os números são a soma das duas tabelas
    (a campanha). Antes só a First Stage, lida até a linha do Villa Española, que não tem vitórias, empates e derrotas
    ("[source gives W2 D2 L5 record]", que não fecha com os 5 pontos): faltavam ele, o Huracán e o Parque del Plata."""
    ls = linhas_rsssf("uru94")
    rx = re.compile(r"^\s*(\d+)\.(\S.*?)\s{2,}(\d+)\s+(?:(\d+)\s+(\d+)\s+(\d+)\s+)?(\d+)-\s*(\d+)\s+(\d+)\b")

    def tabela(ini: int, fim: int) -> list[tuple]:
        saida = []
        for i in range(ini, fim):
            if m := rx.match(ls[i]):
                c = clube(m.group(2).strip(), e.ano_inicio)
                assert c, (i, ls[i])
                saida.append((c, *(int(x) if x is not None else None for x in m.groups()[2:])))
        return saida
    assert ls[521].startswith("First Stage") and ls[535].startswith("Liguilla Final"), "uru94 mudou"
    fs, lig = tabela(521, 534), tabela(535, 544)
    assert len(fs) == 10 and len(lig) == 4, (len(fs), len(lig))
    ordem = [c for c, *_ in lig] + [c for c, *_ in fs if c not in {x[0] for x in lig}]
    num = {c: x for c, *x in fs}
    for c, *x in lig:
        num[c] = [a + b if a is not None and b is not None else None for a, b in zip(num[c], x)]
    saida = []
    for c in ordem:
        j, v, e_, d, gp, gc, pts = num[c]
        saida.append({"clube": c, "j": j, "v": v, "e": e_, "d": d, "gp": gp, "gc": gc, "pts": pts, "ajuste": 0 if v is not None else None,
                      "obs": "", "fonte": "RSSSF (uru94: First Stage e Liguilla Final, somadas)" if c in {x[0] for x in lig}
                      else "RSSSF (uru94: First Stage)"})
    return saida


VICES: dict[str, str] = {}
VICES_ES: dict[str, str] = {}   # vice da tabela de temporadas do artigo da Wikipédia es (edições só com o campeão; URU2-002)
REBAIXADOS: dict[str, set[str]] = {}
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao and temporada not in SEM_VICE:   # URU3-005 (2026): vice em aberto, decisão de 25/12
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
        "slug": SLUG, "nome": "Terceira Divisão Uruguaia", "nome_curto": "Uruguaio 3ª div.", "tipo": "liga", "nivel": 3,
        "pais": "URU", "pais_nome": "Uruguai", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Uruguaio 3ª divisão",
        "menu_painel": "Uruguai · 3ª divisão", "do_painel": "da 3ª divisão uruguaia", "o_painel": "a 3ª divisão uruguaia",
        "observacao": "3º nível uruguaio de 1913 a 2026, com o torneio de cada época: División Extra (1913-1941), Divisional "
                      "Intermedia (1942-1971) e Segunda División Amateur e sucessoras (1972 em diante: Primera C, Liga "
                      "Metropolitana Amateur, Segunda Divisional B Amateur, Primera Divisional Amateur, Tercera Divisional). "
                      "Uma edição por título das listas da RSSSF. Jogos de 1996 em diante; antes, só o campeão (1994 com as "
                      "tabelas). Os torneios do interior (OFI) ficam de fora."},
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
                not re.match(r"(Quadrangula|Hexagonal|Octogonal|Pentagona|Triangula|Fase final)", f.split(": ")[-1])
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = {"ligado": {}}   # a ESPN não tem jogos da uru.2 e o ogol só tem a 1ª divisão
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
            # "sem_placar_campo" do CORRIGE: a nota com o placar dado era de outro jogo (1998, uru98:1116; resposta de 29/12/2026)
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of) and not j.get("sem_placar_campo"):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if x and getattr(x, "ambos_perdem", False):   # "both awarded 0-3" (PER2-012, PER3-003, 24/12/2026)
                obs.append("derrota dada aos dois clubes, sem vencedor")
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            nota_j = j.get("nota", x.nota if x else "")   # "nota" do CORRIGE troca a da página (URU3-019, parte 3b)
            if nota_j:
                obs.append(nota_j)
            if j["grupo"] == "Interzonal":
                obs.append("jogo interzonal")
            # "autores" do CORRIGE: o texto dos autores sem as escalações e os cartões que o leitor juntou (1999, parte 3b)
            texto_autores = j.get("autores", x.gols_texto if x else "")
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
                                  obs_pt("; ".join(o for o in obs if o), pid, d["log"])])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in (((r.get("aj_motivo") or   # ajustes_sul (parecer de 23/12/2026)
                                                                   "punição/bônus de pontos (tabela publicada)") if r["ajuste"] else ""),
                                                                   BONUS.get(e.temporada, {}).get(r["clube"], "")) if x)])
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
        # URU3-013 (parte 3b, 25/12/2026): a 2ª fonte é a coluna "Goleador" da Wikipédia em espanhol (campeoes_wiki): o
        # artilheiro entra quando os nomes dela são os da lista "Topscorers" da página da RSSSF (TOPS_RSSSF, temporada inteira)
        # ou os do topo da contagem dos gols com autor (com 95% dos gols com autor); onde não batem, nenhum
        elif (ES_GOL.get(e.temporada) and (e.temporada in TOPS_RSSSF or gols_ed and autor_ed >= 0.95 * gols_ed)):
            if e.temporada in TOPS_RSSSF:
                topo_l = [(jog, clube(ctxt, e.ano_inicio) or ctxt, ng) for jog, ctxt, ng, _ in TOPS_RSSSF[e.temporada]]
                f1 = f"RSSSF (Topscorers, {TOPS_RSSSF[e.temporada][0][3]})"
            else:
                cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
                topo = max(cont.values()) if cont else 0
                topo_l = [(jog, c, ng) for (jog, c), ng in sorted(cont.items()) if ng == topo]
                f1 = "contagem dos gols com autor (RSSSF)"
            if topo_l and _mesmos_nomes([x[0] for x in topo_l], ES_GOL[e.temporada]):
                for jog, c, ng in topo_l:
                    L["artilheiros"].append([e.temporada, jog, c, ng, f"{f1}, conferida com a Wikipédia em espanhol (Primera "
                                                                       f"División Amateur, Ediciones disputadas)"])
            else:
                d["log"].append(f"artilheiro fora (D-75): RSSSF {', '.join(f'{x[0]} {x[2]}' for x in topo_l) or '-'} ({f1}); "
                                f"Wikipédia em espanhol {', '.join(ES_GOL[e.temporada])}")
        # edição
        final = d["final"]
        # sem classificação (edições só com o campeão): o vice da edição ou o da tabela de temporadas da Wikipédia es
        v_lista = (e.vice or VICES_ES.get(e.temporada, "")) if d["campeao"] else e.vice
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else (clube(v_lista, e.ano_inicio) or "" if v_lista else "")
        vice = "" if e.temporada in SEM_VICE else vice
        # URU3-015 (ok do Guilherme em 26/12/2026): o vice das edições só com o campeão (1913-1993) vem só da Wikipédia es
        obs_vice = ("vice só pela Wikipédia em espanhol (" + ("Primera División Amateur de Uruguay, Ediciones disputadas"
                    if e.ano_inicio >= 1972 else "Tercera categoría de fútbol en Uruguay, Títulos por año") +
                    "): a lista da RSSSF não tem vice") if vice and not final and VICES_ES.get(e.temporada) else ""
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos or not p["jogos"] else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["Wikipédia (es)"] if e.wiki else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])),
                             "; ".join(x for x in (e.obs, SEM_VICE.get(e.temporada, ""), obs_vice) if x)])
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes da classificação final (nas edições sem jogos as tabelas ficam de fora da conferência) e campeão e vice das edições
    # sem jogos (só a lista de campeões)
    for d in eds:
        e = d["e"]
        for r in d["final"]:
            if r["clube"] in CLUBES:
                so_tabela[r["clube"]][f"tabela:{r['clube']}"].append(e.ano_inicio)
        for nome_ in (d["camp_txt"], e.vice, VICES_ES.get(e.temporada, "") if not d["final"] else ""):
            if nome_ and (c_ := clube(nome_, e.ano_inicio)):
                so_tabela[c_][f"lista:{nome_}"].append(e.ano_inicio)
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
        L["clubes"].append([c, prov, cid, "URU", "|".join(partes)])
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
    linhas = ["# 3º nível uruguaio — coleta de dados", "",
              "Gerado por `python coleta/uru-3/importar.py`. Pacote em `data/coleta/uru-3/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 16/12/2026):** o 3º nível de cada época, de 1913 a 2026. **Edições:** {n_ed}, uma "
              "por título das listas da RSSSF: División Extra (1913-1941, `uruexchamp.html`; 1925 e 1929 sem torneio), "
              "Divisional Intermedia (1942-1971; 1948 não terminou) e Segunda División Amateur e sucessoras (1972-2026, "
              "`uru3champ.html`: Primera C, Liga Metropolitana Amateur, Segunda Divisional (B) Amateur, Primera Divisional "
              "Amateur em 2021 e Tercera Divisional de 2022 em diante). Calendário europeu de 2007/08 a 2015/16 (a lista põe o "
              "ano do fim).", "",
              f"**Edições sem jogos ({n_sem}):** de 1913 a 1995 (só o campeão; 1994 com as tabelas da Primera C).", "",
              "**Fora do pacote:** os torneios do interior (OFI), a Divisional D e as Divisiones Extra de 1942 em diante (4º "
              "nível) e os playoffs contra a 4ª divisão.", "",
              "**Fontes:** RSSSF: as páginas do 3º nível de 1999 a 2008/09 (`data/coleta/uru-3/rsssf/uru3-*`) e a seção do 3º "
              "nível das páginas anuais em `data/coleta/uru-1/rsssf/` (1994, 1996-1998 e 2009/10 em diante): jogos, fases, "
              "rodadas, datas e autores dos gols; tabelas publicadas (conferência). As listas de campeões dão o campeão.", "",
              "**Clubes:** a identidade segue a uru-2, a uru-copa e a uru-1 (`coleta/uru-3/clubes_uru3.py` encadeia o da uru-2). "
              "\"Huracán\" de 1954 em diante é o Huracán de Paso de la Arena (o Huracán Buceo vem como \"Huracán Buceo\" ou "
              "\"CSyD Huracán\"); \"Italiano\" de 1990 em diante é o Deportivo Italiano (o Sportivo Italiano, campeão de 1985, "
              "vem como \"C.S. Italiano\").", "",
              "**Regras:** o placar é o da RSSSF. A promoção contra a 2ª divisão e os desempates começam por \"Desempate\" e "
              "não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a "
              "partir de 1995.", "",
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
    from campeoes_wiki import edicoes_es, lista as lista_es
    ES_GOL.update({t: x["goleadores"] for t, x in edicoes_es().items() if x["goleadores"]})
    VICES_ES.update({t: v for t, (_c, v) in lista_es().items() if v})
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    # parecer de 23/12/2026, item 1: rebaixados pela Wikipédia (ficha "descendidos") e pela RSSSF ("Relegated:", linhas "-.",
    # regra no texto, nota da tabela), conferidos entre si e com a edição seguinte (rebaixados_sul.py); as divergências vão
    # para o log de cada edição no relatório
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao)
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
