"""Junta as fontes da 1ª divisão do Suriname e grava o pacote em data/coleta/sur-1/pacote/ e o relatório em docs/coleta/sur-1.md.

Fontes: RSSSF (lista de campeões surichamp.html, com o vice; as páginas de temporada suriAA.html e suriAAAA.html). A ESPN não
cobre a liga do Suriname.

Uso: python coleta/sur-1/importar.py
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
from clubes_sur import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes, vices  # noqa: E402
import classificacao_comum  # noqa: E402
import rsssf_concacaf  # noqa: E402
import nomes_ogol  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Primeira fase": 0, "Segunda fase": 1, "Terceira fase": 2, "Fase final": 3,
              "Quartas de final": 3, "Semifinal": 4, "Final": 6, "Desempate do título": 6,
              "Fase preliminar": 2, "Disputa do 3º lugar": 4, "Desempate do 4º lugar": 0,
              "Desempate do 2º lugar": 0, "Desempate do rebaixamento": 0}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = vices()   # vice da lista de campeões da RSSSF (surichamp.html)
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}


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
    # campeão pela lista da RSSSF (surichamp.html)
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
        ls_.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0)), -(r["gp"] or 0)))
        if juntas:
            pub = {**juntas[0], "linhas": ls_, "fonte": " + ".join(dict.fromkeys(tb["fonte"] for tb in juntas))}
    if e.sem_jogos or e.incompleta:
        # tabela da página com a ordem de todos, só com pontos ou com V-E-D sem gols (1956, 1957/58, 1973/74, 1976/77; SUR1-003,
        # RC5-066): vale quando tem mais clubes e pelo menos tantos jogos quanto a escolhida
        from ler_rsssf import linhas as _ls_pagina
        for pg, ini, fim in list(e.trechos) + list(e.tabelas):
            sp = classificacao_comum.tabela_so_pontos(_ls_pagina(pg), ini or 0, fim or 10 ** 6, clube, e.ano_inicio, pg,
                                                      misturada=True)
            mj = lambda ls_: max((r["j"] or 0) for r in ls_) if ls_ else 0
            if sp and (pub is None or (len(sp) > len(pub["linhas"]) and mj(sp) >= mj(pub["linhas"]))):
                pub = {"linhas": _juntar_parcial(pub, sp, pg, _ls_pagina(pg), ini or 0, fim or 10 ** 6, e, clubes),
                       "fonte": pg}
                break
    linhas = []
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            ajuste = (None if None in (r["v"], r["e"], r["d"], r["pts"]) or e.pontos_fora
                      else r["pts"] - pontos(r["v"], r["e"], r["d"]))
            linhas.append({"clube": r["clube"], "pos_pagina": r.get("pos"), "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": ajuste, "obs": r.get("obs", ""),
                           "fonte": r.get("_fonte") or f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    elif e.sem_jogos or e.incompleta:   # sem tabela: só o campeão e o vice (anos sem página e era amadora)
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "", "fonte": "lista de campeões da RSSSF (campeão e vice)"})
    else:
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj = _punicao(p["tabelas"], c, x, pontos)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                           "pts": pontos(x[1], x[2], x[3]) + aj, "ajuste": aj, "obs": "",
                           "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    # (nos anos sem jogos a classificação é a tabela do ano; campeão e vice da lista podem não estar nela: entram no topo,
    # sem a campanha, com a fonte da lista)
    sem_campanha = lambda c: {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                              "ajuste": None, "obs": "", "fonte": "lista de campeões (RSSSF e Wikipédia)"}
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
    if campeao and linhas and linhas[0]["clube"] == campeao and (e.sem_jogos or e.incompleta):
        _campeao_da_top_final(linhas[0], p["tabelas"], pontos)
    # clube da fase de liga fora da tabela escolhida (revisão de 03/12, SUR1-003)
    classificacao_comum.completar(linhas, clubes, calc, p["tabelas"], p["jogos"], pontos, bool(e.sem_jogos or e.incompleta))
    from explicacoes import CLASSIFICACAO_CORRIGE   # linha que o leitor não lê inteira (RC5-065)
    for r in linhas:
        if (e.temporada, r["clube"]) in CLASSIFICACAO_CORRIGE:
            r.update(CLASSIFICACAO_CORRIGE[(e.temporada, r["clube"])])
    if not (e.sem_jogos or e.incompleta):   # D-02 (revisão de 03/12): fase alcançada; números de todos os jogos
        linhas = classificacao_comum.d02(linhas, nivel, calc, campeao, vice, p["tabelas"], pontos, p["jogos"])
    else:   # edição incompleta: só a disputa do 3º lugar (1969: Leo Victor 4-2 Robinhood; RC5-067)
        terc = [classificacao_comum._vencedor(j) for j in p["jogos"] if j.get("fase") == "Disputa do 3º lugar"]
        t = next((r for r in linhas if terc and r["clube"] == terc[0]), None)
        if t and len(linhas) > 3 and linhas.index(t) > 2:
            linhas.remove(t)
            linhas.insert(2, t)
    classificacao_comum.rebaixados_do_ano(linhas, p["tabelas"], e, EDICOES, clube)
    from explicacoes import NAO_REBAIXADOS, ORDEM_DO_MEIO, REBAIXADOS_OUTRAS_FONTES
    for r in linhas:
        if (e.temporada, r["clube"]) in REBAIXADOS_OUTRAS_FONTES:
            # rebaixado pela frase da página que o leitor comum não pega (RC5-118); a nota vai também quando o comum já
            # marcou (RC5-207, 1955/56)
            if not classificacao_comum.REBAIXADO.search(r.get("obs") or ""):
                r["obs"] = f"{r.get('obs') or ''} Relegated (página da RSSSF)".strip()
            nota_l = f"rebaixado: {REBAIXADOS_OUTRAS_FONTES[(e.temporada, r['clube'])]}"
            if nota_l not in (r.get("nota") or ""):
                r["nota"] = "; ".join(x for x in (r.get("nota"), nota_l) if x)
        if (e.temporada, r["clube"]) in NAO_REBAIXADOS:   # rebaixamento desfeito (RC5-114, RC5-117)
            r["obs"] = re.sub(r"\s*\(página da RSSSF\)", "", classificacao_comum.REBAIXADO.sub("", r.get("obs") or "")).strip()
            r["nota"] = f"não rebaixado: {NAO_REBAIXADOS[(e.temporada, r['clube'])]}"
            if r["fonte"].startswith("RSSSF (desistiu"):
                r["fonte"] = "RSSSF (desistiu; todos os resultados anulados)"
        if e.temporada in ORDEM_DO_MEIO and r["fonte"].startswith("RSSSF"):   # RC5-116
            r["nota"] = ORDEM_DO_MEIO[e.temporada]
    # os que desistiram (entram no fim, sem números, pela frase da página): na ordem da tabela da página, que os lista por
    # ordem alfabética (" -.Excelsior  withdrew" e " -.Transvaal  withdrew", suri26), e não na ordem de um conjunto
    desist = [r for r in linhas if r["fonte"].startswith("RSSSF (desistiu")]
    if len(desist) > 1:
        linhas[:] = [r for r in linhas if r not in desist] + sorted(desist, key=lambda r: r["clube"])
    if e.sem_jogos or e.incompleta:   # RC5-157: as posições "N.Clube" sem números da Top Final Table
        _ordem_da_top_final(linhas, e, campeao)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.sem_jogos or e.incompleta:   # só a tabela da página: a posição publicada, com os buracos dela (SUR1-001)
        classificacao_comum.posicao_da_pagina(linhas)
    return linhas


def _campeao_da_top_final(r: dict, tabelas: list[dict], pontos) -> None:
    """A linha do campeão vem da "Top Final Table" (a tabela final com só a linha do campeão e a ordem dos outros) quando
    a classificação escolhida é uma tabela de antes, com menos jogos dele (1955/56: tabela de 05/06 com Robinhood 5 J 8 pts;
    a Top Final Table dá 8 J 6-1-1 39-8 13; RC5-118). Tabela parcial nunca substitui linha de tabela final (RC5-115)."""
    from ler_rsssf import linhas as _ls_pagina
    for tb in tabelas:
        if len(tb["linhas"]) != 1 or tb.get("acumulada") or tb.get("desempate"):
            continue
        x = tb["linhas"][0]
        if x["clube"] != r["clube"] or None in (x["j"], x["v"], x["e"], x["d"], x["pts"]) or (r["j"] or 0) >= x["j"]:
            continue
        ls = _ls_pagina(tb["fonte"])
        if not any(ls[q].strip().startswith("Top Final Table") for q in range(max(0, tb["t"].linha - 3), tb["t"].linha)):
            continue
        r.update(j=x["j"], v=x["v"], e=x["e"], d=x["d"], gp=x["gp"], gc=x["gc"], pts=x["pts"],
                 ajuste=x["pts"] - pontos(x["v"], x["e"], x["d"]), fonte=f"RSSSF ({tb['fonte']}, Top Final Table)",
                 pos_pagina=x.get("pos"))
        if x.get("obs") and x["obs"] not in (r.get("obs") or ""):
            r["obs"] = f"{r.get('obs') or ''} {x['obs']}".strip()
        return


_POS_TOP = re.compile(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}.*)?$")


def _top_final(e: Edicao) -> tuple[str, list[tuple[int, str]]] | None:
    """A última "Top Final Table" do trecho da edição: (página, [(posição, clube)]), só as linhas "N.Clube" (com ou sem
    números; a linha sem posição, empate com a de cima, e o "." de posições que a página não dá ficam de fora)."""
    from ler_rsssf import linhas as _ls_pagina
    achado = None
    for pg, ini, fim in list(e.trechos) + list(e.tabelas):
        ls = _ls_pagina(pg)
        for i in range(ini or 0, min(fim or 10 ** 6, len(ls))):
            if ls[i].strip().startswith("Top Final Table"):
                achado = (pg, ls, i)
    if achado is None:
        return None
    pg, ls, i = achado
    k = i + 1
    while k < len(ls) and not ls[k].strip():
        k += 1
    out = []
    while k < len(ls) and ls[k].strip():
        m = _POS_TOP.match(ls[k])
        if m and (c := clube(m.group(2).strip(), e.ano_inicio)):
            out.append((int(m.group(1)), c))
        elif (m := re.match(r"^\s*([A-Za-z].*?)(?:\s{2,}.*)?$", ls[k])) and clube(m.group(1).strip(), e.ano_inicio):
            return None   # (linha sem posição: empate com a de cima, decidido em playoff ou não; 1967, 1970, 1988)
        k += 1
    return pg, out


def _ordem_da_top_final(linhas: list[dict], e: Edicao, campeao: str | None) -> None:
    """RC5-157: na edição só com a tabela da página (ou parte dos jogos), as posições da "Top Final Table" valem também nas
    linhas sem números ("1.Robinhood 16 10 4 2 41-16 24 Champions / 2.Transvaal / 3.Voorwaarts / . / 5.Tuna", suri71): o
    clube vai para a posição dela; o que não está na classificação entra sem números. Os outros (que a Top Final Table não
    põe) ficam nas posições que ela não dá, na ordem da tabela de antes do fim, com a nota "posição desconhecida"; os
    rebaixados sem posição e os desistentes continuam no fim. Nada muda quando a classificação já segue a Top Final Table."""
    tf = _top_final(e)
    if not tf or not tf[1]:
        return
    pg, top = tf
    if top[0] != (1, campeao):   # (a Top Final Table de uma fase antes da final, 1977/78: o 1º não é o campeão)
        return
    fim = [r for r in linhas if r.get("sem_posicao") or r["fonte"].startswith("RSSSF (desistiu")]
    meio = [r for r in linhas if r not in fim]
    pos_top = {c: n for n, c in top}
    if all(k < len(meio) and meio[k]["clube"] == c for k, (n, c) in enumerate(top)) and [n for n, _ in top] == list(
            range(1, len(top) + 1)):
        return   # (a classificação já segue a Top Final Table)
    fonte_tf = f"RSSSF ({pg}, Top Final Table)"
    por_pos: dict[int, dict] = {}
    for n, c in top:
        r = next((x for x in linhas if x["clube"] == c), None)
        if r is None:
            r = {"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                 "ajuste": None, "obs": "", "fonte": fonte_tf}
        elif r in fim:   # (rebaixado que a Top Final Table põe: deixa de ser "sem posição")
            fim.remove(r)
            r.pop("sem_posicao", None)
            r["fonte"] = fonte_tf
            r["nota"] = re.sub(r"^posição desconhecida; ", "", r.get("nota") or "")
        if r.get("j") is not None and "Top Final Table" not in r["fonte"] and r.get("pos_pagina") not in (None, n):
            r["nota"] = "; ".join(x for x in (r.get("nota"), f"posição pela Top Final Table ({pg}); os números são de uma "
                                                               f"tabela de antes do fim") if x)
        r["pos_pagina"] = n
        por_pos[n] = r
    outros = [r for r in meio if r["clube"] not in pos_top]
    livres = [n for n in range(1, len(por_pos) + len(outros) + 1) if n not in por_pos]
    dados = ", ".join(f"{n}º" for n in sorted(por_pos))
    for n, r in zip(livres, outros):
        r["pos_pagina"] = n
        if n < max(por_pos) or any(m < max(por_pos) for m in livres):
            r["nota"] = "; ".join(x for x in (r.get("nota"), f"posição desconhecida (a Top Final Table da página só dá "
                                                               f"{dados}); na ordem da tabela de antes do fim") if x)
        por_pos[n] = r
    linhas[:] = [por_pos[n] for n in sorted(por_pos)] + fim


def _punicao(tabelas: list[dict], c: str, x: list[int], pontos) -> int:
    """Punição de pontos que a tabela da página marca ("4.Coronie Boys  13  7  3  3  25-16  15  [-2]", suri62; RC5-119) na
    classificação calculada: vale quando a linha tem os mesmos jogos e V-E-D da soma e os pontos fecham com a punição."""
    for tb in tabelas:
        for r in tb["linhas"]:
            m = re.search(r"\[([+-]\d+)\]", r.get("obs") or "")
            if (m and r["clube"] == c and [r["j"], r["v"], r["e"], r["d"]] == list(x[:4]) and r["pts"] is not None and
                    r["pts"] == pontos(r["v"], r["e"], r["d"]) + int(m.group(1))):
                return int(m.group(1))
    return 0


def _juntar_parcial(pub: dict | None, sp: list[dict], pg: str, ls: list[str], ini: int, fim: int, e: Edicao,
                    clubes: list[str]) -> list[dict]:
    """A tabela parcial (só pontos, ou de outro momento) completa a tabela final, nunca a substitui (RC5-115): as linhas da
    tabela final escolhida (pub: "Top Final Table", tabela final do Championship Playoff) ficam no topo, na ordem dela, e a
    parcial dá a ordem dos outros. Quem ainda falta (o outro grupo da 1ª fase, suri77) vem das outras tabelas só de pontos
    do trecho; os de fora da tabela final ficam então juntos, por pontos (a ordem de cada tabela no empate)."""
    def rotulo(r, fonte_pub):
        return {**r, "_fonte": f"RSSSF ({fonte_pub})" if fonte_pub else
                f"RSSSF ({pg}{', tabela parcial' if r.get('v') is None else ''})"}
    if pub is None:
        return sp
    finais = [rotulo(r, pub["fonte"]) for r in pub["linhas"] if r.get("clube")]
    dentro = {r["clube"] for r in finais}
    outros = [rotulo(r, "") for r in sp if r["clube"] not in dentro]
    dentro |= {r["clube"] for r in outros}
    faltam = [c for c in clubes if c not in dentro]
    extra = []
    if faltam:   # as outras tabelas do trecho, uma por título
        tits = [i for i in range(ini, min(fim, len(ls))) if classificacao_comum._TITULO_TABELA.match(ls[i].strip())]
        for i, f in zip(tits, tits[1:] + [min(fim, len(ls))]):
            t = classificacao_comum.tabela_so_pontos(ls, i, f, clube, e.ano_inicio, pg, misturada=True)
            if t and {r["clube"] for r in t} <= set(faltam) | dentro:
                for r in t:
                    if r["clube"] in faltam:
                        extra.append(rotulo(r, ""))
                        faltam.remove(r["clube"])
                        dentro.add(r["clube"])
    if extra:
        outros = sorted(outros + extra, key=lambda r: -(r.get("pts") or 0))
    return finais + outros


def sem_vice(e: Edicao) -> bool:
    """Edição só com parte dos jogos (ou sem jogos) e sem o vice na lista da RSSSF: a ordem da tabela da página (às vezes a
    do meio do campeonato, 1956) não prova quem foi o vice (RC5-116)."""
    return bool((e.incompleta or e.sem_jogos) and not VICES.get(e.temporada))


def situacao(r: dict, campeao: str | None, k: int, sem_vice: bool = False) -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao and not sem_vice and not r.get("sem_posicao"):   # edição sem campeão não tem vice (D-31; MEX1-001, CUW1-002); sem prova (RC5-116)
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
        "slug": SLUG, "nome": "Campeonato Surinamês", "nome_curto": "Suriname", "tipo": "liga", "nivel": 1,
        "pais": "SUR", "pais_nome": "Suriname", "regiao": None, "confederacao": "CONCACAF",
        "rotulo_painel": "Suriname", "menu_painel": "Suriname · 1ª divisão",
        "do_painel": "do Campeonato Surinamês", "o_painel": "o Campeonato Surinamês",
        "observacao": "A liga da federação oficial (S.V.B., filiada à FIFA), de 1923/24 a 2025/26, como a lista de campeões da "
                      "RSSSF (83 títulos). Ficam fora as tentativas anteriores (1914/15 a 1921), os títulos da R.K.S.C. (1922 e "
                      "1923) e as ligas das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33)."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    _csv("paises.csv", ["codigo", "nome", "confederacao"], [["SUR", "Suriname", "CONCACAF"]])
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
                elif x and x.nota in ("bt", "lt"):   # "A bt B": a página diz só quem venceu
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
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], sem_vice(e)), r["fonte"],
                                             classificacao_comum.nota_classificacao(r, situacao(r, d["campeao"], r["pos"], sem_vice(e)))])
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
        vice = next((r["clube"] for r in final if r["pos"] == 2 and not r.get("sem_posicao")), "") if d["campeao"] and not sem_vice(e) else ""   # edição sem campeão (2022 Clausura): sem vice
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
    # nomes do ogol (escudos; revisão de 03/12, CL4-035): só quando há calendários guardados em data/cache/ogol-<slug>/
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
    linhas = ["# Campeonato Surinamês — coleta de dados", "",
              "Gerado por `python coleta/sur-1/importar.py`. Pacote em `data/coleta/sur-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por temporada da lista de campeões da RSSSF (`surichamp.html`, 83 títulos de "
              "1923/24 a 2025/26). Escopo decidido em 02/12/2026: a liga da federação oficial (S.V.B., filiada à FIFA), "
              "do primeiro campeonato completo (1923/24) em diante; sem campeão os torneios não terminados, anulados ou sem "
              "título atribuído (1929, 1941/42, 1955, 1958, 1960, 2019/20). Ficam fora as tentativas anteriores (1914/15, "
              "1919, 1921), os títulos da R.K.S.C. (1922 e 1923, não oficiais) e as ligas das federações rivais "
              "(K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33). Nos títulos que outras fontes dão a mais (Robinhood 28, "
              "Transvaal 20), segue a RSSSF, que os conferiu nos jornais da época.", "",
              f"**Edições sem jogos ({n_sem}) e com jogos incompletos ({n_inc}):** até os anos 1990 a RSSSF quase sempre só "
              "tem os resultados conhecidos (\"Known results\") e a tabela final, às vezes só com os primeiros; de 1999/00 a "
              "2005/06 faltam rodadas. Os jogos que a página traz ficam; a classificação é a da página. Ficam fora os "
              "torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi), as copas e a repescagem "
              "com os clubes da 2ª divisão; os desempates do título, do 2º lugar e do rebaixamento entre clubes da liga "
              "ficam, como fases.", "",
              "**Fontes:** RSSSF (`data/coleta/sur-1/rsssf/`). A ESPN não cobre a liga.", "",
              "**Clubes:** nomes e identidades no começo de `coleta/sur-1/clubes_sur.py`. Homônimos com a cidade: "
              "Transvaal, M.V.V., Velocitas, Xerxes, Atlas, Ajax, Arsenal, Go Ahead, Stormvogels, Hollandia, Hercules, "
              "Barcelona, Cruzeiro e Cosmos \"de Paramaribo\"; Remo e Santos \"de Nickerie\".", "",
              "**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.", "",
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
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
