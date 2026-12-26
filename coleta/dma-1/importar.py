"""Junta as fontes da 1ª divisão de Dominica e grava o pacote em data/coleta/dma-1/pacote/ e o relatório em docs/coleta/dma-1.md.

Fonte: RSSSF (lista de campeões domichamp.html; uma página por temporada, domiAA.html e domiAAAA.html: jogos, autores
dos gols e tabelas). Copiado de coleta/blz-1/importar.py em 22/12/2026 (a ESPN não cobre a liga).

Uso: python coleta/dma-1/importar.py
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
from clubes_dma import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import (CORRIGE, EXPLICACOES, EXTRAS, MANDO_FIXO, NAO_REBAIXADOS, OBS_JOGO,  # noqa: E402
                         REBAIXADOS_OUTRAS_FONTES, SEM_RODADA)
from ler_rsssf import CO_CAMPEOES, VICES_PAGINA, campeoes  # noqa: E402
import classificacao_comum  # noqa: E402
import rsssf_concacaf  # noqa: E402
import nomes_ogol  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Segunda fase": 1, "Fase final": 3,
              "Quartas de final": 3, "Semifinal": 4, "Final": 6, "Desempate do título": 6, "Final dos grupos": 4, "Repescagem": 1,
              "Finalíssima": 7, "Triangulares": 4, "Disputa do 3º lugar": 4,
              "Disputa do 5º ao 8º lugar": 3}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
# edições com parte dos jogos em que a classificação vai pela fase alcançada (como na lca-1)
ORDEM_POR_FASE: set[str] = set()
# tabela da classificação escolhida à mão (página:linha), como na vin-1
TABELA_CLASSIFICACAO: dict[str, str] = {
    "2021": "domi2021:24",   # abandonado: a tabela da parada ("Table at abandonment"), que o leitor marca como parcial
}
# edição só com tabelas (sem jogos) em que a classificação junta várias: a 1ª tabela na ordem dela e, depois, os clubes das
# outras que não estão nela, por pontos, saldo e gols pró (2001/02: a tabela do playoff final e as dos dois grupos)
CLASSIFICACAO_JUNTA: dict[str, list[str]] = {"2001/02": ["domi02:37", "domi02:20", "domi02:27"]}
# artilheiros: nenhum com duas fontes que se conferem (a RSSSF dá 1986 e 2001/02, a Wikipédia en 2023 a 2025, cada um com uma
# fonte só: D-75, DMA1-003)
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}
# topo da tabela final ("Top of Final Table": só os primeiros e, em 2006/07, o 7º e o 8º): esses clubes ficam no alto, com os
# números dela; os outros seguem a tabela do meio do campeonato, com a nota (DMA1-006). Temporada -> "página:linha" da tabela lida
TOPO_FINAL: dict[str, str] = {"2005/06": "domi06:87", "2006/07": "domi07:50"}
# linhas do topo da tabela final que o leitor não lê (só os jogos e os pontos, ou só os jogos): temporada -> [(posição, nome
# na página, jogos, pontos, obs da página, nota)]
TOPO_FINAL_MAO: dict[str, list[tuple]] = {
    "2006/07": [(2, "Fone Shack Bombers United", 14, 29, "", ""),
                (7, "Cable&Wireless Pointe Michel", 14, None, "", ""),
                (8, "ACS Zebbians", 14, None, "Relegated", "1 ponto atrás do 7º (a página: \"[1 pt behind]\")")],
}
NOTA_MEIO: dict[str, str] = {
    "2005/06": ("números da 2ª tabela do meio do campeonato (depois dos jogos de 4 e 5/2/2006): a página dá só os dois primeiros "
                "da tabela final"),
}
# edição em que a página dá só o campeão e o vice da tabela final (a tabela lida é a de outubro, depois de 3 rodadas): a
# classificação é só os dois, sem números (DMA1-006)
SO_CAMPEAO_E_VICE: set[str] = {"2009/10"}
# edição de jogo solto sem tabela em que a classificação vai pelos jogos (1968: só dois clubes jogaram, DMA1-010)
PELOS_JOGOS: dict[str, str] = {"1968": "a página não chama de vice: só dois clubes jogaram a Division I (D-02)"}
# fonte do vice que a lista de campeões não dá (vem da página da temporada; DMA1-012)
FONTE_VICE: dict[str, str] = {
    "1973": "RSSSF (domi73, topo da tabela final)", "1974": "RSSSF (domi74, topo da tabela final)",
    "1998": "RSSSF (domi98, texto da página)", "1999": "RSSSF (domi99, topo da tabela final)",
    "2000": "RSSSF (domi00, topo da tabela)", "2005/06": "RSSSF (domi06, topo da tabela final)",
    "2006/07": "RSSSF (domi07, topo da tabela final)", "2009/10": "RSSSF (domi2010, texto da página: \"Runners-up\")",
    "2013/14": "RSSSF (domi2014, topo da tabela final)",
}
# o Kubuli All Stars com outro nome (D-215, opção A): temporada -> nota da linha dele na classificação e da edição
_D215 = "ligado ao Kubuli All Stars pelo nome da vila (Saint Joseph) e do patrocinador (D-215)"
NOTA_KUBULI: dict[str, str] = {"1987": f"\"Bottlers Saint Joseph\" na página: {_D215}",
                               "1988": f"\"Bottlers Saint Joseph\" na página: {_D215}",
                               "2009/10": f"\"Starrin and Sons St. Joseph\" na página: {_D215}"}
# mando do ogol (o cache da coleta, data/cache/ogol-dma-1/), onde ele tem a edição: a ordem da página não diz quem jogou em
# casa, e o ogol põe cada par uma vez em casa de cada um (DMA1-011; a Dominica News Online confirma o Bath Estate 5-1 Pointe
# Michel de 26/11/2012 "at Poree in Pointe Michel"). Temporada -> id da edição no ogol
MANDO_OGOL: dict[str, str] = {"2012/13": "65759"}
# nomes do ogol que as regras de clubes_dma.py não reconhecem (o ogol de 2012/13)
NOMES_OGOL_MANDO: dict[str, str] = {"Sagicor South East Utd": "South East FC", "Sam Martin": "Pointe Michel FC",
                                    "GB Dublanc": "Dublanc FC"}
_MANDO_NOMINAL = ("mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; "
                  "DMA1-011)")


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p", "emp": "emp"}.get(esp, "")


def _mando_ogol(e: Edicao, p: dict, log: list[str]) -> None:
    """Troca o mando dos jogos que o ogol (cache da coleta) tem ao contrário da ordem da página, com o mesmo par, o placar
    invertido e a data até 2 dias (DMA1-011). O jogo trocado leva a observação (j["obs_mando"])."""
    ed = MANDO_OGOL.get(e.temporada)
    if not ed:
        return
    arq = PACOTE.parent.parent.parent / "cache" / f"ogol-{SLUG}" / f"{ed}.json"
    if not arq.exists():
        log.append(f"mando do ogol: {arq.name} não está no cache; fica a ordem da página")
        return
    fonte = json.loads(arq.read_text(encoding="utf-8"))
    usados: set[str] = set()
    og = lambda nome: NOMES_OGOL_MANDO.get(nome) or clube(nome, e.ano_inicio)
    n = 0
    for j in p["jogos"]:
        x = j["j"]
        if not x or not x.data or x.gm is None or j["esp"] or x.gols_texto:   # (os autores seguem a ordem da página)
            continue
        if (e.temporada, x.texto) in MANDO_FIXO:   # (o mando vem de uma 3ª fonte, a imprensa: RC5-191)
            continue
        dj = outras_fontes._dia(x.data)
        cands = [g for g in fonte if g["id"] not in usados and g["gols_mandante"] is not None and outras_fontes._dia(g["data"])
                 and abs(outras_fontes._dia(g["data"]) - dj) <= 2
                 and og(g["mandante"]) == j["v"] and og(g["visitante"]) == j["m"]
                 and (g["gols_mandante"], g["gols_visitante"]) == (x.gv, x.gm)]
        if len(cands) != 1:
            continue
        usados.add(cands[0]["id"])
        j["obs_mando"] = (f"mando do ogol ({cands[0]['mandante']} em casa, {cands[0]['url']}); a página põe o {j['m']} primeiro "
                          "(DMA1-011)")
        j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
        x.mandante, x.visitante, x.gm, x.gv = x.visitante, x.mandante, x.gv, x.gm
        x.pen_m, x.pen_v = x.pen_v, x.pen_m
        if x.gm_of is not None:
            x.gm_of, x.gv_of = x.gv_of, x.gm_of
        n += 1
    log.append(f"mando do ogol (edição {ed}, cache da coleta): {n} jogos com o mando trocado em relação à ordem da página (DMA1-011)")


_MESES = {m: k for k, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"), 1)}


def data_provavel(e: Edicao, texto: str) -> str:
    """Jogo sem data debaixo de um colchete com interrogação ("[Sep 16?]"): a data incerta não vale (RC5-059) e vai para a
    observação como data provável (DMA1-007)."""
    from ler_rsssf import linhas as _ls_pagina
    if not texto.startswith("domi") or ":" not in texto:
        return ""
    pg, lin = texto.split(":", 1)
    ls = _ls_pagina(pg)
    for k in range(int(lin) - 1, max(-1, int(lin) - 15), -1):
        s = ls[k].strip()
        if m := re.fullmatch(r"\[([A-Z][a-z]{2})\s+(\d{1,2})\?\]", s):
            mes = _MESES.get(m.group(1))
            if not mes:
                return ""
            ano = e.ano_inicio if e.ano_fim == e.ano_inicio or mes >= 7 else e.ano_fim
            return (f"data provável {int(m.group(2)):02d}/{mes:02d}/{ano} (a página: \"{s}\"; a data com interrogação não vale, "
                    "RC5-059)")
        if not s or (s.startswith("[") and not ls[k].startswith("  ")):   # linha em branco ou outra data: acabou o bloco
            return ""
    return ""


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    _mando_ogol(e, p, log)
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
    # campeão pela lista da RSSSF (hondchamp.html)
    camp_txt = "" if e.sem_campeao else (e.campeao_rsssf or cps.get(e.temporada, "") or WIKI.get(e.temporada, ""))
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    co = clube(CO_CAMPEOES[e.temporada], e.ano_inicio) if e.temporada in CO_CAMPEOES else None
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt, "co_campeao": co,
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
        # uma tabela só, ou uma cortada em partes seguidas (a numeração continua): a ordem publicada, sem contar o gol em branco
        # como 0 (RC5-189, 1972, como o BRB1-004); tabelas de grupos diferentes: por pontos, saldo e gols pró
        juntas_pg = sorted(juntas, key=lambda tb: tb["t"].linha)
        seguidas = all(a["fonte"] == b["fonte"] and b["linhas"][0].get("pos") == (a["linhas"][-1].get("pos") or 0) + 1
                       for a, b in zip(juntas_pg, juntas_pg[1:]))
        ls_ = [r for tb in (juntas_pg if seguidas else juntas) for r in tb["linhas"]]
        if not seguidas:
            ls_.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        if juntas:
            pub = {**juntas[0], "linhas": ls_, "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in juntas))}
    if e.temporada in TABELA_CLASSIFICACAO:
        pub = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == TABELA_CLASSIFICACAO[e.temporada])
    if e.temporada in CLASSIFICACAO_JUNTA:
        tbs = [next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == x) for x in CLASSIFICACAO_JUNTA[e.temporada]]
        resto, vistos = [], {r["clube"] for r in tbs[0]["linhas"]}
        for tb in tbs[1:]:
            resto += [r for r in tb["linhas"] if r["clube"] not in vistos]
            vistos |= {r["clube"] for r in tb["linhas"]}
        resto.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        pub = {**tbs[0], "linhas": tbs[0]["linhas"] + [{**r, "pos": None} for r in resto],
               "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in tbs))}
    if e.sem_jogos or e.incompleta:   # tabela final só com pontos (1999: "1.Roots Alley Ballers  32"; como na cuw-1, CUW1-005)
        from ler_rsssf import linhas as _ls_pagina
        for pg, ini, fim in list(e.trechos) + list(e.tabelas):
            sp = classificacao_comum.tabela_so_pontos(_ls_pagina(pg), ini or 0, fim or 10 ** 6, clube, e.ano_inicio, pg,
                                                      re.compile(r"^((Final |Top Final )?Table\b.*|Final Standings|Final Ranking):?\s*$", re.I))
            if sp and (pub is None or max(r["j"] or 0 for r in sp) > max(r["j"] or 0 for r in pub["linhas"])):
                pub = {"linhas": sp, "fonte": pg}
                break
    linhas = []
    if e.temporada in SO_CAMPEAO_E_VICE:   # só o campeão e o vice da página, sem a tabela de outro momento (DMA1-006)
        pub = None
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            # 1974 (pontos_fora): o ajuste é o que os pênaltis dos empates deram além de 1 ponto por empate (HON1-005)
            ajuste = (None if None in (r["v"], r["e"], r["d"], r["pts"])
                      else r["pts"] - pontos(r["v"], r["e"], r["d"]))
            linhas.append({"clube": r["clube"], "pos_pagina": r.get("pos"), "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": ajuste, "obs": r.get("obs", ""),
                           "motivo_ajuste": e.pontos_fora and ("pontos dos pênaltis nos empates (o ajuste é a diferença para "
                                                               f"{pv} por vitória e 1 por empate; HON1-005)"),
                           "fonte": f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    elif (e.sem_jogos or e.incompleta) and e.temporada not in PELOS_JOGOS:   # sem tabela: só o campeão e o vice
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "",
                               "fonte": (FONTE_VICE.get(e.temporada, "RSSSF (página da temporada)")
                                         if c != campeao and e.temporada in VICES_PAGINA
                                         else "lista de campeões da RSSSF (domichamp.html)")})
    else:
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pontos(x[1], x[2], x[3]),
                           "ajuste": 0, "obs": "", "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
            if e.temporada in PELOS_JOGOS:   # (1968: o único jogo da edição)
                linhas[-1]["fonte"] = "calculada (o único jogo da edição, na página da temporada)"
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    # (nos anos sem jogos a classificação é a tabela do ano; campeão e vice da lista podem não estar nela: entram no topo,
    # sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (domichamp.html)"}
    if campeao and linhas and not any(r["clube"] == campeao for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(0, sem_campanha(campeao))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista (da RSSSF; da Wikipédia onde ela não tem) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and vice != campeao and linhas and not any(r["clube"] == vice for r in linhas) and (e.sem_jogos or e.incompleta):
        # (o vice vem da página da temporada: a lista de campeões não dá vices; DMA1-012)
        linhas.insert(1, {**sem_campanha(vice), "fonte": FONTE_VICE.get(e.temporada, "RSSSF (página da temporada)")})
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    # topo da tabela final (DMA1-006): os clubes dele no alto, com os números dele; os outros com a nota da tabela do meio
    if e.temporada in TOPO_FINAL:
        tb = next(tb for tb in p["tabelas"] if f'{tb["fonte"]}:{tb["t"].linha}' == TOPO_FINAL[e.temporada])
        pg = TOPO_FINAL[e.temporada].split(":")[0]
        topo = [(r["pos"], r["clube"], {k: r[k] for k in ("j", "v", "e", "d", "gp", "gc", "pts")}, r.get("obs") or "", "")
                for r in tb["linhas"]]
        for pos, nome, j_, pts, obs_p, nota in TOPO_FINAL_MAO.get(e.temporada, []):
            topo.append((pos, clube(nome, e.ano_inicio), {"j": j_, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                                                          "pts": pts}, obs_p, nota))
        cima = []
        for pos, c, nums, obs_p, nota in sorted(topo, key=lambda x: x[0]):
            r = next((r for r in linhas if r["clube"] == c), None)
            if r is None:
                r = sem_campanha(c)
            else:
                linhas.remove(r)
            r.update(nums)
            r.update({"pos_pagina": pos, "ajuste": None if None in (nums["v"], nums["e"], nums["d"], nums["pts"]) else
                      nums["pts"] - pontos(nums["v"], nums["e"], nums["d"]),
                      "obs": obs_p if obs_p != "Champions" else "", "fonte": f"RSSSF ({pg}, topo da tabela final)"})
            if nota:
                r["nota"] = nota
            cima.append(r)
        if NOTA_MEIO.get(e.temporada):
            for r in linhas:
                if r["j"] is not None:
                    r["nota"] = NOTA_MEIO[e.temporada]
        linhas[:0] = cima
    if e.temporada in PELOS_JOGOS and len(linhas) > 1:
        linhas[1]["nota"] = PELOS_JOGOS[e.temporada]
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
    # (1987: a linha do campeão na tabela só com pontos traz J V E D e os pontos e não é lida por ela: os números vêm da
    # tabela lida pelo leitor próprio, da mesma página)
    for r in linhas:
        if r["clube"] == "Kubuli All Stars" and e.temporada in NOTA_KUBULI:   # D-215 (opção A)
            r["nota"] = "; ".join(x for x in (r.get("nota"), NOTA_KUBULI[e.temporada]) if x)
        if r["j"] is None and e.temporada not in SO_CAMPEAO_E_VICE:
            x = next((x for tb in p["tabelas"] for x in tb["linhas"] if x["clube"] == r["clube"] and x["j"] is not None), None)
            if x:
                r.update({k: x[k] for k in ("j", "v", "e", "d", "gp", "gc", "pts")})
    # título dividido (D-07): o co-campeão logo abaixo do campeão
    co = clube(CO_CAMPEOES[e.temporada], e.ano_inicio) if e.temporada in CO_CAMPEOES else None
    if co and linhas and not any(r["clube"] == co for r in linhas):
        linhas.insert(1, {**sem_campanha(co), "fonte": "lista de campeões da RSSSF (domichamp.html; título dividido)"})
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.sem_jogos or e.incompleta:   # só a tabela da página: a posição publicada, com os buracos dela (SUR1-001)
        classificacao_comum.posicao_da_pagina(linhas)
    return linhas


def situacao(r: dict, campeao: str | None, k: int, co: str | None = None) -> str:
    if r["clube"] in (campeao, co) and r["clube"]:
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
        "slug": SLUG, "nome": "Campeonato Dominiquense", "nome_curto": "Dominiquense", "tipo": "liga", "nivel": 1,
        "pais": "DMA", "pais_nome": "Dominica", "regiao": None, "confederacao": "CONCACAF",
        "rotulo_painel": "Dominiquense", "menu_painel": "Dominica · 1ª divisão", "do_painel": "do Campeonato Dominiquense",
        "o_painel": "o Campeonato Dominiquense",
        "observacao": "Liga nacional de Dominica (Division I até 1987; Premier League depois) de 1958 a 2026, uma edição por "
                      "título da lista de campeões da RSSSF (59 títulos; 1985 dividido entre Kensborough United e Harlem "
                      "Bombers), e 1975, 2017/18 e 2021, abandonados sem campeão. Até 2011/12 quase só o campeão, a tabela ou "
                      "os jogos conhecidos; de 2012/13 em diante os jogos rodada a rodada das páginas da RSSSF."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    _csv("paises.csv", ["codigo", "nome", "confederacao"], [["DMA", "Dominica", "CONCACAF"]])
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
            if j.get("obs_mando"):
                obs.append(j["obs_mando"])
            if x and (e.temporada, x.texto) in OBS_JOGO:
                obs.append(OBS_JOGO[(e.temporada, x.texto)])
            if x and not x.data and "data provável" not in x.nota + x.intervalo and (dp := data_provavel(e, x.texto)):   # (D-246: o leitor comum já dá o dia)
                obs.append(dp)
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
            if x and (e.temporada, x.texto) in SEM_RODADA:   # a rodada do cabeçalho de cima não é a deste jogo (DMA1-008)
                rodada = None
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
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"] - (1 if d["co_campeao"] else 0), d["co_campeao"]), r["fonte"],
                                             classificacao_comum.nota_classificacao(r, situacao(r, d["campeao"], r["pos"] - (1 if d["co_campeao"] else 0), d["co_campeao"]))])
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
        vice = next((r["clube"] for r in final if r["pos"] == 2 + (1 if d["co_campeao"] else 0) and not r.get("sem_posicao")), "") if d["campeao"] else ""   # edição sem campeão (2022 Clausura): sem vice
        # (edição só com a tabela, sem jogos: os clubes são os da tabela; 1987 dava 1, DMA1-012)
        n_clubes = max(len(d["clubes"]), sum(1 for r in final if r.get("j") is not None or r.get("pts") is not None)) \
            if e.sem_jogos else len(d["clubes"])
        obs_ed = [e.obs, e.incompleta and f"jogos incompletos: {e.incompleta}", e.sem_campeao,
                  e.pontos_fora and f"pontuação: {e.pontos_fora} (a classificação é a tabela publicada)",
                  NOTA_KUBULI.get(e.temporada, ""),
                  (f"mando do ogol onde ele tem o jogo (edição {MANDO_OGOL[e.temporada]}; DMA1-011); mesmo assim nominal (o ogol repete o mando em 23 pares; jogos em campo neutro; RC5-191)" if e.temporada in MANDO_OGOL
                   else _MANDO_NOMINAL if n else "")]
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes, e.pontos_vitoria,
                             (("sem jogos (só a tabela final)" if any(r.get("pts") is not None or r.get("j") is not None for r in final[1:]) else "só o campeão e o vice" if vice else "só o campeão" if d["campeao"] else "sem campeão (só a nota)") if e.sem_jogos else
                              ("jogos incompletos; " if e.incompleta else "") + formato(ordem_f, L["fases"], e.temporada)),
                             d["campeao"] or "", vice, d["co_campeao"] or "",
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.hist else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] or e.espn else [])),
                             "; ".join(x for x in obs_ed if x)])
        n_tab = 0 if e.sem_jogos or e.incompleta else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # nomes do ogol (escudos; revisão de 03/12, CL4-035 e HON1-007): só quando há calendários em data/cache/ogol-dma-1/
    nomes_ogol.acrescentar(SLUG, clube, usados, nomes_fonte)
    for c in sorted(usados):
        cid, prov, pais_c = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov or None, cid or None, pais_c, "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao", "vice", "co_campeao",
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
    linhas = ["# Campeonato Dominiquense (liga nacional de Dominica) — coleta de dados", "",
              "Gerado por `python coleta/dma-1/importar.py`. Pacote em `data/coleta/dma-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por título da liga nacional, como a lista de campeões da RSSSF (`domichamp.html`, 59 "
              "títulos de 1958 a 2026; 1985 dividido entre Kensborough United e Harlem Bombers, D-07), e 1975, 2017/18 e 2021, "
              "abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A). \"Division I\" até 1987 e "
              "\"Premier League\"/\"Premiere Division\" depois: o mesmo campeonato. O ano da lista é o ano em que a temporada "
              "termina; aqui a temporada leva o nome da página (\"2001/02\" é o \"2002\" da lista, \"2009/10\" é o "
              "\"2010\"; 2009 e 2009/10 são temporadas diferentes; \"2020\" é a página \"2019/20\", jogada em 2020). Ficam "
              "de fora os anos \"unknown\" (1950-57, 1960, 1982, 1984, 1990), 2022 (\"not held\": só a Patrick John's Cup), "
              "1980 e 2010/11 (fora da lista), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas "
              "comunitárias e os playoffs de acesso e rebaixamento.", "",
              f"**Edições sem jogos ({n_sem}) e com parte dos jogos ({n_inc}):** sem página, só o campeão: 1961, 1981, 1983, "
              "1985, 1989 e 1991 a 1996; página só com o campeão: 1958, 1959, 1976, 1998, 2003/04 e 2007/08; só a tabela: "
              "1987, 1997, 2001 e 2001/02 (grupos e playoff final). Com parte dos jogos: os \"Known results\" de 1963 a 1979 "
              "(1966 é completo), os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, "
              "2009, 2009/10, 2011/12 e 2013/14.", "",
              "**Fonte:** RSSSF (`data/coleta/dma-1/rsssf/`). A ESPN não cobre a liga.", "",
              "**Clubes:** nomes e identidades no começo de `coleta/dma-1/clubes_dma.py` (Harlem United = Harlem Rovers = Harlem "
              "Bombers; Cedar United = Thunderbirds = Domfruit Rovers; Combermere SC = LIAT = Emeralds; Kensborough United = "
              "Antilles/RIC Kensbro; Bath Estate FC = Centre Bath Estate; Dublanc FC = Dublanc Strikers; South East FC = Sagicor "
              "South East; Portsmouth Bombers = Northern Concrete & Steel/LA Enterprises Bombers...).", "",
              "**Pontos:** 2 por vitória até 1979; 3 de 1987 em diante (de 1980 a 1986 não há tabela).", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | {d['campeao']}{' e ' + d['co_campeao'] if d['co_campeao'] else ''} | "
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
