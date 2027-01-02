"""Junta as fontes da 2ª divisão boliviana (Copa Simón Bolívar como torneio de acesso, Nacional B) e grava o pacote em
data/coleta/bol-2/pacote/ e o relatório em docs/coleta/bol-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): etapa nacional da 2ª divisão nas páginas anuais (data/coleta/bol-1/rsssf/, só leitura): jogos de
  1998 a 2025 (em parte dos anos só as fases finais), tabelas publicadas; a lista de campeões e vices (bolcuphist.html).
- Wikipédia em espanhol (páginas "Copa Simón Bolívar <ano> (Bolivia)" e da Nacional B): jogos de 2009 em diante (em cada
  fase, a fonte com mais jogos); a ficha é a segunda fonte do campeão e do vice.
- A ESPN e o ogol não entram.

Uso: python coleta/bol-2/importar.py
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
from clubes_bol2 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402
import soccerway  # noqa: E402
from campeoes_wiki import goleador_temporada  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (Apertura e Clausura) ficam no nível 0 e as
# fases dentro deles valem até 6: só a final do ano (sem prefixo) decide o título. Desempates, o grupo do rebaixamento e a
# promoção contra a 1ª divisão ficam no 0.
# RC5-494 (30/12/2026): o "Quadrangular departamental" (2026, só os classificados da Primeira fase de cada departamento)
# ganhou nível próprio (1), acima da Primeira fase (D-02: fase alcançada); antes era 0 e o Deportivo Kivón (eliminado nele)
# ficava abaixo de quem só jogou a Primeira fase. As fases de cima subiram um nível (a ordem entre elas não muda)
NIVEL_FASE = {"": 0, "Mata-mata departamental": 0, "Quadrangular departamental": 1, "Segunda fase": 2, "Terceira fase": 3, "Desempate do 2º lugar": 0, "Desempate do acesso": 0, PROMOCAO: 0,
              "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Fase preliminar": 3, "Oitavas de final": 3,
              "Quartas de final": 4, "Quadrangulares semifinais": 5, "Liguillas": 5, "Fase final": 6, "Quadrangulares finais": 6,
              "Hexagonal final": 6, "Semifinal": 6, "Final": 7}


def nivel_fase(f: str) -> int:
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 6)
    return NIVEL_FASE.get(f, 0)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
TOPS_FICHA: dict[str, tuple[str, list[str], int]] = {}   # ven-2: campeoes_wiki.artilheiros()
GOL_LISTA: dict[str, tuple[str, int]] = {}   # BOL2-019: campeoes_wiki.goleadores_lista()
# BOL2-021 (25/12/2026): edições com o grupo de 6 dividido em duas tabelas de 3 na RSSSF (bol06, bol07, bol09, bol2010:
# "Group A" com "Grupo A1" e "Grupo A2"; os 12 jogos entre as metades ficavam sem grupo) e as de rodadas eliminatórias
GRUPOS_DE_6 = {"2006", "2007", "2009", "2010"}
RODADAS_ELIMINATORIAS = {"1998", "1999", "2000"}


def _mesmo_jogador(a: str, b: str) -> bool:
    """O mesmo jogador em duas grafias: o 1º nome e o último sobrenome iguais, sem acento ("Derlis Paredes" e "Derlis Miguel
    Paredes")."""
    sem = lambda s: "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch)).split()
    x, y = sem(a), sem(b)
    return bool(x and y) and x[0] == y[0] and x[-1] == y[-1]
BONUS: dict[str, dict[str, str]] = {}   # CO-016: temporada -> clube -> observação do bônus da fase final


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


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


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
    for fase in {f for f in {j["fase"] for j in p["jogos"]} if f == "" or f.split(": ")[-1] == "Quadrangulares semifinais"}:
        ts = tabs.get(fase, [])
        disjuntas = len(ts) >= 2 and all(not (a & b) for k, (_, a) in enumerate(ts) for _, b in ts[k + 1:])
        nome = {c: (g or "ABCDEFGH"[k]) for k, (g, cs) in enumerate(ts) for c in cs} if disjuntas else {}
        if not nome:   # col-2: sem tabelas de grupo (2021-I, 2021-II), fica o grupo dos títulos da página
            continue
        for j in p["jogos"]:
            if j["fase"] == fase:
                j["grupo"] = nome[j["m"]] if nome.get(j["m"]) and nome.get(j["m"]) == nome.get(j["v"]) else ""


# BOL2-008 e BOL2-009 (25/12/2026): mata-mata sem data (2024: RSSSF e Wikipédia; 2025: a RSSSF não dá as datas; 2026: o
# chaveamento {{Copa}} da Wikipédia, sem data e com o mando presumido): a data (e, no chaveamento, o mando) vem do Soccerway
SW_MATA = {"2024": {"Oitavas de final", "Quartas de final", "Semifinal", "Final"},
           "2025": {"Oitavas de final", "Quartas de final", "Semifinal", "Final"},
           "2026": {"Oitavas de final", "Quartas de final", "Semifinal", "Final"}}
_PRESUMIDO = "chaveamento da Wikipédia: mando presumido"


def soccerway_mata(e: Edicao, p: dict, log: list[str]) -> None:
    """Cada jogo sem data das fases de SW_MATA procura no Soccerway o jogo do mesmo par com o mesmo placar (o feed soma 1
    gol ao vencedor dos pênaltis: a conta leva isso). No mesmo sentido: fica a data do Soccerway. Ao contrário: no jogo do
    chaveamento (mando presumido) o mando também é o do Soccerway (troca mandante e visitante, placar e pênaltis); no jogo com
    mando escrito na fonte, nada muda (vai para o log). Mais de um jogo possível: nada muda (log)."""
    fases = SW_MATA.get(e.temporada)
    if not fases:
        return
    sw = soccerway.jogos(e.temporada)
    mp = soccerway.mapa(e.temporada, [(j["m"], j["v"], j["gm"], j["gv"], j["j"].data) for j in p["jogos"] if j.get("j")],
                        lambda n: clube(n, e.ano_inicio))
    usados: set[int] = set()
    n_data = n_mando = 0
    for j in p["jogos"]:
        x = j.get("j")
        if j["fase"] not in fases or not x or x.data or j["gm"] is None:
            continue
        pm, pv = (x.pen_m, x.pen_v) if x.pen_m is not None and x.pen_v is not None else (0, 0)
        g = (j["gm"] + (pm > pv), j["gv"] + (pv > pm))   # o placar como o Soccerway escreve
        cands = []
        for k, s in enumerate(sw):
            if k in usados or {mp.get(s["m"]), mp.get(s["v"])} != {j["m"], j["v"]} or s["gm"] is None:
                continue
            if mp.get(s["m"]) == j["m"] and (s["gm"], s["gv"]) == g:
                cands.append((k, False))
            elif mp.get(s["m"]) == j["v"] and (s["gv"], s["gm"]) == g:
                cands.append((k, True))
        if len(cands) != 1:
            log.append(f"Soccerway: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['fase']}): "
                       f"{'nenhum jogo' if not cands else f'{len(cands)} jogos possíveis'} com o mesmo par e placar; fica sem data")
            continue
        k, inv = cands[0]
        s = sw[k]
        presumido = _PRESUMIDO in (x.nota or "")
        if inv and not presumido:
            log.append(f"Soccerway: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['fase']}) com o mando ao contrário no Soccerway "
                       f"({s['data']}); a fonte dá o mando: fica sem data")
            continue
        usados.add(k)
        x.data = s["data"]
        if inv:
            j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
            x.mandante, x.visitante, x.gm, x.gv = x.visitante, x.mandante, x.gv, x.gm
            x.pen_m, x.pen_v = x.pen_v, x.pen_m
            n_mando += 1
        if presumido:
            x.nota = "; ".join(t for t in (x.nota or "").split("; ") if t != _PRESUMIDO)
        j["obs"] = "; ".join(t for t in (j.get("obs"), "data e mando pelo Soccerway (o chaveamento da Wikipédia não dá "
                                                       "nenhum dos dois)" if presumido else "data pelo Soccerway") if t)
        n_data += 1
    if n_data:
        log.append(f"Soccerway (BOL2-008/009): {n_data} jogos do mata-mata com a data do Soccerway" +
                   (f", {n_mando} com o mando trocado (o do chaveamento da Wikipédia era presumido)" if n_mando else ""))


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    for j in p["jogos"]:   # CORRIGE com "x": troca no jogo lido (pênaltis, nota da página), além dos campos do jogo (BOL2-012)
        for k_, v_ in (j.pop("x", None) or {}).items():
            setattr(j["j"], k_, v_)
    soccerway_mata(e, p, log)
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    if not e.sem_jogos:   # ven-2: a tabela de fase sem jogos fica fora da conferência (entra na campanha, abaixo)
        # bol-2: por grupo (a tabela sem nenhum jogo entre os seus clubes naquela fase: os grupos departamentais de
        # 2020-2025 só têm a tabela, e a fase tem jogos de outra fonte ou de outro grupo)
        for tb in p["tabelas"]:
            cl = {r["clube"] for r in tb["linhas"]}
            if not any(j["fase"] == tb["t"].fase and j["m"] in cl and j["v"] in cl for j in p["jogos"]):
                tb["so_fase"] = True
    difs = conferir_tabelas(p)
    acerta_grupos(e, p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    # clubes da edição: sem os que só jogam os desempates (a promoção contra a 1ª divisão, a final extra de 2021)
    clubes = sorted({x for j in jogos if not j["fase"].startswith("Desempate") for x in (j["m"], j["v"]) if x})
    rk_cru = ranking(e)
    rk = [(pos, clube(n, e.ano_inicio), nota) for pos, n, nota in rk_cru]
    p["ranking_nomes"] = {c: n for (_, n, _), (_, c, _) in zip(rk_cru, rk) if c}
    for pos, c, nota in rk:
        if c is None:
            log.append(f"clube do Final Ranking não reconhecido na posição {pos}")
    clubes = sorted(set(clubes) | {c for _, c, _ in rk if c})
    p["ranking"] = [(pos, c, nota) for pos, c, nota in rk if c]
    # BOL2-002 (25/12/2026; o RC5-137 da bol-2, como o PAR2-006 da par-2): os desempates (do título, da promoção contra a
    # 1ª divisão) ficam fora dos números da campanha (plano 2.2); a ordem continua decidida por eles
    calc = soma([j for j in jogos if not j["fase"].startswith("Desempate")], set(clubes))
    # ven-2: fases que só têm a tabela publicada (a fase regular de 2015 a 2019, 2024 e 2025, só com as fases finais em
    # jogos): os números dela entram na campanha dos clubes, somados aos jogos das outras fases
    if not e.sem_jogos:
        # CHI2-012, BOL2-001 (24/12/2026): fora a tabela que fecha com os jogos de outra fase, a do ano e a acumulada
        for tb in ordem_final.tabelas_so_fase(p, jogos, soma):
            p.setdefault("so_tabela", []).append(tb)
            for r in tb["linhas"]:
                x = calc.setdefault(r["clube"], [0] * 6)
                for k_, c_ in enumerate(("j", "v", "e", "d", "gp", "gc")):
                    x[k_] += r[c_] or 0
        if p.get("so_tabela"):
            clubes = sorted(set(clubes) | {r["clube"] for tb in p["so_tabela"] for r in tb["linhas"]})
            log.append("fases só com a tabela publicada (sem os jogos): " +
                       "; ".join(sorted({f"{nome_fase(tb['t'].fase, fases)}{' ' + tb['t'].grupo if tb['t'].grupo else ''} "
                                         f"({tb['fonte']}:{tb['t'].linha})" for tb in p["so_tabela"]})) +
                       ": os números delas entram na campanha da classificação")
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
    # D-02 (04/12/2026): a tabela publicada só quando tem todos os jogos da edição; a de uma fase ou de um torneio só não é
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
        if pub is None and p["tabelas"]:   # CO-003 (1987, 1991-1995): a maior tabela da página (a da temporada inteira)
            pub = max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))
    elif any(nivel[c] > 0 for c in clubes):
        # D-02 (A), CO-002: com fase final, a ordem é a da fase alcançada e, dentro dela, os pontos da campanha toda (números =
        # soma de todos os jogos da edição); campeão e vice da lista em cima. Não a tabela da 1ª fase
        pub = None
    linhas = []
    if pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc,
                           "obs": r.get("obs", ""), "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        for (t_, c_), v_ in AJUSTES.items():   # BOL2-003: bônus e punições da nota da página, que o ajustes_sul não lê
            if t_ == e.temporada and c_ in clubes:
                aj_pub[c_] = v_
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # CO-001: vice da lista da RSSSF (coluna Runners Up) logo abaixo do campeão
    vice = clube(VICES[e.temporada], e.ano_inicio) if VICES.get(e.temporada) and campeao else None
    if vice and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas[2:]):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


VICES: dict[str, str] = {}
VICE_DECIDIDO: dict[str, str] = {}
# BOL2-003 (25/12/2026): ajuste de pontos da nota da página, conferido com a conta (pontos = 3V + E + ajuste) da tabela
AJUSTES: dict[tuple[str, str], tuple[int, str]] = {
    ("2012/13", "Sport Boys Warnes"): (2, "bônus (+2): Fase final: RSSSF bol2013, linhas 1043 e 1050: «[+2]»; o Flamengo x Sport "
                                          "Boys (1-1) contou como empate, mas os 3 pontos foram dados ao Sport Boys (o Flamengo "
                                          "usou estrangeiros demais): 5V 2E = 17 + 2 = 19, os pontos da tabela"),
    # BOL2-003 (revisão de 02/01/2027): o ajustes_sul não aplica a marca porque a linha não fecha (0V 0E - 3 = -3, não -2)
    ("2023", "Huayna Potosí Palcoco"): (-3, "punição (-3): Primeira fase, grupo 4: RSSSF bol2023 (tabela da linha 1317): "
                                            "«8 0 0 8 7-42 -2 [-3]»; 0V 0E 8D = 0 - 3 = -3. A página publica -2, que não "
                                            "fecha com a própria linha (seria 1 ponto - 3: a Wikipédia es dá 0-1-7, 8-40, 1 "
                                            "ponto, sem punição); os jogos (os mesmos 0-0-8, 7-42 da RSSSF) dão 0"),
}
OBS_CLASSIF: dict[tuple[str, str], str] = {}
REBAIXADOS: dict[str, set[str]] = {}
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao:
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


# Revisão de 30/12/2026 (parecer, parte 3, item 4): a nota da página em inglês sobre pênaltis e prorrogação ("4-2 pen", "aet",
# "a.e.t.", "penalties") entrava crua na observação. Traduzida no padrão das outras ligas (per-2 nota_pt, RC5-398; uru-3):
# "pênaltis 4-2" (os gols do mandante primeiro, como a página) e "com prorrogação"; o resto do texto fica como a página
# escreve. Sem os pênaltis nas colunas, os da nota vão para elas
_NOTA_PT = [
    (r"\(?\b(\d{1,2})-(\d{1,2}) on penalty shootout\)?", r"pênaltis \1-\2"),
    (r"\baet, (\d{1,2})-(\d{1,2}) pen\b", r"com prorrogação; pênaltis \1-\2"),
    (r"\b(\d{1,2})-(\d{1,2}) pen \(no extra time(?: played)?\)", r"pênaltis \1-\2 (sem prorrogação)"),
    (r"^(\S.*?) win (\d{1,2})-(\d{1,2}) on pen\b\.?", r"pênaltis \2-\3, vitória do \1"),
    (r"\b(\d{1,2})-(\d{1,2}) (?:on )?(?:pen|pens|penalties)\b\.?", r"pênaltis \1-\2"),
    (r"^(\S.*?) on pen\b\.?$", r"vitória do \1 nos pênaltis"),
    (r"\s*\(a\.e\.t\.\)", r"; com prorrogação"),
    (r"\ba\.e\.t\.|\baet\b", r"com prorrogação"),
    (r"(pênaltis \d{1,2}-\d{1,2})\]\s*\[", r"\1; "),   # ("2-3 pen]   [Monumental “U” Stadium, Lima", per-1 2020)
    (r"(pênaltis \d{1,2}-\d{1,2}) (?=[A-Z])", r"\1; "),
    (r"^(.+?) to Copa Libertadores$", r"\1 classificado para a Copa Libertadores"),
]


def nota_pt(x) -> None:
    """Traduz a nota da página do jogo x (pênaltis e prorrogação) e põe nas colunas os pênaltis que só a nota traz."""
    if not x or not x.nota:
        return
    n = x.nota
    for a, b in _NOTA_PT:
        n = re.sub(a, b, n)
    pens = re.findall(r"pênaltis (\d{1,2})-(\d{1,2})", n)
    if x.pen_m is None and x.pen_v is None and len(pens) == 1:
        x.pen_m, x.pen_v = int(pens[0][0]), int(pens[0][1])
    x.nota = n


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Segunda Divisão Boliviana", "nome_curto": "Boliviano 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "BOL", "pais_nome": "Bolívia", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Boliviano 2ª divisão",
        "menu_painel": "Bolívia · 2ª divisão", "do_painel": "da 2ª divisão boliviana", "o_painel": "a 2ª divisão boliviana",
        "observacao": "2ª divisão boliviana de 1989 a 2026: a Copa Simón Bolívar como torneio de acesso (1989-2010 e de "
                      "2016/17 em diante; o campeão sobe à 1ª divisão) e a Nacional B (2011/12 a 2015/16). Antes de 1989 não "
                      "houve 2º nível nacional. Uma edição por título da lista da RSSSF (2026 pela Wikipédia em espanhol). "
                      "Jogos da etapa nacional de 1998 em diante (em parte dos anos só as fases finais); 1989-1997 só com o "
                      "campeão e o vice. As ligas departamentais (Primera A) e a Copa Bolivia ficam de fora."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        if e.temporada in GRUPOS_DE_6:   # BOL2-021: o grupo de 6 com duas tabelas de 3 (A1 e A2) é um grupo só
            cl = defaultdict(set)
            for j in p["jogos"]:
                if j["fase"] == "" and re.fullmatch(r"[A-Z]\d", j["grupo"] or ""):
                    cl[j["grupo"][0]] |= {j["m"], j["v"]}
            for j in p["jogos"]:
                if j["fase"] == "":
                    if re.fullmatch(r"[A-Z]\d", j["grupo"] or ""):
                        j["grupo"] = j["grupo"][0]
                    elif not j["grupo"]:
                        g_ = [g for g, cs in cl.items() if j["m"] in cs and j["v"] in cs]
                        j["grupo"] = g_[0] if len(g_) == 1 else ""
        ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate"), nivel_fase(f),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            # (quadrangulares, hexagonais, octogonais etc. são grupos de pontos corridos, não mata-mata: CO-011)
            mata = eh_mata(f) and f != "Repechaje" and \
                not re.match(r"(Quadrangula|Hexagonal|Octogonal|Pentagona|Triangula)", f.split(": ")[-1])
            # BOL2-021: em 1998-2000 as três primeiras fases são rodadas eliminatórias de ida e volta ("First/Second/Third
            # Round ... qualify as best losers"), não fases de pontos corridos (só o tipo no fases.csv; a ordem da
            # classificação continua a da fase alcançada)
            mata = mata or (e.temporada in RODADAS_ELIMINATORIAS and f in ("", "Segunda fase", "Terceira fase"))
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = {"ligado": {}}   # a ESPN e o ogol não entram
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
            nota_pt(x)   # (pênaltis e prorrogação em português: revisão de 30/12/2026)
            if x and x.nota and not (j.get("obs") or "").startswith(x.nota + " "):   # (2000: "pênaltis 4-2" e "pênaltis 4-2 pela RSSSF ...")
                obs.append(x.nota)
            if j.get("obs"):   # observação da correção à mão (explicacoes.CORRIGE; BOL2-004, BOL2-005)
                obs.append(j["obs"])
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
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in (((r.get("aj_motivo") or   # ajustes_sul (parecer de 23/12/2026)
                                                                   "punição/bônus de pontos (tabela publicada)") if r["ajuste"] else ""),
                                                                   BONUS.get(e.temporada, {}).get(r["clube"], ""),
                                                                   OBS_CLASSIF.get((e.temporada, r["clube"]), "")) if x)])
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            so_tab = any(tb is x for x in p.get("so_tabela", []))   # ven-2: a tabela da fase sem jogos entra sempre
            if ch in vistas or (not so_tab and (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"))):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    pref = "wikipedia" if tb["fonte"].startswith("wiki") else "rsssf"
                    so_tabela[r["clube"]][f"{pref}:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("bol", "wiki")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if e.temporada in TOPS_FICHA:   # ven-2: o artilheiro da ficha da Wikipédia (2002/03 a 2016)
            jog, cls, ng = TOPS_FICHA[e.temporada]
            # per-2: só o link que é clube (em 2000 o segundo link é o outro artilheiro, empatado)
            cs = [x for x in (clube(c_, e.ano_inicio) for c_ in cls) if x]
            # com dois clubes na temporada (2002/03 a 2004/05), fica o primeiro da ficha; o outro vai para o relatório
            L["artilheiros"].append([e.temporada, jog, cs[0] if cs else "", ng, "Wikipédia (es), ficha da temporada"])
            if len(cs) > 1:
                d["log"].append(f"artilheiro {jog} ({ng}) jogou por {' e '.join(cs)} na temporada (ficha da Wikipédia); "
                                f"o artilheiros.csv leva o primeiro")
        elif tops:
            for jog, ctxt, ng in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, "RSSSF (coltops.html)"])
        elif e.temporada in TOPS_ES:
            nomes, ng = TOPS_ES[e.temporada]
            autores_ed = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            for jog in nomes:
                L["artilheiros"].append([e.temporada, jog, _clube_do_autor(jog, autores_ed), ng,
                                         "Wikipédia em espanhol (Categoría Primera A, Títulos por temporada)"])
        # BOL2-019 (25/12/2026, D-75): o goleador da lista do artigo "Copa Simón Bolívar (ascenso)" da Wikipédia es, quando a
        # 2ª fonte dá o mesmo jogador e os mesmos gols: a página da temporada (seção "Goleadores" ou a ficha) ou a contagem
        # dos gols com autor da RSSSF (um jogador só no topo)
        elif e.temporada in GOL_LISTA:
            jog_l, n_l = GOL_LISTA[e.temporada]
            seg = goleador_temporada(e.temporada)
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            topo = [(j_, c_, n_) for (j_, c_), n_ in cont.items() if n_ == max(cont.values())] if cont else []
            if seg and _mesmo_jogador(jog_l, seg[0]) and seg[2] == n_l:
                L["artilheiros"].append([e.temporada, jog_l, clube(seg[1], e.ano_inicio) or seg[1] if seg[1] else "", n_l,
                                         "Wikipédia (es): lista do artigo Copa Simón Bolívar (ascenso) e página da temporada"])
            elif len(topo) == 1 and _mesmo_jogador(jog_l, topo[0][0]) and topo[0][2] == n_l:
                L["artilheiros"].append([e.temporada, jog_l, topo[0][1], n_l,
                                         "lista do artigo Copa Simón Bolívar (ascenso) (Wikipédia es) e contagem dos gols com "
                                         "autor (RSSSF)"])
            else:
                d["log"].append(f"artilheiro: a lista da Wikipédia es dá {jog_l} ({n_l}); a 2ª fonte dá " +
                                (f"{seg[0]} ({seg[2]}) na página da temporada" if seg else
                                 "; ".join(f"{j_} ({n_})" for j_, _, n_ in topo) + " na contagem dos gols com autor" if topo else
                                 "nada") + ": sem artilheiro (D-75)")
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
        # sem classificação (edições só com o campeão): o vice da lista da RSSSF (ou da ficha da Wikipédia, 2025 e 2026)
        v_lista = VICES.get(e.temporada, "")
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else (clube(v_lista, e.ano_inicio) or "" if v_lista else "")
        n_clubes = max(len(d["clubes"]), len(final))   # 1991/92 a 1993/94: os clubes da tabela
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes or None, e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["Wikipédia (es)"] if e.wiki else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])), e.obs])
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes da classificação final e campeão e vice das edições sem jogos (só a lista de campeões), como na par-2
    for d in eds:
        e = d["e"]
        for r in d["final"]:
            if r["clube"] in CLUBES:
                so_tabela[r["clube"]][f"tabela:{r['clube']}"].append(e.ano_inicio)
        for nome_ in (d["camp_txt"], VICES.get(e.temporada, "") if len(d["final"]) < 2 else ""):
            if nome_ and (c_ := clube(nome_, e.ano_inicio)):
                so_tabela[c_][f"lista:{nome_}"].append(e.ano_inicio)
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # clube com jogos que também é campeão/vice de lista num ano sem jogos: o nome da lista entra nesses anos (D-03)
    for c in set(so_tabela) & usados:
        com_nome = {a for anos in nomes_fonte[c].values() for a in anos}
        for nf, anos in so_tabela[c].items():
            if nf.startswith("lista:") and (sem := [a for a in anos if a not in com_nome]):
                nomes_fonte[c][nf] += sem
    for c in sorted(usados):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov, cid, "BOL", "|".join(partes)])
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
            fase = tb["t"].fase if tb["fonte"].startswith(("bol", "wiki")) else ""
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
    linhas = ["# 2ª divisão boliviana (Copa Simón Bolívar, Nacional B) — coleta de dados", "",
              "Gerado por `python coleta/bol-2/importar.py`. Pacote em `data/coleta/bol-2/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível nacional, de 1989 a 2026. **Edições:** {n_ed}, uma "
              "por título da lista da RSSSF (`bolcuphist.html`): a Copa Simón Bolívar como torneio de acesso (1989-2010 e "
              "2016/17 em diante) e a Nacional B (2011/12 a 2015/16); 2026 pela Wikipédia em espanhol (D-30). Antes de 1989 "
              "não houve 2º nível nacional: a Copa Simón Bolívar de 1960-1976 foi o campeonato nacional (bol-1). Fora: as "
              "ligas departamentais que as páginas trazem antes ou depois da etapa nacional (Primera A, liga de La Paz) e a "
              "Copa Bolivia de 2012-2016 (acesso à Nacional B, o 3º nível).", "",
              f"**Edições sem jogos ({n_sem}):** 1989 a 1997: o campeão e o vice da lista.", "",
              "**Fontes:** RSSSF (etapa nacional da 2ª divisão nas páginas anuais em `data/coleta/bol-1/rsssf/`): jogos de "
              "1998 a 2025, com fases, grupos, datas e autores dos gols, e tabelas publicadas. Wikipédia em espanhol "
              "(`data/coleta/bol-2/wikipedia/`): jogos de 2009 em diante; em cada fase fica a fonte com mais jogos, e o "
              "jogo que as duas trazem com outro nome de fase entra uma vez; a ficha é a segunda fonte do campeão e do vice.", "",
              "**Clubes:** a identidade segue a da bol-1 (`coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a 2ª "
              "divisão estão em `coleta/bol-2/clubes_bol2.py`. Times reservas como \"<clube> (reservas)\".", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nas fases dela). A promoção contra a 1ª divisão é a fase "
              "\"Desempate da promoção (contra a 1ª divisão)\"; ela e os desempates não contam na tabela, e quem só joga "
              "desempates fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos (com "
              "as tabelas das fases que só têm tabela); o campeão e o vice da lista ficam em 1º e 2º. 3 pontos por vitória.", "",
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
    from campeoes_wiki import artilheiros as artilheiros_wiki
    TOPS_FICHA.update(artilheiros_wiki())
    from campeoes_wiki import goleadores_lista
    GOL_LISTA.update(goleadores_lista())
    from ler_rsssf import vices
    VICES.update(vices())
    from campeoes_wiki import vices as vices_wiki   # 2025 e 2026: a lista da RSSSF vai até 2024
    for _t, _v in vices_wiki().items():
        VICES.setdefault(_t, _v)
    VICES.update(VICE_DECIDIDO)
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
