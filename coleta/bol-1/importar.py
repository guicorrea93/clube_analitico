"""Junta as fontes da 1ª divisão boliviana e grava o pacote em data/coleta/bol-1/pacote/ e o relatório em docs/coleta/bol-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): base de jogos, fases, grupos, rodadas, datas e autores dos gols de 1971, 1977 e 1992 em diante; as
  tabelas das páginas e as tabelas finais de bolhist.html (1950-1990) são a conferência e, nos anos sem jogos, a
  classificação. A lista de campeões (bolchamp.html) traz campeão e vice (vice só até 1976); a de artilheiros, boltops.html
  (1977-2005).
- Wikipédia em espanhol (wikipedia_jogos.py): jogos de 1950, 1953, 1990 e 1991 e das fases finais de outros anos.
- ESPN (liga bol.1, 2005 em diante): hora, estádio, público, gols com minuto e cartões.
- Wikipédia em inglês (campeoes_wiki.py): segunda fonte do campeão, fonte do vice de 1977 em diante e dos artilheiros fora
  da lista da RSSSF.

Uso: python coleta/bol-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import ordem_final  # noqa: E402
import outras_fontes  # noqa: E402
from clubes_bol import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes  # noqa: E402
from rsssf_sul import chave, nota_intervalo  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Desempate do vice": 5, "Final do Octogonal": 5, "Semifinal do Apertura": 0, "Final do Apertura": 0,
              "Final do Apertura - jogo extra": 0, "Desempate do rebaixamento (contra a 2ª divisão)": 0, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1, "Segunda fase": 1,
              "Quadrangulares semifinais": 4, "Pentagonais": 3, "Triangulares": 4, "Hexagonal final": 5, "Octogonal final": 5,
              "Quadrangular final": 6, "Finalísima": 6,
              "Terceira fase": 1, "Nacional": 2, "Oitavas de final": 3, "Quartas de final": 4,
              "Desempate da tabela anual": 1, "Fase final": 2, "Semifinal": 5, "Final": 6, "Desempate do título": 6,
              "Liguillas": 1, "Liguillas do Apertura": 0, "Liguillas do Clausura": 0, "Hexagonal 2": 1,
              "Triangular do 2º lugar": 1}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p"}.get(esp, "")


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
    # RC5-137 (26/12/2026): os jogos das fases "Desempate ..." ficam fora dos números da campanha (plano de coleta,
    # "Desempate fora da tabela"; como a par-2, PAR2-006); a ordem entre os empatados continua decidida por eles
    # (ordena_desempates)
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (ecuachamp.html); sem ela, pela Wikipédia
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "") or WIKI.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    if e.temporada in VICE_DECIDIDO:   # D-55 (04/12/2026): vice decidido pelo Guilherme, com o motivo na observação
        VICES[e.temporada], OBS_VICE[e.temporada] = VICE_DECIDIDO[e.temporada]
    # D-54 A (04/12/2026; BOL1-002, BOL1-010): de 1977 a 1999 o vice é o finalista que perdeu; o "subcampeón" da FBF (2º
    # representante na Libertadores, da Wikipédia em espanhol), quando é outro, vai para a observação do vice
    if 1977 <= e.ano_inicio <= 1999 and campeao:
        fin = [j for j in p["jogos"] if j["fase"] == "Final" and j["gm"] is not None]
        # a série decisiva é a do último jogo (1991: a "Final" tem também a do Apertura, Bolívar x San José)
        ult = max(fin, key=lambda j: (j["j"].data or "") if j.get("j") else "", default=None)
        vp = ordem_final.vencedor([j for j in fin if {j["m"], j["v"]} == {ult["m"], ult["v"]}]) if ult else None
        if vp and campeao in vp:
            perdeu = vp[1] if vp[0] == campeao else vp[0]
            fbf = clube(VICES_ES.get(e.temporada, ""), e.ano_inicio) if VICES_ES.get(e.temporada) else None
            if fbf and fbf != perdeu:
                OBS_VICE[e.temporada] = f"vice = finalista (D-54); a FBF deu o subcampeonato a {fbf} (Wikipédia em espanhol)"
                log.append(f"vice: finalista {perdeu}; subcampeón da FBF: {fbf} (D-54)")
            VICES[e.temporada] = perdeu
        elif not fin and VICES.get(e.temporada):
            # BOL1-010 (resto, 25/12/2026): edição sem os jogos da final (1981 e 1984, só a tabela final): o vice é o
            # finalista da lista (RSSSF bolhist e Wikipédia en), que fica; o "subcampeón" da FBF, quando é outro, vai para a
            # observação, como nos anos com jogos (es_campeoes.txt: 1981 The Strongest, 1984 Oriente Petrolero)
            vl = clube(VICES[e.temporada], e.ano_inicio)
            fbf = clube(VICES_ES.get(e.temporada, ""), e.ano_inicio) if VICES_ES.get(e.temporada) else None
            if vl and fbf and fbf != vl and e.temporada not in OBS_VICE:
                OBS_VICE[e.temporada] = (f"vice = finalista (D-54; pela lista: a edição não tem os jogos da final); a FBF deu o "
                                         f"subcampeonato a {fbf} (Wikipédia em espanhol)")
                log.append(f"vice: finalista {vl} (lista); subcampeón da FBF: {fbf} (D-54)")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def artilheiros_rsssf() -> dict[str, list[tuple[str, str, int]]]:
    """boltops.html: temporada -> [(jogador, clube como na página, gols)], de 1977 a 2005; empate na artilharia vem em linhas
    seguidas sem o ano; 2003 e 2004 têm "Ap" e "Cl"; "2005" é o Adecuación 2005. Colunas: ano, jogador com a nacionalidade
    entre parênteses ("Jesús REYNALDO (Bol.)"), clube e gols."""
    from ler_rsssf import linhas
    saida: dict[str, list] = defaultdict(list)
    ano, tor = None, ""
    for l in linhas("boltops"):
        if l.strip().startswith("Bolivia - All-time"):
            break
        # "1977    Jesús REYNALDO (Bol.)           Bolívar                  28"; "     Cl Miguel MERCADO (Bol.)  Bolívar  18"
        m = re.match(r"^(\d{4})?\s*(Ap|Cl)?\s+(\S.*?)\s+\([A-Z][a-z]{2}\.\)\s+(\S.*?)\s+(\d{1,2})\s*$", l)
        if not m:
            continue
        if m.group(1):
            ano, tor = m.group(1), " Adecuación" if m.group(1) == "2005" else ""
        if m.group(2):
            tor = {"Ap": " Apertura", "Cl": " Clausura"}[m.group(2)]
        if not ano:
            continue
        cap = lambda p: (p[0] + p[1:].capitalize()) if p[0] in "\"'(" else p.capitalize()
        jog = " ".join(cap(p) if p.isupper() and len(p) > 1 else p for p in m.group(3).split())
        saida[ano + tor].append((jog, m.group(4).strip(), int(m.group(5))))
    return saida


# BOL1-001 (04/12/2026): 1994 só tem as tabelas de cada fase (ids "página:linha") e os jogos das finais do Apertura: os
# números são a soma das tabelas e desses jogos (sem a promoção contra a 2ª divisão); a ordem é a do "Championship Playoff"
# (a última tabela), depois os pontos somados
SOMA_TABELAS = {"1994": ["bol94:16", "bol94:25", "bol94:65", "bol94:78", "bol94:88"]}


def _soma_tabelas(e: Edicao, p: dict, pv: int, campeao: str | None) -> list[dict]:
    por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in p["tabelas"]}
    ids = [k for k in SOMA_TABELAS[e.temporada] if k in por_id]
    soma: dict[str, list[int]] = defaultdict(lambda: [0] * 6)
    for k in ids:
        for r in por_id[k]["linhas"]:
            if r["clube"]:
                for n, c in enumerate(("j", "v", "e", "d", "gp", "gc")):
                    soma[r["clube"]][n] += r[c] or 0
    fora_da_soma = {"Desempate do rebaixamento (contra a 2ª divisão)"}
    for c, x in conferir_soma(p, fora_da_soma, set(soma)).items():
        for n in range(6):
            soma[c][n] += x[n]
    ordem = [r["clube"] for r in por_id[ids[-1]]["linhas"] if r["clube"]] if ids else []
    linhas = [{"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2],
               "ajuste": 0, "obs": "", "fonte": "RSSSF (soma das tabelas de cada fase e das finais do Apertura: " +
               ", ".join(ids) + ")"} for c, x in soma.items()]
    linhas.sort(key=lambda r: (r["clube"] != campeao, ordem.index(r["clube"]) if r["clube"] in ordem else 99, -r["pts"],
                               -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


def conferir_soma(p: dict, fora: set[str], clubes: set[str]) -> dict[str, list[int]]:
    """Campanha nos jogos que as tabelas não contam (finais do Apertura de 1994)."""
    return soma([j for j in p["jogos"] if j["fase"] not in fora and j["fase"] in (
        "Semifinal do Apertura", "Final do Apertura", "Final do Apertura - jogo extra")], clubes)


def ordena_desempates(linhas: list[dict], jogos: list[dict], nivel: dict, pts_de, pv: int, fases: dict | None = None) -> None:
    """RC5-137 (26/12/2026): os jogos das fases "Desempate ..." ficam fora dos números da campanha (plano de coleta,
    "Desempate fora da tabela"), mas a ordem entre os clubes empatados continua decidida por eles. Cada desempate (os
    clubes ligados pelos jogos de uma fase "Desempate ...") só mexe na ordem quando todos os clubes estão na classificação,
    no mesmo nível de fase e empatados: com os mesmos pontos da ordenação (pts_de(linha)) ou com os mesmos pontos na fase
    de liga mais alta do nível deles (fases, de ordem_final.ordem_fases: o grupo final de 1964 da arg-2). Aí eles trocam
    de lugar entre si, nas mesmas posições, pela ordem do desempate: entre dois, o vencedor da série (ordem_final.vencedor;
    com 3 jogos ou mais, o jogo extra decide); entre três ou mais, os pontos nos jogos do desempate (empate neles: a ordem
    de antes, porque o desempate só decidiu a vaga). O desempate entre clubes de pontos diferentes (rebaixamento por
    promédio, vaga de uma fase ou de outra tabela) e a promoção contra a 1ª divisão (o clube de lá não está na
    classificação) não mexem na ordem.
    Cópia local (bol-1, ven-1, arg-2, col-2, uru-2); o lugar certo é o ordem_final.py do código comum."""
    por_fase: dict[str, list[dict]] = defaultdict(list)
    for j in jogos:
        if ordem_final.eh_desempate(j["fase"]) and j["m"] and j["v"] and j["m"] != j["v"]:
            por_fase[j["fase"]].append(j)
    fases = fases or {}

    def empatados(cs: set[str], idx: dict) -> bool:
        if len({nivel[c] for c in cs}) > 1:
            return False
        pts = {pts_de(linhas[idx[c]]) for c in cs}
        if len(pts) == 1 and None not in pts:
            return True
        fs = [fases.get(c) for c in cs]
        return all(f and f[0] == nivel[c] for f, c in zip(fs, cs)) and len({(f[0], f[2]) for f in fs}) == 1

    for f in sorted(por_fase, key=lambda f: min(k for k, j in enumerate(jogos) if j["fase"] == f)):
        js = por_fase[f]
        comps: list[set[str]] = []   # clubes ligados pelos jogos da fase (dois desempates com o mesmo nome no ano)
        for j in js:
            par = {j["m"], j["v"]}
            juntos = [c for c in comps if c & par]
            novo = set().union(par, *juntos)
            comps = [c for c in comps if not c & par] + [novo]
        for cs in comps:
            idx = {r["clube"]: k for k, r in enumerate(linhas)}
            if any(c not in idx for c in cs) or not empatados(cs, idx):
                continue
            jc = [j for j in js if j["m"] in cs]
            if len(cs) == 2:
                vp = (ordem_final.vencedor(jc[-1:]) if len(jc) >= 3 else None) or ordem_final.vencedor(jc)
                if not vp:
                    continue
                ordem = list(vp)
            else:
                t = ordem_final._tabela_jogos(jc, pv)
                ordem = sorted(cs, key=lambda c: (-t[c][0], idx[c]))
            vagas = sorted(idx[c] for c in cs)
            novas = [linhas[idx[c]] for c in ordem]
            for k, r in zip(vagas, novas):
                linhas[k] = r


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final pela D-02 (ordem_final; BOL1-009, 04/12/2026): a tabela publicada só quando traz todos os
    clubes, fecha com os jogos e tem todos os jogos da edição (a "Aggregate Table"); senão, calculada com todos os jogos
    (campeão e vice; fase alcançada; ordem da fase final de liga; pontos da campanha). O campeão da lista oficial fica
    em 1º."""
    pv = e.pontos_vitoria
    pontos = lambda v, e_, d: pv * v + e_
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.temporada in SOMA_TABELAS:   # BOL1-001: só tabelas e as finais do Apertura: soma de tudo, na ordem do título
        return _soma_tabelas(e, p, pv, campeao)
    if e.sem_jogos or e.incompleta:   # sem jogos ou com parte deles: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
    linhas = []
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            ajuste = None if None in (r["v"], r["e"], r["d"], r["pts"]) else r["pts"] - pontos(r["v"], r["e"], r["d"])
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": ajuste, "obs": r.get("obs", ""),
                           "fonte": f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
        # RC5-137: entre os empatados na tabela publicada, a ordem do desempate (1953 da uru-2: Progreso vice pelo
        # triangular; 2013/14 da arg-2: Independiente acima do Huracán)
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv)
    elif e.sem_jogos or e.incompleta:   # sem tabela: só o campeão e o vice (1960, 1961, 1963, 1964)
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "", "fonte": "lista de campeões da Wikipédia em inglês (campeão e vice)"})
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pontos(x[1], x[2], x[3]),
                           "ajuste": 0, "obs": notas.get(c, ""), "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"]))
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv, fases)   # RC5-137
    # (Bolívia: nos anos sem jogos a classificação é a maior tabela do ano, quase sempre a 1ª fase; campeão e vice da lista
    # podem não estar nela: entram no topo, sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões (RSSSF e Wikipédia)"}
    if campeao and linhas and not any(r["clube"] == campeao for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(0, sem_campanha(campeao))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista (da RSSSF até 1976; da Wikipédia depois) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) and campeao and \
        not (pub and not (e.sem_jogos or e.incompleta)) else None   # com a tabela da página, vale a ordem dela
    if vice and vice != campeao and linhas and not any(r["clube"] == vice for r in linhas) and (e.sem_jogos or e.incompleta):
        linhas.insert(1, sem_campanha(vice))
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    if len(linhas) > 1 and OBS_VICE.get(e.temporada) and linhas[1]["clube"] == VICES.get(e.temporada):
        linhas[1]["obs"] = (linhas[1]["obs"] + "; " if linhas[1]["obs"] else "") + OBS_VICE[e.temporada]
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    # clubes com jogos que a tabela da fonte não traz (eliminados numa fase anterior: 1960, 1976, 1990, 1993, 1994; pedido
    # do agente 1 de 22/11, feito em 24/11): entram no fim com a campanha calculada, a mesma posição para os que caíram na
    # mesma fase (como no bra-sp-2), na ordem fase alcançada, pontos, saldo, gols pró
    fora = [c for c in clubes if c in calc and calc[c][0] and all(r["clube"] != c for r in linhas)]
    if linhas and fora:
        fora.sort(key=lambda c: (-nivel[c], -pontos(calc[c][1], calc[c][2], calc[c][3]), -(calc[c][4] - calc[c][5]), -calc[c][4], c))
        for c in fora:   # D-02 (BOL1-009, 04/12/2026): cada um na sua posição, pela fase alcançada e pela campanha
            pos = len(linhas) + 1
            x = calc[c]
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                           "pts": pontos(x[1], x[2], x[3]), "ajuste": None, "obs": "", "pos": pos,
                           "fonte": "calculada (clube com jogos fora da tabela da fonte; fase alcançada e campanha)"})
    # ECU3-001 (24/12/2026; lista revisao/ECU3/fase_final_banco_saida.txt, bol-1 1976): edição incompleta (a 1ª fase só
    # com as tabelas dos grupos) com a fase final de liga em jogos: os clubes dela vêm primeiro, na ordem da D-02 (campeão,
    # vice, a tabela da fase final), e depois os outros, na ordem de antes; antes a tabela do grupo A ia em cima e os
    # clubes da fase final que não estavam nela iam para o fim
    if (e.sem_jogos or e.incompleta) and linhas and any(nivel[r["clube"]] > 0 for r in linhas):
        fases_o = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
        if fases_o:
            topo = [r for r in linhas[:2] if r["clube"] in (campeao, vice)]
            fin = sorted((r for r in linhas if r not in topo and nivel[r["clube"]] > 0),
                         key=lambda r: ordem_final.chave(r["clube"], nivel, fases_o, r["pts"] or 0,
                                                         (r["gp"] or 0) - (r["gc"] or 0), r["gp"] or 0))
            linhas = topo + fin + [r for r in linhas if r not in topo and r not in fin]
            for k, r in enumerate(linhas, 1):
                r["pos"] = k
    return linhas


OBS_VICE: dict[str, str] = {}
# BOL1-002 (11/12/2026): a briga das fontes em 1982, na observação da edição (com a do vice da D-54)
NOTA_EDICAO = {"1982": "as fontes brigam nas datas: a Wikipédia em espanhol (base dos jogos) dá a final Bolívar x Wilstermann "
                       "em 12 e 16/12 e a definição do subcampeonato Wilstermann x Blooming em 19 e 23/12; a RSSSF (bolhist) "
                       "dá Wilstermann x Blooming como semifinal (2-0 e 0-0, 2 e 6/12) e a final em 19 e 23/12"}
VICE_DECIDIDO = {
    "1968": ("Litoral (Cochabamba)", "subcampeão decretado pela FBF em 17/01/1969: o Guabirá, empatado em pontos, não "
                                      "jogou o desempate (D-55 a)"),
    "1963": ("Deportivo Municipal", "vice da RSSSF; a Wikipédia (es e en) dá o Jorge Wilstermann (D-55 b: fica até uma "
                                    "3ª fonte)"),
}
VICES_ES: dict[str, str] = {}


# PAR2-003 (11/12/2026): playoff de rebaixamento perdido, que a tabela só marca "Relegation Playoff" (bol2021:805 "Real
# Potosí relegated"; bol2023:929 "Libertad Gran Mamoré relegated"); o ABB ganhou o de 2025 nos pênaltis (bol2025:813)
REBAIXADOS_RSSSF = {"2021": {"Real Potosí"}, "2023": {"Libertad Gran Mamoré"}}


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2:
        return "vice"
    if r["clube"] in REBAIXADOS_RSSSF.get(temporada, ()):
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
        "slug": SLUG, "nome": "Campeonato Boliviano", "nome_curto": "Boliviano", "tipo": "liga", "nivel": 1, "pais": "BOL",
        "pais_nome": "Bolívia", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Boliviano",
        "menu_painel": "Bolívia · 1ª divisão", "do_painel": "do Campeonato Boliviano", "o_painel": "o Campeonato Boliviano",
        "observacao": "1ª divisão boliviana de 1950 a 2025, uma edição por título: liga de La Paz (1950-1953), Torneo "
                      "Integrado (1954-1957), Certamen Mixto (1957/58), campeonato nacional (1958-1976, Copa Simón Bolívar a "
                      "partir de 1960; sem campeonato em 1962) e liga profissional (1977 em diante; Apertura, Clausura e "
                      "Adecuación dão título de 2003 a 2019 e em 2022). Jogos de 1950, 1953, 1971, 1977 e 1990 em diante "
                      "(incompletos em 1990-1994); nos outros anos, campeão, vice e a tabela final da RSSSF."},
        ensure_ascii=False, indent=1), encoding="utf-8")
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
            mata = eh_mata(f) and f != "Repechaje"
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
            if j["esp"] == "n/p" and gm is not None:   # não disputado (2025: a ESPN traz um placar, a RSSSF diz que não houve)
                obs.append(f"não disputado; a ESPN registra {gm}-{gv}")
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
            base = ("espn" if x.texto.startswith("espn:") else "wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else "rsssf"
            fonte_id = ((x.texto if base == "espn" else f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else f"rsssf:{x.texto}")
                        if x else ex["fonte_id"])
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
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, publico,
                                  {"espn": "ESPN", "wikipedia": "Wikipédia (es)"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in ("punição/bônus de pontos (tabela publicada)" if r["ajuste"] else "",
                                                                   OBS_VICE.get(e.temporada, "") if r["pos"] == 2 else "") if x)])
            if r["clube"] in CLUBES and r["fonte"].startswith("lista de campeões"):   # clube só da lista de campeões (1912-1921)
                so_tabela[r["clube"]][f"wikipedia:{r['clube']}"].append(e.ano_inicio)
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
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, TOPS_FONTE[e.temporada]])
                if (ca := clube(ctxt, e.ano_inicio)) in CLUBES:   # clube só da lista de artilheiros também entra no clubes.csv
                    so_tabela[ca][f"rsssf:{ctxt}"].append(e.ano_inicio)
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
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else ""   # edição sem campeão (2022 Clausura): sem vice
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])),
                             "; ".join(x for x in (e.obs, OBS_VICE.get(e.temporada, ""), NOTA_EDICAO.get(e.temporada, "")) if x)])
        n_tab = 0 if e.sem_jogos or e.incompleta else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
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
        L["clubes"].append([c, prov or None, cid or None, "BOL", "|".join(partes)])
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
            fase = tb["t"].fase if tb["fonte"] != "bolhist" else ""
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] != fase)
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
    linhas = ["# Campeonato Boliviano (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/bol-1/importar.py`. Pacote em `data/coleta/bol-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por título de 1950 a 2025, como na lista de campeões da Wikipédia em inglês (página "
              "\"FBF División Profesional\") e na contagem de 93 campeonatos da RSSSF (`bolchamp.html`), mais o Clausura "
              "2022, abandonado (edição sem campeão). Liga de La Paz semiprofissional (1950-1953), Torneo Integrado "
              "(1954-1957), Certamen Nacional Mixto (1957/58, edição \"1957 Mixto\"), campeonato nacional (1958-1976; Copa "
              "Simón Bolívar de 1960 a 1976; sem campeonato em 1962) e liga profissional (1977 em diante). Até 2002, Apertura "
              "e Clausura são fases do ano; de 2003 a 2019 e em 2022, cada torneio que dá título é uma edição (2005 Apertura "
              "é o Apertura 2005/06, abortado; 2011/12 e 2016/17 no calendário europeu).", "",
              "**Fora do pacote:** a liga amadora de La Paz (1914-1949), os campeonatos regionais que serviam de "
              "classificatória do nacional (1960-1976), a Copa Simón Bolívar de 2ª divisão (1977 em diante), a Nacional B, "
              "as copas (Copa Bolivia, Copa de la División Profesional, Copa Paceña), os playoffs da Libertadores e da "
              "Sudamericana e os jogos de promoção.", "",
              f"**Edições sem jogos ({n_sem}):** 1952, 1954-1959 (com o 1957 Mixto), 1961, 1963-1965, 1967, 1969, 1970, 1972-1975, 1980, 1981 e "
              "1984. Pesquisamos RSSSF (só tabelas finais, em `bolhist.html`), Wikipédia em espanhol e inglês e ogol (sem "
              "jogos bolivianos antigos): nenhuma fonte pública traz os jogos. Entram com o campeão, o vice e a tabela final "
              "da RSSSF quando há (não há tabela do nacional de 1960 a 1964).", "",
              "**Edições com jogos incompletos:** 1951, 1960, 1966, 1968, 1971, 1976, 1978, 1979, 1982, 1983 e 1985-1989 (só "
              "as fases finais, da Wikipédia em espanhol ou da RSSSF), 1990 e 1991 (jogos da Wikipédia sem a divisão em fases "
              "das tabelas da RSSSF) e 1992-1994 (a RSSSF tem só as tabelas da maior parte das fases). Nelas a classificação é "
              "a tabela publicada, sem conferência; o que falta está na observação da edição.", "",
              "**Fontes:** RSSSF (uma página por temporada de 1971, 1977 e 1990 em diante, e a lista de tabelas finais "
              "`bolhist.html` de 1950 a 1990, em `data/coleta/bol-1/rsssf/`: base de jogos de 1977 e 1992 em diante, com fases, "
              "grupos, rodadas, datas e autores dos gols); Wikipédia em espanhol (jogos de 1950, 1953, 1990 e 1991 e das fases "
              "finais de outros anos; em `data/coleta/bol-1/wikipedia/`); ESPN (liga `bol.1`, 2005 em diante: hora, estádio, "
              "público, gols com minuto e cartões); Wikipédia em inglês (lista de campeões: segunda fonte do campeão, fonte do "
              "vice de 1977 em diante e dos artilheiros fora da lista da RSSSF, que vai de 1977 a 2005).", "",
              "**Clubes:** nome pelo qual o clube é conhecido (Bolívar, The Strongest, Jorge Wilstermann, Oriente "
              "Petrolero). Homônimos levam a cidade: os Universitarios (de La Paz, Sucre, Potosí, Beni, Pando e Vinto), "
              "Ferroviario de La Paz, Municipal de La Paz, Internacional de Oruro (1957) e de La Paz (1958-1960), Litoral de "
              "La Paz e de Cochabamba, Petrolero de Cochabamba e de Yacuiba, Primero de Mayo de La Paz e de Potosí. O mesmo "
              "clube com outro nome fica com o atual: Deportivo Chaco = Chaco Petrolero; Universidad Iberoamericana = "
              "Iberoamericana; CDT Real Oruro = Real Oruro; Atlético Palmaflor = Palmaflor.", "",
              "**Regras:** o placar é o da fonte de base (RSSSF ou Wikipédia). Jogo decidido no tribunal leva o placar dado "
              "(`awd`), com o de campo na observação; \"awarded to X (originally 0-0)\" vira vitória de X com os gols do "
              "campo, como a tabela conta. Ida e volta numa linha só (\"A 1-0 0-4 B\") vira dois jogos, com os gols de A "
              "primeiro e o mando da volta presumido. Pontos: 2 por vitória até 1994 e 3 a partir de 1995. "
              "Os desempates (fases que começam por \"Desempate\") não contam na tabela; a ordem entre os empatados continua decidida por eles (RC5-137). Nas edições sem "
              "jogos, campeão e vice da lista ficam em 1º e 2º mesmo quando não estão na tabela usada (sem a campanha).", "",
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
    from campeoes_wiki import campeoes as campeoes_wiki, vices as vices_wiki
    from ler_rsssf import vices
    VICES.update({**vices_wiki(), **vices()})   # vice da lista da RSSSF; a da Wikipédia confere
    # o "subcampeón" da FBF (D-54: vai para a observação quando não é o finalista): a lista em espanhol (BOL1-010, 11/12/2026);
    # a em inglês só onde a espanhola não chega
    from campeoes_wiki import subcampeones_es
    VICES_ES.update({**vices_wiki(), **subcampeones_es()})
    WIKI.update(campeoes_wiki())
    from campeoes_wiki import artilheiros as artilheiros_wiki
    for t_, v_ in artilheiros_wiki().items():   # Wikipédia em inglês onde a lista da RSSSF (1977-2005) não chega
        TOPS[t_], TOPS_FONTE[t_] = v_, "Wikipédia em inglês (lista de campeões)"
    for t_, v_ in artilheiros_rsssf().items():
        TOPS[t_], TOPS_FONTE[t_] = v_, "RSSSF (boltops.html)"
    # BOL1-012: a lista de campeões da Wikipédia em inglês dá 16; as páginas da temporada (es e en) e o StatsCrew dão 18
    TOPS["2010 Apertura"] = [("Cristian Díaz", "San José", 18)]
    TOPS_FONTE["2010 Apertura"] = "Wikipédia em espanhol e em inglês (página da temporada) e StatsCrew (18 gols)"
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
