"""Junta as fontes da 1ª divisão chilena e grava o pacote em data/coleta/chi-1/pacote/ e o relatório em docs/coleta/chi-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): base de jogos, fases, grupos, rodadas, datas e autores dos gols (1933-1983 e 1996-2024). As tabelas
  publicadas na página da temporada e a lista de tabelas finais (chilehist.html, 1933-1996) são a conferência.
- ogol: base dos jogos de 1984 a 1995 e de 2025, quando a RSSSF só tem a tabela final; nos outros anos, rodada e data que
  faltam, conferência de placar e o nome de cada clube no ogol.
- ESPN (liga chi.1, 2001 em diante): base da fase de pontos corridos do Clausura 2011 e de 2012; hora, estádio, público,
  gols com minuto e cartões.
- solofutbol.cl (cópia do Wayback Machine; solofutbol.py): a data dos jogos sem data de 1967, 1969 e 1970 (CH-028).

Uso: python coleta/chi-1/importar.py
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
import solofutbol  # noqa: E402
from clubes_chi import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import _BASE_OGOL_SEM, BASE_OGOL, CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1, "Segunda fase": 1,
              "Terceira fase": 1, "Nacional": 2, "Oitavas de final": 3, "Quartas de final": 4,
              "Desempate da tabela anual": 1, "Fase final": 2, "Semifinal": 5, "Final": 6, "Desempate do título": 6}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}   # temporada -> fonte, quando não é a chiletops (CH-018)
# RC5-468 (30/12/2026): a ESPN escreve a mesma cidade de dois jeitos ("Valparaiso" e "Valparaíso", "Vina del Mar" e "Viña
# del Mar") e às vezes com o país ("Yumbel, Chile"): fica a grafia com acento, a da maioria dos jogos da ESPN no Chile
_CIDADE_ESPN = {"Valparaiso": "Valparaíso", "Vina del Mar": "Viña del Mar", "Yumbel, Chile": "Yumbel"}
# RC5-502 (30/12/2026): estádios da ESPN fora do Chile (cadastro errado dela; 2005 Clausura e 2006 Apertura e Clausura, 6
# jogos): da Alemanha, do Paraguai, da Venezuela e da Argentina. A RSSSF (chile05, chile06) não dá o estádio desses jogos e
# não há Wikipédia da temporada na coleta: ficam sem estádio e sem cidade, com a nota
_ESPN_FORA_DO_CHILE = {("Arena AufSchalke", "Gelsenkirchen"), ("Juan Canuto Pettengil", "Itauguá"),
                       ("Luis Loreto Lira", "Valera"), ("Adolfo López", "Mar del Plata")}
# 2005-apertura-0174 (revisão de 30/12/2026): "[at San Carlos de Apoquindo (stadium Univ. Católica)]" (chile05:509-510):
# o estádio fica só com o nome; o que o parêntese diz vai para a observação, em português.
# (temporada, "página:linha") -> (nota da página, estádio, observação)
_LOCAL_NOTA = {("2005 Apertura", "chile05:510"): ("at San Carlos de Apoquindo (stadium Univ. Católica)", "San Carlos de Apoquindo",
                                                  "no San Carlos de Apoquindo, estádio da Universidad Católica"),
               # RC5-618 (02/01/2027): a final de 1970, "(in Santiago de Chile)" (chile70:667): a cidade, sem estádio
               ("1970", "chile70:667"): ("(in Santiago de Chile)", None, "")}
_CIDADE_NOTA = {("1970", "chile70:667"): "Santiago"}
# CH-018 (D-17 d): sem a lista da RSSSF, a ficha da Wikipédia em espanhol da temporada (data/coleta/chi-1/wikipedia/);
# 1968: a chiletops dá Carlos Reinoso 21, mas a es, o campeonatochileno.cl (Zárate 32, um a mais que Osvaldo Castro) e o
# national-football-teams (32 em 35 jogos) dão Eladio Zárate: a 3ª fonte decide
_ES = "Wikipédia em espanhol (ficha da temporada)"
TOPS_CORRIGE: dict[str, tuple[list[tuple[str, str, int]], str]] = {
    "1968": ([("Eladio Zárate", "Unión Española", 32)],
             "Wikipédia em espanhol, campeonatochileno.cl e national-football-teams (a RSSSF dá Carlos Reinoso 21)"),
    "2013/14 Clausura": ([("Esteban Paredes", "Colo-Colo", 16)], _ES),
    "2014/15 Apertura": ([("Esteban Paredes", "Colo-Colo", 12)], _ES),
    "2014/15 Clausura": ([("Esteban Paredes", "Colo-Colo", 11), ("Jean Paul Pineda", "Unión La Calera", 11)], _ES),
    "2020": ([("Fernando Zampedri", "Universidad Católica", 20)], _ES),
}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p"}.get(esp, "")


ACERTA_ANO: set[str] = set()   # (era {"2020"}, CH-011)


def acerta_ano(e: Edicao, jogos: list[dict]) -> None:
    """CH-011: em 2020 a 1ª data (Jan 24) é <= junho numa edição com ano_fim 2021, e o leitor comum leva a temporada inteira
    um ano para a frente. Janela da temporada a partir do 1º jogo da página (mesma regra do AR-022 do arg-1 e do UY-015 do uru-1)."""
    from datetime import date, timedelta
    # 15/12/2026: desligada. O ano mais perto do jogo anterior errava em fevereiro de 2020 (rodadas 3-7 iam para 2021 depois
    # de um jogo adiado para setembro); as datas de jan-mar/2020 agora levam o ano escrito (explicacoes._D2020), e com elas o
    # leitor comum acerta a temporada inteira
    if e.temporada not in ACERTA_ANO:
        return
    da_pagina = [j for j in jogos if j["j"] and j["j"].data and not j["j"].texto.startswith(("espn", "wiki", "ogol"))]
    da_pagina.sort(key=lambda j: int(j["j"].texto.split(":")[1]))
    if not da_pagina:
        return
    d0 = da_pagina[0]["j"].data
    ini = date(e.ano_inicio, int(d0[5:7]), int(d0[8:10])) - timedelta(days=30)
    fim = ini + timedelta(days=500)
    prev = None
    for j in da_pagina:
        x = j["j"]
        mo, di = int(x.data[5:7]), int(x.data[8:10])
        cands = [w for y in range(ini.year, fim.year + 1) for w in [_dia(y, mo, di)] if w and ini <= w <= fim]
        if not cands:
            continue
        # RC5-150 (24/12/2026): o dia da semana escrito na data da página ("[Jun 10, Sun]", Jogo.dia_semana do leitor
        # comum) decide o ano entre os candidatos
        dw = getattr(x, "dia_semana", None)
        if dw is not None and any(w.weekday() == dw for w in cands):
            cands = [w for w in cands if w.weekday() == dw]
        z = cands[0] if len(cands) == 1 or prev is None else min(cands, key=lambda w: abs((w - prev).days))
        prev = z
        x.data = z.isoformat() + x.data[10:]


def _dia(y: int, mo: int, di: int):
    from datetime import date
    try:
        return date(y, mo, di)
    except ValueError:
        return None


# a tabela oficial desses anos é a acumulada (1ª fase + fase final), como na chilehist: vale a soma do ano
PONTOS_ACUMULADOS = {"1946", "1951"}


def _pontos_ultima_fase(p: dict, nivel: dict, pv: int) -> dict[str, tuple[int, int, int, int]]:
    """CH-006 (D-02 A): (0, -pontos, -saldo, -gols pró) de cada clube nos jogos da fase de pontos mais alta (quadrangular,
    hexagonal, liguilla); entre clubes que chegaram à mesma fase, vêm antes dos números do ano (1984: o quadrangular final dá
    o 3º e o 4º; 1969 e 1970, como a chilehist)."""
    fases = {j["fase"] for j in p["jogos"] if j["fase"] and not eh_mata(j["fase"]) and NIVEL_FASE.get(j["fase"], 0) > 0}
    if not fases:
        return {}
    ultimo = {j["fase"]: k for k, j in enumerate(p["jogos"])}   # empate de nível ("Nacional" x "Fase final", 1969): a de depois
    topo = max(fases, key=lambda f: (NIVEL_FASE.get(f, 0), ultimo[f]))
    n: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for j in p["jogos"]:
        if j["fase"] == topo and j["gm"] is not None and j["esp"] in ("", "awd"):
            gm, gv = (j["gm_of"], j["gv_of"]) if j.get("gm_of") is not None else (j["gm"], j["gv"])
            for c, a, b in ((j["m"], gm, gv), (j["v"], gv, gm)):
                n[c][0] += pv if a > b else 1 if a == b else 0
                n[c][1] += a - b
                n[c][2] += a
    return {c: (0, -x[0], -x[1], -x[2]) for c, x in n.items()}   # quem não jogou a fase vem depois: (1, ...)


# 1969 e 1970: os 5 primeiros de cada grupo da 1ª fase levam 5 a 1 ponto de bônus para o Nacional (CH-005)
BONUS_NA_TABELA = {"1969", "1970"}
VICES: dict[str, str] = {}
TERCEIROS: dict[str, str] = {}


def podio_oficial(e: Edicao, final: list[dict], campeao: str | None, log: list[str]) -> None:
    """Vice e 3º da lista da AUF (Wikipédia em inglês, colunas Runner-up e Third place) logo abaixo do campeão (UY-004,
    UY-005). 1947 fica sem vice (D-22 c)."""
    if not campeao or e.temporada in SEM_VICE:
        return
    for pos, lista in ((2, VICES), (3, TERCEIROS)):
        txt = lista.get(e.temporada)
        c = clube(txt, e.ano_inicio) if txt else None
        r = next((r for r in final if r["clube"] == c), None) if c else None
        if r is None or len(final) < pos:
            continue
        if final.index(r) > pos - 1:
            log.append(f"{'vice' if pos == 2 else '3º'} pela lista oficial: {c} (a tabela o punha em {final.index(r) + 1}º)")
            final.remove(r)
            final.insert(pos - 1, r)
    for k, r in enumerate(final, 1):
        r["pos"] = k


def acerta_grupos(jogos: list[dict]) -> None:
    """CH-022 (depois da conferência, que usa os grupos das tabelas):
    - fase com um grupo só em todos os jogos (2002-2008: "D" ou "4", herdado da tabela de classificação) fica sem grupo;
    - jogo entre clubes de grupos diferentes da mesma fase (1969 e 1970, "Interseries" do Nacional) fica sem grupo."""
    por_fase: dict[str, list[dict]] = defaultdict(list)
    for j in jogos:
        por_fase[j["fase"]].append(j)
    for js in por_fase.values():
        grupos = {j["grupo"] for j in js}
        if len(grupos) == 1:
            for j in js:
                j["grupo"] = ""
            continue
        do_clube: dict[str, Counter] = defaultdict(Counter)
        for j in js:
            if j["grupo"] and j["grupo"] != "Interzonal":
                do_clube[j["m"]][j["grupo"]] += 1
                do_clube[j["v"]][j["grupo"]] += 1
        casa = {c: n.most_common(1)[0][0] for c, n in do_clube.items()}
        for j in js:
            if j["grupo"] and casa.get(j["m"]) and casa.get(j["v"]) and casa[j["m"]] != casa[j["v"]]:
                j["grupo"] = ""


def troca_mando(j: dict) -> None:
    """RC5-619: mandante e visitante trocados, com os gols (e pênaltis, W.O.) de lado; o mesmo jogo, a mesma linha."""
    x = j["j"]
    j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
    j["esp"] = {"wo_m": "wo_v", "wo_v": "wo_m"}.get(j["esp"], j["esp"])
    x.mandante, x.visitante, x.gm, x.gv = x.visitante, x.mandante, x.gv, x.gm
    x.gm_of, x.gv_of, x.pen_m, x.pen_v = x.gv_of, x.gm_of, x.pen_v, x.pen_m
    x.especial = {"wo_m": "wo_v", "wo_v": "wo_m"}.get(x.especial, x.especial)


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    acerta_ano(e, p["jogos"])
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    difs = conferir_tabelas(p)
    acerta_grupos(p["jogos"])
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    clubes = sorted({x for j in jogos for x in (j["m"], j["v"]) if x})
    if e.sem_jogos:   # edição sem jogos: os clubes são os da tabela final
        clubes = sorted({r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    calc = soma(jogos, set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (chilechamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_ordem", [])   # RC5-590: a ordem da tabela da página (ordem_da_pagina)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def artilheiros_rsssf() -> dict[str, list[tuple[str, str, int]]]:
    """chiletops.html: temporada -> [(jogador, clube como na página, gols)], de 1933 a 2010. "Ap"/"Cl" ao lado do ano é o
    Apertura ou o Clausura; empate na artilharia vem em linhas seguidas, cada uma com os gols."""
    from ler_rsssf import linhas
    saida: dict[str, list] = defaultdict(list)
    ano = temp = None
    for l in linhas("chiletops"):
        # ("Ap"/"Cl" só como palavra: "Apolonides VERA", 1947, virava "1947 Apertura"; CH-018)
        m = re.match(r"^(\d{4})?\s+(?:(Ap|Cl)\s+)?(\S.*?)\s{2,}(\S.*?)\s{2,}(\S.*?)\s+(\d{1,2})\s*$", l)
        if not m:
            continue
        if m.group(1):
            ano = m.group(1)
        if not ano:
            continue
        if m.group(2):
            temp = f"{ano} {'Apertura' if m.group(2) == 'Ap' else 'Clausura'}"
        elif m.group(1):
            temp = ano
        # sem ano nem "Ap"/"Cl": empate com a linha de cima (mesma temporada)
        jog = " ".join(p.capitalize() if p.isupper() and len(p) > 1 else p for p in m.group(3).split())
        saida[temp].append((jog, m.group(5).strip(), int(m.group(6))))
    return saida


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    # D-02: a tabela publicada só quando tem todos os jogos da edição; com mata-mata depois da fase de liga, a classificação
    # é calculada (3º e 4º = semifinalistas; RC4-022), com a punição ou o bônus da tabela publicada (CH-015)
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.temporada in TABELAS_CLASS:   # a tabela publicada (ou duas emendadas) vale mesmo sem fechar com os jogos
        por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in p["tabelas"]}
        partes = [por_id[k] for k in TABELAS_CLASS[e.temporada] if k in por_id]
        if partes:
            vistos = set()
            pub = {**partes[0], "fonte": "+".join(f"{x['fonte']}:{x['t'].linha}" for x in partes),
                   "linhas": [r for x in partes for r in x["linhas"] if not (r["clube"] in vistos or vistos.add(r["clube"]))]}
    if e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
    linhas = []
    if pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc,
                           "obs": r.get("obs", ""), "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
        for c in sorted(set(clubes) - {r["clube"] for r in linhas},   # clubes de outras fases (1968: fora do Nacional)
                        key=lambda c: (-nivel[c], -(calc.get(c, [0] * 6)[1] * pv + calc.get(c, [0] * 6)[2]), c)):
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2],
                           "ajuste": 0, "obs": "", "fonte": "calculada (fora da tabela publicada usada)"})
    else:
        aj = ordem_final.ajustes_publicados(p, clubes, pv) if not e.sem_jogos else {}
        if e.temporada in BONUS_NA_TABELA:   # CH-005 (04/12/2026): "(5 bonus points)" dos 5 primeiros de cada grupo
            bonus: dict[str, int] = {}
            for tb in p["tabelas"]:
                for r in tb["linhas"]:
                    if r["clube"] and (mb := re.search(r"\((\d) bonus points?\)", r.get("obs", "") or "")):
                        bonus[r["clube"]] = int(mb.group(1))   # a mesma tabela aparece duas vezes na página: vale uma
            for c, b in bonus.items():
                aj[c] = aj.get(c, 0) + b
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                           "pts": x[1] * pv + x[2] + aj.get(c, 0), "ajuste": aj.get(c, 0), "obs": notas.get(c, ""),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        ultima = {} if e.temporada in PONTOS_ACUMULADOS else _pontos_ultima_fase(p, nivel, pv)
        # RC5-590 (D-74; D-263, item 4): a ordem da tabela da página dentro da fase alcançada (ORDEM_DA_PAGINA)
        op = ordem_da_pagina(e, p, clubes, calc) if e.temporada in ORDEM_DA_PAGINA else None
        pg = (lambda c: (op.get(c, 999),)) if op else (lambda c: ())
        linhas.sort(key=lambda r: (-nivel[r["clube"]], ultima.get(r["clube"], (1, 0, 0, 0)), *pg(r["clube"]), -r["pts"],
                                   -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    if not e.sem_jogos:   # CH-025: clube da tabela sem jogo na edição (2008 Clausura, Deportes Concepção) fica de fora
        linhas = [r for r in linhas if r["j"] or r["clube"] == campeao]
    # vice da lista oficial (Wikipédia em inglês) logo abaixo do campeão (CH-002 a CH-008)
    vice = clube(VICES[e.temporada], e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas[2:]):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


# RC5-590 (D-74; D-263, item 4; como o RC5-477 da arg-2 1971): a ordem da tabela da página entre os clubes empatados com
# os mesmos jogos e pontos (1964: 16º Palestino, 17º San Luis de Quillota, os dois com 34 J e 25 pontos; a página os
# separa pela média de gols, 44:68 e 22:43, não pelo saldo; a tabela não fecha com os jogos em Colo Colo, 52 gols contra
# na página e 51 nos jogos, e a classificação é calculada). Pelo ordem_final.ordem_publicada: todos os clubes, os mesmos
# jogos; a ordem da página vale dentro da fase alcançada, antes dos pontos
ORDEM_DA_PAGINA: dict[str, str] = {"1964": "chile64"}


def ordem_da_pagina(e: Edicao, p: dict, clubes: list[str], calc: dict) -> dict | None:
    """A ordem da tabela da página ORDEM_DA_PAGINA (ordem_final.ordem_publicada: todos os clubes, os mesmos jogos)."""
    pg = ORDEM_DA_PAGINA[e.temporada]
    ts = [tb["t"] for tb in p["tabelas"] if tb.get("fonte") == pg and "t" in tb and not tb["t"].fase]
    ordem, prova = ordem_final.ordem_publicada(ts, lambda n: clube(n, e.ano_inicio), clubes, {c: x[0] for c, x in calc.items()})
    p.setdefault("log_ordem", []).append(f"RC5-590/D-74: ordem dentro da fase alcançada pela tabela da página ({pg}{prova})"
                                         if ordem else f"RC5-590/D-74: tabela da página não usada ({pg}{prova})")
    return ordem


VICES: dict[str, str] = {}
# CH-001, CH-003, CH-004, CH-005, CH-007, CH-009, CH-015, CH-016, CH-019: a classificação é a tabela publicada (bônus,
# punições, desempates fora da liga, jogos que a página não fecha); 1954 e 1955: tabela acumulada do grupo final (1º-8º)
# e do grupo do rebaixamento (9º-14º); 1968: a do Nacional (os clubes de fora vêm depois)
TABELAS_CLASS = {
    "1947": ["chile47:40"], "1954": ["chile54:356", "chile54:412"], "1955": ["chile55:356", "chile55:412"],
    "1968": ["chile68:505"], "1971": ["chile71:16"], "1977": ["chile77:16"], "1979": ["chile79:220"], "1981": ["chile81:240"],
    "1982": ["chile82:255"], "1983": ["chile83:515"], "1985": ["chilehist:1348"], "1990": ["chilehist:1476"],
    # (1997 Apertura e 2011 Apertura saíram em 04/12/2026: a "Overall Table" de 1997 é Apertura + Clausura, para o
    # rebaixamento (RC4-021, CH-009); a de 2011 é a fase regular, antes do mata-mata (RC4-022): agora calculadas pela D-02)
}


def rebaixados_hist() -> dict[str, list[str]]:
    """CH-010 (04/12/2026): linhas "RELEGATED:" da chilehist (1955-1996), ano -> clubes como na página; a lista pode
    continuar na linha de baixo (1984, terminada em vírgula)."""
    from ler_rsssf import linhas
    ls = linhas("chilehist")
    saida: dict[str, list[str]] = {}
    ano = None
    for i, l in enumerate(ls):
        if (m := re.match(r"^\s*(19\d\d)\b", l)) and len(l.strip()) < 12:
            ano = m.group(1)
        if l.startswith("RELEGATED:") and ano:
            txt = l.split(":", 1)[1].strip()
            k = i
            while txt.endswith(",") and k + 1 < len(ls):
                k += 1
                txt += " " + ls[k].strip()
            saida[ano] = [] if re.match(r"(?i)no(ne| teams)", txt) else [x.strip() for x in txt.split(",") if x.strip()]
    return saida


# rebaixados por temporada (CH-010): a lista da chilehist em 1955-1996; 2020: a U. de Concepción perdeu o desempate
# RC5-024 (11/12/2026): em 2020 caíram três, Deportes Iquique e Coquimbo Unido ("Relegated" na tabela da chile2020, linhas
# 34-36) e a U. de Concepción no desempate (linha 642); a lista de 2020 tem de ter os três (com ela, a nota da tabela não vale)
# RC4-021: em 1997 a queda é pela tabela do ano (Apertura + Clausura, "Overall Table" da chile97, linhas 35-36); vai no Clausura
REBAIXADOS: dict[str, set[str]] = {"2020": {"Universidad de Concepción", "Deportes Iquique", "Coquimbo Unido"},
                                   "1997 Clausura": {"Unión Española", "Deportes Antofagasta"}}


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2:
        return "vice"
    if temporada in REBAIXADOS:   # lista oficial: vale no lugar da nota da tabela (1982: o Rangers não caiu)
        return "rebaixado" if r["clube"] in REBAIXADOS[temporada] else ""
    if re.search(r"\brelegated\b|descend|rebaix", r.get("obs", ""), re.I):   # CH-010: "Relegation group/playoff" não é queda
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
        "slug": SLUG, "nome": "Campeonato Chileno", "nome_curto": "Chileno", "tipo": "liga", "nivel": 1, "pais": "CHI",
        "pais_nome": "Chile", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Chileno",
        "menu_painel": "Chile · 1ª divisão", "do_painel": "do Campeonato Chileno", "o_painel": "o Campeonato Chileno",
        "observacao": "1ª divisão chilena de 1933 a 2025: uma edição por torneio que deu título de campeão (Apertura e Clausura "
                      "em 1997, 2002-2009, 2011, 2012 e 2013/14-2016/17; Transición em 2013 e 2017; \"2020\" é a temporada "
                      "2020/21). Sem a Copa Chile, as liguillas e os jogos de promoção."},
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
        sf, sf_avisos = solofutbol.ligar(e, p["jogos"])   # CH-028 (02/01/2027): a data do solofutbol.cl
        d["log"] += sf_avisos
        sf_datas = 0
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            troca = CORRIGE.get((e.temporada, j["j"].texto), {})   # CH-014: clube trocado à mão não vira grafia do ogol
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                if lado not in troca:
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
        # RC5-619 (02/01/2027; decisão da revisão, prova de duas fontes): no solofutbol.cl o 1º clube joga sempre no
        # próprio estádio (1967: Everton 17 de 17 em Sausalito) e o ogol da liguilla de 1969 dá o mesmo mando; a RSSSF
        # (chile67, chile69, chile70) não põe o mandante primeiro. No jogo ligado em que o site dá o mando contrário, vale
        # o dele (mesmo jogo e mesmo id); quando o ogol dá o da RSSSF, duas fontes contra uma: fica o da RSSSF
        sf_mando: dict[int, str] = {}
        sf_estadio: dict[int, str] = {}   # RC5-623
        sf_do_2o: dict[int, tuple[str, dict]] = {}   # RC5-624
        for k, g in sf.items():
            j = p["jogos"][k]
            x = j["j"]
            rsssf_txt = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}" if j["gm"] is not None else f"{j['m']} x {j['v']}"
            # RC5-624 (02/01/2027): o site e a RSSSF põem o mesmo 1º clube, mas o estádio da linha é a cidade do 2º e uma 3ª
            # fonte (solofutbol.MANDO_DO_2O) dá o jogo lá: o mando é o do 2º clube (mesmo jogo e mesmo id)
            p3 = solofutbol.MANDO_DO_2O.get(g["ref"])
            if (p3 and g.get("casa_do_2o") and (g["m"], g["v"]) == (j["m"], j["v"]) and not og["ligado"].get(k)
                    and not x.gols_texto):
                troca_mando(j)
                sf_do_2o[k] = (rsssf_txt, p3)
                d["log"].append(f"RC5-624: mando do 2º clube — {rsssf_txt} ({g['ref']}): {g['casa_do_2o']}, e a "
                                f"{p3['fonte']} dá o jogo lá")
                continue
            if not (g["m"] == j["v"] and g["v"] == j["m"]) or j["m"] == j["v"]:
                continue
            if (go := og["ligado"].get(k)):
                d["log"].append(f"RC5-619: mando da RSSSF mantido — {rsssf_txt}: o ogol ({go['id']}) dá o mesmo mando da "
                                f"RSSSF e o solofutbol o contrário ({g['ref']}); duas fontes contra uma")
                continue
            if x.gols_texto:   # (nenhum nas edições do solofutbol; os autores vêm na ordem da RSSSF)
                d["log"].append(f"RC5-619: mando da RSSSF mantido — {rsssf_txt}: o jogo tem autores dos gols na ordem da página")
                continue
            if g.get("casa_do_2o"):   # RC5-623: o estádio da própria linha do site desmente o mando dele
                d["log"].append(f"RC5-623: mando da RSSSF mantido — {rsssf_txt}: o solofutbol.cl lista "
                                f"{g['mandante']} {g['gm']}-{g['gv']} {g['visitante']} ({g['ref']}), mas {g['casa_do_2o']}")
                sf_estadio[k] = g["casa_do_2o"]
                continue
            troca_mando(j)
            sf_mando[k] = rsssf_txt
        if sf_mando:
            d["log"].append(f"RC5-619: {len(sf_mando)} jogos com o mando do solofutbol.cl (a RSSSF dá ao contrário)")
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                pref = x.texto.split(":")[0] if x.texto.startswith(("ogol:", "espn:")) else "rsssf"
                troca = CORRIGE.get((e.temporada, x.texto), {})   # CH-014: clube trocado à mão não vira grafia da fonte
                if "m" not in troca:
                    nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                if "v" not in troca:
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
            if x and x.nota:
                ln = _LOCAL_NOTA.get((e.temporada, x.texto))
                obs.append(ln[2] if ln and x.nota == ln[0] else x.nota)
            if x and CORRIGE.get((e.temporada, x.texto), {}).get("obs"):   # CH-007, CH-013: placar corrigido, com a prova
                obs.append(CORRIGE[(e.temporada, x.texto)]["obs"])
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
            if x and (e.temporada, x.texto) in _LOCAL_NOTA:   # 2005-apertura-0174: só o nome do estádio
                local = _LOCAL_NOTA[(e.temporada, x.texto)][1]
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local)
            cidade = (ex or {}).get("cidade") or (_CIDADE_NOTA.get((e.temporada, x.texto)) if x else None)
            rodada, data, hora = (x.rodada if x else None), (x.data if x else ex.get("data")), None
            base = (x.texto.split(":")[0] if x.texto.startswith(("ogol:", "espn:")) else "rsssf") if x else "rsssf"
            fonte_id = (x.texto if base != "rsssf" else f"rsssf:{x.texto}") if x else ex["fonte_id"]
            k = idx[id(j)]
            if k in sf_do_2o:   # RC5-624: o estádio e a cidade da 3ª fonte
                estadio, cidade = sf_do_2o[k][1]["estadio"], sf_do_2o[k][1]["cidade"]
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                # (11/12/2026: data do ogol a mais de um ano da edição é erro de digitação, 1977 Ñublense x U. Católica com
                # "1997-07-17"; fica sem data, com aviso; o teste de carga trava data fora da temporada)
                if not data and go["data"][:4] != "0000" and not e.ano_inicio - 1 <= int(go["data"][:4]) <= e.ano_fim + 1:
                    d["log"].append(f"data do ogol fora da temporada — {j['m']} x {j['v']}: {go['data']}; fica sem data")
                else:
                    data = data or (go["data"] if go["data"][:4] != "0000" else None)
            gi = og.get("invertido", {}).get(k)   # CH-028: o ogol traz o jogo com o mando trocado; só a data vem dele
            if gi and not data and e.ano_inicio - 1 <= int(gi["data"][:4]) <= e.ano_fim + 1:
                fonte_id += f" ogol:{gi['id']}"
                data = gi["data"]
                rodada = rodada or gi.get("rodada")
                obs.append(f"data do ogol, que traz o jogo com o mando trocado ({gi['mandante']} {gi['gols_mandante']}-"
                           f"{gi['gols_visitante']} {gi['visitante']})" if k not in sf_mando else
                           f"data do ogol, que traz o mesmo mando do solofutbol.cl ({gi['mandante']} {gi['gols_mandante']}-"
                           f"{gi['gols_visitante']} {gi['visitante']})")
            gs = sf.get(k)   # CH-028 (02/01/2027): a data, e só no jogo ainda sem data (RC5-619: e o mando)
            if gs and not gs.get("data_errada"):
                if not data and e.ano_inicio - 1 <= int(gs["data"][:4]) <= e.ano_fim + 1:
                    fonte_id += f" {gs['ref']}"
                    data = gs["data"]
                    sf_datas += 1
                elif data and abs(outras_fontes._dia(data) - outras_fontes._dia(gs["data"])) > 3:
                    d["log"].append(f"data diferente no solofutbol — {j['m']} x {j['v']}: {data}, solofutbol {gs['data']} "
                                    f"({gs['ref']}); fica a de antes")
            if k in sf_mando:   # RC5-619
                if gs["ref"] not in fonte_id.split():
                    fonte_id += f" {gs['ref']}"
                obs.append(f"mando pelo solofutbol.cl; a RSSSF dá ao contrário ({sf_mando[k]})")
            if k in sf_estadio:   # RC5-623
                obs.append(f"mando pela RSSSF; o solofutbol.cl lista ao contrário, mas {sf_estadio[k]}")
            if k in sf_do_2o:   # RC5-624
                if gs["ref"] not in fonte_id.split():
                    fonte_id += f" {gs['ref']}"
                obs.append(f"mando pelo solofutbol.cl (estádio da linha: {gs['estadio']}) e pela {sf_do_2o[k][1]['fonte']}; "
                           f"a RSSSF e a ordem da linha do solofutbol.cl dão ao contrário ({sf_do_2o[k][0]})")
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                data = data or loc.date().isoformat()
                if (ge.get("estadio"), ge.get("cidade")) in _ESPN_FORA_DO_CHILE:   # RC5-502: a ESPN fora do Chile não vale
                    obs.append(f"a ESPN dá o estádio {ge['estadio']} ({ge['cidade']}), fora do Chile (cadastro errado dela): "
                               "fica sem estádio")
                else:
                    estadio = ge.get("estadio") or estadio
                    cidade = ge.get("cidade") or cidade
                cidade = "La Serena" if cidade == "Estadio La Portada" else cidade   # CH-024: a ESPN põe o estádio no lugar da cidade
                cidade = _CIDADE_ESPN.get(cidade, cidade)   # RC5-468: a mesma cidade escrita de dois jeitos pela ESPN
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
                                  {"ogol": "ogol", "espn": "ESPN"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "punição/bônus de pontos (tabela publicada)" if r["ajuste"] else ""])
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith("chile") and
                                                not tb["fonte"].startswith("chilehist") else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: lista da RSSSF; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng,
                                         TOPS_FONTE.get(e.temporada, "RSSSF (chiletops.html)")])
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
        vice = final[1]["clube"] if len(final) > 1 else ""
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else []) +
                                       (["solofutbol.cl (Wayback Machine)"] if sf_datas else [])), e.obs])
        if sf_datas:
            d["log"].append(f"CH-028: {sf_datas} datas do solofutbol.cl (Wayback Machine) em jogos sem data")
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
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
        L["clubes"].append([c, prov, cid, "CHI", "|".join(partes)])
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
            fase = tb["t"].fase if tb["fonte"].startswith("chile") and not tb["fonte"].startswith("chilehist") else ""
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
        elif jogos_c and all(j["j"].texto.startswith("ogol:") for j in jogos_c):
            # CH-013: com a base no próprio ogol, "o ogol traz os mesmos placares" não prova nada (era a explicação circular)
            txt += " — " + BASE_OGOL.get(d["e"].temporada, _BASE_OGOL_SEM)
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
    n_ed = len(eds)
    linhas = ["# Campeonato Chileno (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/chi-1/importar.py`. Pacote em `data/coleta/chi-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por torneio que deu título de campeão chileno da 1ª divisão, de 1933 a 2025, como na lista "
              "de campeões da RSSSF (`chilechamp.html`) e na Wikipédia em inglês (as duas trazem os mesmos campeões). Apertura e "
              "Clausura deram título cada um em 1997, de 2002 a 2009, em 2011, 2012 e de 2013/14 a 2016/17: uma edição por "
              "torneio, como no arg-1; os torneios de Transición de 2013 e 2017 também. \"2020\" é a temporada 2020/21 "
              "(pandemia); 2019 foi encerrado na 24ª rodada pelos protestos de outubro.", "",
              "**Fora do pacote:** a Copa Chile (e as copas de começo e de fim de ano dos anos 1930-1980, \"Campeonato de "
              "Apertura\" e \"Campeonato de Clausura\"), as liguillas pré-Libertadores e pré-Sudamericana e os jogos de "
              "promoção contra clubes da 2ª divisão.", "",
              "**Fontes:** RSSSF (uma página por temporada, `data/coleta/chi-1/rsssf/`: base de jogos de 1933 a 1983 e de 1996 "
              "a 2024, com fases, grupos, rodadas, datas e autores dos gols; as tabelas da própria página e a lista de tabelas "
              "finais `chilehist.html`, de 1933 a 1996, são a conferência); ogol (base dos jogos de 1984 a 1995 e de 2025, anos "
              "em que a RSSSF só traz a tabela final; nos outros anos, rodada e data que faltam, conferência de placar e o nome "
              "de cada clube no ogol); ESPN (liga `chi.1`, 2001 em diante: base da fase de pontos corridos do Clausura 2011 e de "
              "2012, que a RSSSF não traz; hora, estádio, público, gols com minuto e cartões); Wikipédia em inglês (lista de "
              "campeões, segunda fonte do campeão).", "",
              "**Clubes:** Green Cross (Santiago, campeão em 1945), Green Cross-Temuco (1965) e Deportes Temuco (1985) são um clube "
              "só, como a RSSSF conta; Ferroviarios e Badminton (até 1949) e Ferrobádminton (fusão de 1950) ficam separados. "
              "Homônimos de clubes do banco levam a cidade: Everton de Viña del Mar, Rangers de Talca, Naval de Talcahuano, "
              "Metropolitano de Santiago.", "",
              "**Regras:** o placar é o da RSSSF (ou do ogol e da ESPN, nos anos em que são a base); o ogol entra como "
              "conferência nos outros anos. Jogo decidido no tribunal leva o placar dado (`awd`) ou, sem placar, a vitória (`wo`, "
              "com o placar de campo na observação). Autores dos gols só entram quando a soma bate com o placar (senão ficam em "
              "`gols_texto`). Com a ESPN, os gols levam o minuto. Pontos por vitória: 2 até 1994 e 3 a partir de 1995 (várias "
              "temporadas tiveram pontos de bônus, que a tabela publicada mostra; a diferença vai em `ajuste_pontos`).", "",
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
    from campeoes_wiki import vices
    VICES.update(vices())
    for _ano, _ns in rebaixados_hist().items():
        REBAIXADOS[_ano] = {clube(n, int(_ano)) for n in _ns} - {None}
        if len(REBAIXADOS[_ano]) != len(_ns):
            print(f"rebaixado da chilehist não reconhecido em {_ano}: {_ns}")
    TOPS.update(artilheiros_rsssf())
    for _t, (_l, _f) in TOPS_CORRIGE.items():
        TOPS[_t], TOPS_FONTE[_t] = _l, _f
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
