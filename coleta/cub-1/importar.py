"""Junta as fontes da 1ª divisão de Cuba e grava o pacote em data/coleta/cub-1/pacote/ e o relatório em docs/coleta/cub-1.md.

Fonte: RSSSF (lista de campeões cubachamp.html; uma página por temporada, cubaAA.html e cubaAAAA.html: jogos, autores dos
gols e tabelas). Copiado de coleta/pur-1/importar.py em 16/12/2026 (a ESPN não cobre a liga).

Uso: python coleta/cub-1/importar.py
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
from clubes_cub import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS, NAO_REBAIXADOS, NOTAS_CLASSIFICACAO, REBAIXADOS_OUTRAS_FONTES  # noqa: E402
import ler_rsssf  # noqa: E402
from ler_rsssf import VICES_COMO, VICES_PAGINA, campeoes, terceiros  # noqa: E402
import classificacao_comum  # noqa: E402
import nomes_ogol  # noqa: E402
import rsssf_concacaf  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou). Cuba 2022, 2023 e 2025 (CUB1-003, DOM1-002): o Apertura (grupos,
# todos os clubes) e a final dele ficam no nível 0; o Clausura (os classificados do Apertura e do Play-In) decide o título,
# então fica acima: a liga do Clausura 2, a disputa do 3º lugar 4, a final 6; a repescagem ("Play-In" de 2025, para entrar
# no Clausura) fica em 1, abaixo de quem jogou o Clausura. A ordem das fases do pacote também sai daqui (CUB1-010: em 2025
# o Play-In vem antes do Clausura). 1998: o hexagonal final (liga) em 3, abaixo da final.
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 2, "Grupo do rebaixamento": 0, "Segunda fase": 1, "Fase final": 3,
              "Quartas de final": 3, "Semifinal": 4, "Final": 6, "Desempate do título": 6, "Final dos grupos": 4, "Repescagem": 1,
              "Finalíssima": 7, "Triangulares": 4, "Disputa do 3º lugar": 4, "Final do Apertura": 0, "Final do Clausura": 6,
              "Disputa do 3º lugar do Clausura": 4, "Hexagonal final": 3}

# CUB1-005: de 1999/00 a 2001/02 e em 2003 a página não tem todos os jogos (as somas davam clubes com 1 ou 2 jogos e o
# campeão de 2000/01 com 23), mas publica as tabelas completas de cada grupo da 1ª fase e da 2ª fase ("V E1/E2 D": o empate
# ganho nos pênaltis vale 2 pontos e o perdido 1). A classificação é a soma dessas tabelas mais os jogos da fase final
# (semifinais, 3º lugar e final); o ajuste é o que os pênaltis deram. Ordem pela D-02: campeão, vice, os semifinalistas (o
# 3º da lista de campeões antes), os outros da 2ª fase na ordem da tabela dela e os eliminados na 1ª fase pelos pontos, saldo
# e gols pró das tabelas dos grupos. 2003: as tabelas dos grupos da 1ª fase estão incompletas na página (a maioria das
# linhas só com os pontos): os números são os da 2ª fase + fase final, e os eliminados na 1ª fase ficam com o que a tabela
# do grupo dá. (temporada -> (tabelas dos grupos da 1ª fase, tabela da 2ª fase), "página:linha da 1ª linha da tabela")
SOMA_TABELAS: dict[str, tuple[list[str], str]] = {
    "1999/00": (["cuba00:22", "cuba00:29", "cuba00:36", "cuba00:43"], "cuba00:274"),
    "2000/01": (["cuba01:44", "cuba01:51", "cuba01:58", "cuba01:65"], "cuba01:81"),
    "2001/02": (["cuba02:18", "cuba02:25", "cuba02:32", "cuba02:39"], "cuba02:225"),
    "2003": ([], "cuba03a:195"),
}
# 2003: os títulos dos grupos da 1ª fase na página (tabelas com parte das linhas só com os pontos)
GRUPOS_SO_PONTOS: dict[str, tuple[str, list[int]]] = {"2003": ("cuba03a", [156, 162, 168, 174])}
# nota da página sobre o 3º lugar (CUB1-004: 2002/03, "Cienfuegos finished third, presumably after defeating Pinar del Río",
# cuba03 l.504; 2003, "Cienfuegos finished 3rd, presumably after defeating Holguín", cuba03a l.400)
NOTA_TERCEIRO = {"2002/03": "3º lugar pela lista de campeões da RSSSF e pela página (cuba03: \"Cienfuegos finished third, "
                            "presumably after defeating Pinar del Río\"; o jogo não está na página)",
                 "2003": "3º lugar pela lista de campeões da RSSSF e pela página (cuba03a: \"Cienfuegos finished 3rd, "
                         "presumably after defeating Holguín\"; o jogo não está na página)"}
# 1997: só os pontos do hexagonal final (cuba97, "Table of the Final Tournament"), sem os jogos (CUB1-012)
SO_PONTOS: dict[str, tuple[str, str]] = {"1997": ("cuba97", r"^Table of the Final Tournament:?$")}
TERCEIROS: dict[str, list[str]] = {}
# ordem das fases no pacote quando a do NIVEL_FASE não é a das datas (CUB1-010)
ORDEM_FASES: dict[str, list[str]] = {"2025": ["Apertura", "Repescagem", "Final do Apertura", "Clausura",
                                              "Disputa do 3º lugar do Clausura", "Final do Clausura"]}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
# artilheiros (CUB1-013, D-75): só onde duas fontes se conferem, a página da temporada na RSSSF e a Wikipédia es
# (https://es.wikipedia.org/wiki/Campeonato_Nacional_de_F%C3%BAtbol_de_Cuba, coluna "Goleador"; cache da revisão em
# data/cache/revisao/CUB1/es_campeonato.txt). A contagem dos gols com autor (uma fonte só) não entra mais.
_ES = "Wikipédia es (Campeonato Nacional de Fútbol de Cuba, Goleador)"
TOPS: dict[str, list] = {
    "1982": [("Roberto Pereira", "Villa Clara", 8), ("Dagoberto Lara", "Cienfuegos", 8)],
    "1999/00": [("Léster Moré", "Ciego de Ávila", 13)],
    "2000/01": [("Ariel Betancourt", "Villa Clara", 20)],
    "2001/02": [("Ariel Betancourt", "Villa Clara", 17)],
    "2002/03": [("Serguei Prado", "Villa Clara", 22)],
    "2003": [("Léster Moré", "Ciego de Ávila", 32)],
    "2004/05": [("Serguei Prado", "Villa Clara", 17)],
    "2006": [("Alexei Zuaznabar", "Guantánamo", 15)],
    "2009/10": [("Sander Fernández", "Ciego de Ávila", 29)],
    "2014": [("Yoandri Puga", "Villa Clara", 13)],
    # CUB1-013 (reconferência de 24/12): a lista de artilheiros da RSSSF (tablesc/cubatops.html, a que a Wikipédia en cita;
    # baixada pelo revisor, cópia em data/coleta/cub-1/rsssf/cubatops.html) conferida com a Wikipédia es. Ficam de fora
    # 2007/08 (cubatops e es 21, cuba08 e en 22), 1980 (cubatops só Delgado, es Delgado e Núñez), 1938-1940, 1954/55, 1958 e
    # 2011 (sem os gols ou sem a es)
    "1941": [("Juan Tuñas", "Juventud Asturiana", 28)],
    "1944": [("Antonio Dagoberto Vinyets Rojas", "Juventud Asturiana", 12)],
    "1975": [("Ramón Núñez", "Mineros", 9)], "1976": [("Ramón Núñez", "Mineros", 11)], "1977": [("Ramón Núñez", "Mineros", 13)],
    "1978/79": [("Urbano Ankle", "Las Tunas", 14)],
    "1979": [("Carlos Azcuy", "Ciudad de La Habana", 7), ("Regino Delgado", "Villa Clara", 7),
             ("Roberto Pereira", "Villa Clara", 7), ("Ramón Núñez", "Las Tunas", 7)],
    "1981": [("Agustín Pérez", "Camagüey", 8)], "1983": [("Frank Pérez Espinosa", "Cienfuegos", 9)],
    "1984": [("Andrés Roldán", "Cienfuegos", 14)], "1985": [("Roberto Pereira", "Villa Clara", 19)],
    "1986": [("Osvaldo Alonso", "Pinar del Río", 19)], "1987": [("Guillermo Matos", "Cienfuegos", 14)],
    "1988/89": [("Raimundo García", "Pinar del Río", 6), ("Frank Pérez Espinosa", "Cienfuegos", 6)],
    "1989/90": [("Raúl Depestre", "Villa Clara", 7)],
    "1990/91": [("Camilo Kindelán", "Ciudad de La Habana", 5), ("William Sánchez", "Santiago de Cuba", 5)],
    "1991/92": [("Raimundo García", "Pinar del Río", 5)], "1992": [("Ariel Betancourt", "Villa Clara", 8)],
    "1993": [("Reemberto Piedra", "Ciego de Ávila", 5)], "1994": [("Raimundo García", "Pinar del Río", 7)],
    "1995": [("Raimundo García", "Pinar del Río", 4)], "1996": [("Osmín Hernández", "Pinar del Río", 7)],
    "1997": [("Osmín Hernández", "Pinar del Río", 5)], "1998": [("Ariel Betancourt", "Villa Clara", 14)],
    "2005/06": [("Yordanis Tielves", "Matanzas", 11)],
    "2008/09": [("Maikel Celada", "Las Tunas", 16), ("Osmani Montero", "Camagüey", 16)],
    "2012": [("Roberto Linares", "Villa Clara", 12)], "2013": [("Yénier Márquez", "Villa Clara", 16)],
    "2015": [("Sander Fernández", "Ciego de Ávila", 15)], "2016": [("Sander Fernández", "Ciego de Ávila", 16)],
}
# grafia da cubatops quando é outra (a do pacote é a da Wikipédia es)
_GRAFIA_CUBATOPS = {"1944": "Antonio Dagoberto 'Ñico' Vinyets Rojas", "1984": "Andrés Roldán Sr.", "1996": "Osmin Hernández",
                    "1997": "Osmin Hernández", "2013": "Yenier Márquez"}
TOPS_FONTE: dict[str, str] = {
    "1982": f"RSSSF (cuba82, \"Topscorers: Pereira (Villa Clara), Lara (Cienfuegos) 8 goals\") e {_ES}",
    "1999/00": f"RSSSF (cuba00, lista final de artilheiros) e {_ES}",
    "2000/01": f"RSSSF (cuba01, lista depois da final) e {_ES} (a Wikipédia en dá 19, o número da lista da 2ª fase)",
    "2001/02": f"RSSSF (cuba02) e {_ES}",
    "2002/03": f"RSSSF (cuba03) e {_ES}",
    "2003": f"RSSSF (cuba03a) e {_ES}",
    "2004/05": f"RSSSF (cuba04, lista final; \"Serguey Prado\") e {_ES}",
    "2006": f"RSSSF (cuba07) e {_ES} (\"Zuasnábar\")",
    "2009/10": f"RSSSF (cuba2010) e {_ES}",
    "2014": f"RSSSF (cuba2014) e {_ES} (\"Yoandir Puga\")",
}
for _t in TOPS:   # CUB1-013: as temporadas da cubatops
    if _t not in TOPS_FONTE:
        TOPS_FONTE[_t] = ("RSSSF (cubatops, lista de artilheiros" +
                          (f": \"{_GRAFIA_CUBATOPS[_t]}\"" if _t in _GRAFIA_CUBATOPS else "") + f") e {_ES}")


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p", "emp": "emp"}.get(esp, "")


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
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    pontos = lambda v, e_, d: pv * v + e_
    if e.temporada in SOMA_TABELAS:   # CUB1-005
        return _fim(e, p, _soma_tabelas(e, p, campeao, pontos), campeao, clubes)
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
        ls_ = [r for tb in juntas for r in tb["linhas"]]
        if len(juntas) > 1:   # uma tabela só (1982): fica a ordem da página (Provincia La Habana 5º e Camagüey 6º, 11 pontos)
            ls_.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        if juntas:
            pub = {**juntas[0], "linhas": ls_, "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in juntas))}
    linhas = []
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
    elif e.temporada in SO_PONTOS:   # só os pontos da tabela da página (1997, CUB1-012)
        pg, rx = SO_PONTOS[e.temporada]
        linhas = [{**r, "ajuste": None, "fonte": f"RSSSF ({pg}, tabela do hexagonal final, só os pontos)"}
                  for r in classificacao_comum.tabela_so_pontos(ler_rsssf.linhas(pg), 0, 10 ** 6, clube, e.ano_inicio, pg,
                                                                titulo=re.compile(rx))]
    elif e.sem_jogos or e.incompleta:   # sem tabela: só o campeão e o vice (anos sem página e era amadora)
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "",
                               "fonte": (f"RSSSF (o vice é {VICES_COMO[e.temporada]})"
                                         if c != campeao and e.temporada in VICES_PAGINA
                                         else "lista de campeões da RSSSF (cubachamp.html; campeão e vice)")})
    else:
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pontos(x[1], x[2], x[3]),
                           "ajuste": 0, "obs": "", "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    # (nos anos sem jogos a classificação é a tabela do ano; campeão e vice da lista podem não estar nela: entram no topo,
    # sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (cubachamp.html)"}
    if campeao and linhas and not any(r["clube"] == campeao for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(0, sem_campanha(campeao))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista (da RSSSF; da Wikipédia onde ela não tem) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and vice != campeao and linhas and not any(r["clube"] == vice for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(1, sem_campanha(vice))
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    # clube da fase de liga fora da tabela escolhida (revisão de 03/12, SUR1-003)
    classificacao_comum.completar(linhas, clubes, calc, p["tabelas"], p["jogos"], pontos, bool(e.sem_jogos or e.incompleta))
    if not (e.sem_jogos or e.incompleta):   # D-02 (revisão de 03/12): fase alcançada; números de todos os jogos
        linhas = classificacao_comum.d02(linhas, nivel, calc, campeao, vice, p["tabelas"], pontos, p["jogos"])
    return _fim(e, p, linhas, campeao, clubes)


def _soma_tabelas(e: Edicao, p: dict, campeao: str | None, pontos) -> list[dict]:
    """Classificação de SOMA_TABELAS (CUB1-005): soma das tabelas publicadas + jogos da fase final, na ordem da D-02."""
    grupos, segunda = SOMA_TABELAS[e.temporada]
    pag = segunda.split(":")[0]
    tabs = {f"{pag}:{tb.linha}": tb for tb in ler_rsssf.tabelas_texto(pag, 0, 10 ** 6)}
    nome = lambda n: clube(re.sub(r"\s*\([^)]*\)?\s*$", "", n).strip(), e.ano_inicio)
    soma_t: dict[str, list] = {}
    elim: dict[str, dict] = {}
    for chave_t in grupos + [segunda]:
        for r in tabs[chave_t].linhas:
            c = nome(r["nome"])
            assert c, (chave_t, r["nome"])
            x = soma_t.setdefault(c, [0] * 7)
            for k, col in enumerate(("j", "v", "e", "d", "gp", "gc", "pts")):
                x[k] += r[col] or 0
            if chave_t in grupos:
                elim[c] = r
    ordem2 = [nome(r["nome"]) for r in tabs[segunda].linhas]
    if e.temporada in GRUPOS_SO_PONTOS:   # 2003: as linhas dos grupos da 1ª fase, com o que a página dá
        pg, titulos = GRUPOS_SO_PONTOS[e.temporada]
        ls = ler_rsssf.linhas(pg)
        for t0 in titulos:
            for s in ls[t0 + 1:t0 + 6]:
                # linha completa, linha com J V E D e pontos, ou só os pontos (com os jogos antes: "3.Sancti Spíritus  14  19")
                r = rsssf_concacaf.linha_tabela(s) or classificacao_comum._linha_ved(s)
                if not r and (m := re.match(r"^\s*\d{1,2}\.(\S.*?)\s{2,}(\d{1,3})(?:\s+(\d{1,3}))?(?:\s+\[.*)?\s*$", s)):
                    r = {"nome": m.group(1), "j": int(m.group(2)) if m.group(3) else None, "v": None, "e": None, "d": None,
                         "gp": None, "gc": None, "pts": int(m.group(3) or m.group(2))}
                if r and (c := nome(r["nome"])):
                    elim[c] = r
    mata = [j for j in p["jogos"] if j["fase"] in ("Semifinal", "Disputa do 3º lugar", "Final")]
    calc_m = soma(mata, {x for j in mata for x in (j["m"], j["v"])})
    fonte2 = (f"RSSSF ({pag}: tabelas dos grupos da 1ª fase e da 2ª fase + jogos da fase final)" if grupos else
              f"RSSSF ({pag}: tabela da 2ª fase + jogos da fase final; a 1ª fase fica fora dos números: a página só tem "
              "parte dela)")
    linhas = []
    for c in ordem2:
        j_, v, e_, d, gp, gc, pts = soma_t[c]
        m = calc_m.get(c, [0] * 6)
        v, e_, d, gp, gc = v + m[1], e_ + m[2], d + m[3], gp + m[4], gc + m[5]
        pts += pontos(m[1], m[2], m[3])
        linhas.append({"clube": c, "pos_pagina": None, "j": j_ + m[0], "v": v, "e": e_, "d": d, "gp": gp, "gc": gc, "pts": pts,
                       "ajuste": pts - pontos(v, e_, d), "obs": "", "fonte": fonte2 if m[0] else fonte2.split(" + jogos")[0] + ")",
                       "motivo_ajuste": e.pontos_fora and "pontos dos pênaltis nos empates (o ajuste é a diferença para 3 por "
                                                          "vitória e 1 por empate; HON1-005)"})
    resto = []
    for c, r in elim.items():
        if c in ordem2:
            continue
        com_numeros = r.get("v") is not None and r.get("gp") is not None
        resto.append({"clube": c, "pos_pagina": None, "j": r.get("j"), "v": r.get("v"), "e": r.get("e"), "d": r.get("d"),
                      "gp": r.get("gp"), "gc": r.get("gc"), "pts": r.get("pts"),
                      "ajuste": (r["pts"] - pontos(r["v"], r["e"], r["d"])) if com_numeros else None, "obs": "",
                      "fonte": (f"RSSSF ({pag}: tabela do grupo da 1ª fase)" if com_numeros else
                                f"RSSSF ({pag}: tabela do grupo da 1ª fase; a página dá só parte dos números)"),
                      "motivo_ajuste": e.pontos_fora and "pontos dos pênaltis nos empates (o ajuste é a diferença para 3 por "
                                                         "vitória e 1 por empate; HON1-005)"})
    resto.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
    # D-02: campeão e vice (a final), os semifinalistas, o resto da 2ª fase na ordem da tabela, os eliminados na 1ª fase
    finalistas = {x for j in p["jogos"] if j["fase"] == "Final" for x in (j["m"], j["v"])}
    semis = {x for j in p["jogos"] if j["fase"] == "Semifinal" for x in (j["m"], j["v"])}
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) else None
    terc = [clube(x, e.ano_inicio) for x in TERCEIROS.get(e.temporada, [])]
    nv = lambda c: 3 if c == campeao else 2 if c == vice else 1 if c in finalistas | semis else 0
    linhas.sort(key=lambda r: (-nv(r["clube"]), r["clube"] not in terc))   # (sort estável: a ordem da 2ª fase fica)
    return linhas + resto


def _fim(e: Edicao, p: dict, linhas: list[dict], campeao: str | None, clubes: list[str]) -> list[dict]:
    """Final comum da classificação: o 3º da lista de campeões, os rebaixados e as posições."""
    terc = [c for c in (clube(x, e.ano_inicio) for x in TERCEIROS.get(e.temporada, [])) if c]
    if len(terc) == 1 and linhas and campeao:   # 3º da lista (CUB1-004, CUB1-012): sobe para o 3º lugar ou entra sem números
        r = next((r for r in linhas if r["clube"] == terc[0]), None)
        if r is None and (e.sem_jogos or e.incompleta) and len(linhas) >= 2:
            linhas.insert(2, {"clube": terc[0], "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (cubachamp.html; 3º lugar)"})
        elif r is not None and linhas.index(r) > 2:
            linhas.remove(r)
            linhas.insert(2, r)
            r["nota"] = "; ".join(x for x in (r.get("nota"), NOTA_TERCEIRO.get(e.temporada, "3º lugar pela lista de campeões da "
                                                                                                "RSSSF (cubachamp.html)")) if x)
    empatados = set()
    if len(terc) == 2:   # 2013: "Camagüey and La Habana [shared]": os dois em 3º
        empatados = set(terc)
    if e.temporada == "1956":   # os dois semifinalistas eliminados (Deportivo Minas e Juventud Católica de Placetas), 3º empatados (D-02)
        semis = [x for j in p["jogos"] if j["fase"] == "Semifinal" for x in (j["m"], j["v"]) if x not in [r["clube"] for r in linhas]]
        for c in semis:
            linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                           "ajuste": None, "obs": "", "nota": "semifinalista; 3º lugar dividido (D-02)",
                           "fonte": "RSSSF (cuba56: eliminado na semifinal do Torneo Nacional de dezembro de 1955)"})
        empatados = set(semis)
    classificacao_comum.rebaixados_do_ano(linhas, p["tabelas"], e, EDICOES, clube)
    # rebaixados e não rebaixados das listas da liga (um ou vários clubes por edição; quem não está na classificação
    # entra no fim, sem números: revisão de 24/12)
    classificacao_comum.listas_rebaixados(linhas, e, clube, REBAIXADOS_OUTRAS_FONTES, NAO_REBAIXADOS)
    for nome, nota in NOTAS_CLASSIFICACAO.get(e.temporada, []):   # nota da linha (Cienfuegos 2009/10, que voltou pela repescagem)
        r = next(r for r in linhas if r["clube"] == clube(nome, e.ano_inicio))
        r["nota"] = "; ".join(x for x in (r.get("nota"), nota) if x)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.sem_jogos or e.incompleta:   # só a tabela da página: a posição publicada, com os buracos dela (SUR1-001)
        classificacao_comum.posicao_da_pagina(linhas)
    if empatados:   # 3º lugar dividido: a mesma posição para os dois
        ks = [k for k, r in enumerate(linhas) if r["clube"] in empatados]
        for k in ks:
            linhas[k]["pos"] = linhas[ks[0]]["pos"]
        for k in range(ks[-1] + 1, len(linhas)):
            linhas[k]["pos"] = linhas[k - 1]["pos"] + (len(ks) if k == ks[-1] + 1 else 1)
    return linhas


def situacao(r: dict, campeao: str | None, k: int) -> str:
    if r["clube"] == campeao:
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
        "slug": SLUG, "nome": "Campeonato Cubano", "nome_curto": "Cubano", "tipo": "liga", "nivel": 1,
        "pais": "CUB", "pais_nome": "Cuba", "regiao": None, "confederacao": "CONCACAF",
        "rotulo_painel": "Cubano", "menu_painel": "Cuba · 1ª divisão", "do_painel": "do Campeonato Cubano",
        "o_painel": "o Campeonato Cubano",
        "observacao": "Campeonato Nacional de Fútbol de Cuba de 1912 a 2025, uma edição por título, como a lista de campeões "
                      "da RSSSF (107 títulos): clubes até 1977 (quase só o campeão) e seleções das províncias de 1978 em "
                      "diante. O Campeonato Cubano Profesional (1948 a 1956), liga paralela, fica de fora."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    _csv("paises.csv", ["codigo", "nome", "confederacao"], [["CUB", "Cuba", "CONCACAF"]])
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
        if e.temporada in ORDEM_FASES:   # ordem das datas (2025: o Play-In, 5 a 9 de julho, antes da final do Apertura, 12/07)
            ordem_f = sorted(ordem_f, key=lambda f: ORDEM_FASES[e.temporada].index(f) if f in ORDEM_FASES[e.temporada] else 99)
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
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"]), r["fonte"],
                                             classificacao_comum.nota_classificacao(r, situacao(r, d["campeao"], r["pos"]))])
            if r["clube"] in CLUBES and r["fonte"].startswith("lista de campeões"):   # clube só da lista de campeões (1912-1921)
                so_tabela[r["clube"]][f"wikipedia:{r['clube']}"].append(e.ano_inicio)
            elif r["clube"] in CLUBES and r["j"] is None:   # clube só da página, sem jogos (o vice de 1949, CUB1-011)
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
        # artilheiros: lista da RSSSF; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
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
        # (sem a lista: nenhum artilheiro; a contagem dos gols com autor é uma fonte só, contra a D-75; CUB1-013)
        # edição
        final = d["final"]
        vice = next((r["clube"] for r in final if r["pos"] == 2 and not r.get("sem_posicao")), "") if d["campeao"] else ""   # edição sem campeão (2022 Clausura): sem vice
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             (("sem jogos (só a tabela final)" if any(r.get("pts") is not None or r.get("j") is not None for r in final[1:]) else "só o campeão e o vice" if vice else "só o campeão" if d["campeao"] else "sem campeão (só a nota)") if e.sem_jogos else
                              ("jogos incompletos; " if e.incompleta else "") + formato(ordem_f, L["fases"], e.temporada)),
                             d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.hist else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] or e.espn else [])),
                             "; ".join(x for x in (e.obs, e.incompleta and f"jogos incompletos: {e.incompleta}", e.sem_campeao,
                                                   e.pontos_fora and f"pontuação: {e.pontos_fora} (a classificação é a tabela publicada)")
                                       if x)])
        n_tab = 0 if e.sem_jogos or e.incompleta else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # nomes do ogol (escudos; revisão de 03/12, CL4-035 e HON1-007): só quando há calendários em data/cache/ogol-cub-1/
    nomes_ogol.acrescentar(SLUG, clube, usados, nomes_fonte)
    for c in sorted(usados):
        cid, prov, pais_c = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov or None, cid or None, pais_c, "|".join(partes)])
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
    linhas = ["# Campeonato Cubano (Campeonato Nacional de Fútbol) — coleta de dados", "",
              "Gerado por `python coleta/cub-1/importar.py`. Pacote em `data/coleta/cub-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por título, como a lista de campeões da RSSSF (`cubachamp.html`, 107 títulos). "
              "Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo): os clubes de 1912 a 1977 (os anos \"no "
              "championship\", 1946, 1962 e 1971, sem edição) e as seleções das províncias de 1978/79 a 2025 (2019/20 e "
              "2024 abandonados, 2020/21 não disputado, sem edição). Fica de fora o Campeonato Cubano Profesional (1948 a "
              "1956), a liga paralela da 2ª coluna da lista.", "",
              f"**Edições sem jogos ({n_sem}) e com parte dos jogos ({n_inc}):** até 1977 quase só o campeão (1917, 1927, "
              "1930, 1932, 1956 e 1966 a 1970/71 com jogos); de 1978/79 a 1995 o campeão e o vice da lista, menos 1980, 1982 "
              "(só a tabela), 1992 e 1996 (só a final).", "",
              "**Fonte:** RSSSF (`data/coleta/cub-1/rsssf/`). A ESPN não cobre a liga.", "",
              "**Clubes:** nomes e identidades no começo de `coleta/cub-1/clubes_cub.py` (Ciudad de La Habana = La Habana, "
              "a capital; a antiga província de La Habana até 2010 = Provincia de La Habana; Real Iberia; Industriales (Cuba), dos anos 1960 e 1970, e Industriales (1999), separados pela D-111).", "",
              "**Pontos:** 2 por vitória até 1998 e 3 de 1999/00 em diante.", "",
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
    TERCEIROS.update(terceiros())   # 3º da lista (1978/79 em diante)
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
