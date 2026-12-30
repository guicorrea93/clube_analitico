"""Junta as fontes da 2ª divisão peruana (Segunda División, Intermedia, Segunda Profesional, Liga2) e grava o pacote em
data/coleta/per-2/pacote/ e o relatório em docs/coleta/per-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção da 2ª divisão das páginas anuais (data/coleta/per-1/rsssf/, só leitura): base de jogos, fases,
  grupos, rodadas, datas e autores dos gols de 1998 a 2026; tabelas publicadas (conferência; 1983 e 1993-1997 só elas); a
  lista de campeões (peru2champ.html, 1912-2026).
- Wikipédia em espanhol (páginas das temporadas ligadas no "Anexo:Campeones de la Segunda División del Perú"): a ficha é a
  segunda fonte do campeão e do vice e a fonte do artilheiro.
- A ESPN e o ogol não entram.

Uso: python coleta/per-2/importar.py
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
from clubes_per2 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (Apertura e Clausura) ficam no nível 0 e as
# fases dentro deles valem até 5: só a final do ano (sem prefixo) decide o título. Desempates, o grupo do rebaixamento e a
# promoção contra a 1ª divisão ficam no 0.
NIVEL_FASE = {"": 0, "Segunda fase": 1, "Desempate do 2º lugar": 0, "Desempate do acesso": 0, PROMOCAO: 0,
              "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Fase preliminar": 2, "Oitavas de final": 2,
              "Quartas de final": 3, "Quadrangulares semifinais": 4, "Liguillas": 4, "Fase final": 5, "Quadrangulares finais": 5,
              "Hexagonal final": 5, "Semifinal": 5, "Final": 6}


def nivel_fase(f: str) -> int:
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
TOPS_FICHA: dict[str, tuple[str, list[str], int]] = {}   # ven-2: campeoes_wiki.artilheiros()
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


# RC5-398 (revisão de 29/12/2026): a nota da página entrava crua na observação, com "aet, 3-4 pen" e os colchetes que o
# leitor comum junta ("3-4p][Municipal Stadium, Otuzco", "Non-scheduled] [awarded 3-0", "[***]"). Como nas outras ligas:
# "com prorrogação" ("aet"; "asdet", a prorrogação com gol de ouro de 2001), "pênaltis 3-4" (e, sem eles nas colunas, os
# pênaltis da nota nas colunas, como a página escreve o jogo), as partes separadas por "; " e sem as marcas de nota de
# rodapé ("[*]", "[***]"). O resto do texto fica como a página escreve
_PEN_NOTA = re.compile(r"^(\d{1,2})\s*-\s*(\d{1,2})\s*(?:p|pen|pens|penalties)\.?$", re.I)


def nota_pt(x) -> str:
    """Observação da nota da página do jogo x (RC5-398); acerta os pênaltis de x quando a nota os traz e as colunas não."""
    partes = []
    # ("][", "] [", as marcas "[***]" e o "]" que sobra no meio do texto, "Lima] (a.e.t.)", separam as partes)
    for bloco in re.split(r"\]\s*\[|\s*\[?\*+(?:\s*\*+)*\]\s*|\]\s*(?=\S)|;", x.nota or ""):
        itens = []
        for item in bloco.strip(" []").split(","):
            s = item.strip(" []")
            if not s or re.fullmatch(r"[\s*]+", s):
                continue
            if s.lower().strip("()") in ("aet", "a.e.t.", "a.e.t"):
                itens.append("com prorrogação")
            elif s.lower() == "asdet":
                itens.append("com prorrogação (gol de ouro)")
            elif (m := _PEN_NOTA.match(s)):
                if x.pen_m is None:
                    x.pen_m, x.pen_v = int(m.group(1)), int(m.group(2))
                itens.append(f"pênaltis {m.group(1)}-{m.group(2)}")
            else:
                itens.append(s)
        if itens:
            partes.append(", ".join(itens).replace("com prorrogação, pênaltis", "com prorrogação; pênaltis"))
    return "; ".join(partes)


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
    grupos_liguillas(e, p, tabs)


# (deixado pela parte 1b do parecer de 23/12/2026) 2024 e 2026: os jogos das liguillas vêm juntos, rodada por rodada, depois
# das tabelas dos grupos; o leitor só pegava o grupo do último título ("Group No Relegation B" -> "NO", em todos os jogos de
# 2026; nenhum em 2024). O grupo de cada jogo sai das tabelas da fase (os dois clubes na mesma tabela), com o nome do título
# "Group X" logo acima de cada uma na página (os "Group No Relegation A/B" de 2026 são os "Grupo Descenso A/B" da Wikipédia em
# espanhol). Clube que falta na tabela (FC San Marcos 2026, linha "-." que o leitor de tabelas não lê) fica no grupo dos
# adversários, quando todos são do mesmo grupo.
GRUPOS_LIGUILLAS = {"2024", "2026"}


def grupos_liguillas(e: Edicao, p: dict, tabs: dict) -> None:
    if e.temporada not in GRUPOS_LIGUILLAS or not tabs.get("Liguillas"):
        return
    from ler_rsssf import linhas as _linhas
    ls = _linhas(e.trechos[0][0])
    nome: dict[str, str] = {}
    for tb in p["tabelas"]:
        if tb["t"].fase != "Liguillas":
            continue
        rot = next((m.group(1).strip() for k in range(tb["t"].linha, max(0, tb["t"].linha - 6), -1)
                    if (m := re.match(r"^\s*Group\s+(.+?)\s*$", ls[k]))), "")
        rot = re.sub(r"[\"'“”«»]", "", rot).strip(" .:")
        rot = re.sub(r"(?i)^no relegation\s+", "Descenso ", rot)
        for r in tb["linhas"]:
            if r["clube"] and rot:
                nome.setdefault(r["clube"], rot)
    if not nome:
        return
    js = [j for j in p["jogos"] if j["fase"] == "Liguillas"]
    for c in {x for j in js for x in (j["m"], j["v"])} - set(nome):
        adv = {nome.get(j["v"] if j["m"] == c else j["m"]) for j in js if c in (j["m"], j["v"])}
        if len(adv) == 1 and None not in adv:
            nome[c] = adv.pop()
    # os grupos "Descenso" (2026) são o grupo do rebaixamento da fase, como o "Relegation Group" de 2024: fase própria (nível
    # 0 na ordem da classificação, abaixo dos grupos do título), com o grupo A ou B
    def fase_grupo(g: str) -> tuple[str, str]:
        return ("Grupo do rebaixamento", g.split()[-1]) if g.startswith("Descenso") else ("Liguillas", g)
    for j in js:
        g = nome[j["m"]] if nome.get(j["m"]) and nome.get(j["m"]) == nome.get(j["v"]) else ""
        j["fase"], j["grupo"] = fase_grupo(g) if g else ("Liguillas", "")
    for tb in p["tabelas"]:
        if tb["t"].fase == "Liguillas" and (gs := {nome.get(r["clube"]) for r in tb["linhas"]} - {None}) and len(gs) == 1:
            tb["t"].fase, tb["t"].grupo = fase_grupo(gs.pop())


# PER2-015 (24/12/2026): edições em que os jogos de grupos diferentes vêm juntos depois da última tabela da fase
FASE_PELA_TABELA = {"2025"}


def fase_pela_tabela(p: dict) -> Counter:
    """A "Second Stage" de 2025 (Championship Group A e B e Relegation Group) traz os jogos dos três grupos juntos, depois
    da tabela do Relegation Group: todos ficavam no grupo do rebaixamento. O jogo cujos dois clubes não estão juntos em
    nenhuma tabela da sua fase, e estão juntos numa tabela só de uma fase sem jogos, vai para essa fase e para o grupo da
    tabela (A, B na ordem da página)."""
    fases_j = {j["fase"] for j in p["jogos"]}
    tabs: dict[str, list[tuple[str, frozenset]]] = defaultdict(list)
    for tb in p["tabelas"]:
        cs = frozenset(r["clube"] for r in tb["linhas"] if r["clube"])
        if cs and all(cs != x for _, x in tabs[tb["t"].fase]):
            tabs[tb["t"].fase].append((tb["t"].grupo, cs))
    # as tabelas dos grupos da fase sem jogos e sem rótulo na página ("Championship Group A" lido sem a letra) levam a
    # letra, A e B na ordem: na classificação, os 1ºs de cada grupo antes dos 2ºs
    for f, ts in tabs.items():
        if f not in fases_j and len(ts) >= 2 and not any(g for g, _ in ts):
            letra = {cs: "ABCDEFGH"[k] for k, (_, cs) in enumerate(ts)}
            for tb in p["tabelas"]:
                cs = frozenset(r["clube"] for r in tb["linhas"] if r["clube"])
                if tb["t"].fase == f and cs in letra:
                    tb["t"].grupo = letra[cs]
            tabs[f] = [(letra[cs], cs) for _, cs in ts]
    movidos: Counter = Counter()
    for j in p["jogos"]:
        par = {j["m"], j["v"]}
        if not tabs.get(j["fase"]) or any(par <= cs for _, cs in tabs[j["fase"]]):
            continue
        alvo = [(f, k, g) for f, ts in tabs.items() if f not in fases_j for k, (g, cs) in enumerate(ts) if par <= cs]
        if len(alvo) != 1:
            continue
        f, k, g = alvo[0]
        movidos[(j["fase"], f)] += 1
        j["fase"], j["grupo"] = f, g or ("ABCDEFGH"[k] if len(tabs[f]) > 1 else "")
    return movidos


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    if e.temporada in FASE_PELA_TABELA:
        for (de, para), n in sorted(fase_pela_tabela(p).items()):
            log.append(f"PER2-015: {n} jogos de \"{de}\" vão para \"{para}\" (os dois clubes estão juntos na tabela dessa fase)")
    if not e.sem_jogos:   # ven-2: a tabela de fase sem jogos fica fora da conferência (entra na campanha, abaixo)
        fases_j0 = {j["fase"] for j in p["jogos"]}
        for tb in p["tabelas"]:
            if tb["t"].fase not in fases_j0:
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
    # PER2-014 (24/12/2026): os desempates (do rebaixamento, do 2º lugar, do título) ficam fora da campanha (plano de
    # coleta 2.2), como a promoção contra a 1ª divisão; o vencedor fica acima do perdedor (classificacao)
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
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
    # PER2-009, D-206 A (decisão do Guilherme, 23/12/2026): clube vendido no meio da temporada; a classificação leva uma
    # linha só com os jogos dos dois nomes (os jogos ficam com o nome de cada época)
    for velho, novo in FUNDE_CAMPANHA.get(e.temporada, {}).items():
        if velho in calc:
            x = calc.setdefault(novo, [0] * 6)
            for k_, n_ in enumerate(calc.pop(velho)):
                x[k_] += n_
            clubes = sorted((set(clubes) - {velho}) | {novo})
            log.append(f"D-206 A: a classificação soma os jogos do {velho} aos do {novo} (uma linha, {x[0]} jogos); "
                       f"na lista de jogos cada um fica com o nome da época")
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
        # 1930 e 1933 (PER2-002/003, 24/12/2026): a tabela agora é lida inteira, mas tem clubes sem cadastro na per-2
        # (clubes_per2.py, identidade): com buracos as posições e o vice sairiam errados; sem todos os clubes, não vale
        if pub is not None and any(not r["clube"] for r in pub["linhas"]):
            pub = None
    elif any(nivel[c] > 0 for c in clubes):
        # D-02 (A), CO-002: com fase final, a ordem é a da fase alcançada e, dentro dela, os pontos da campanha toda (números =
        # soma de todos os jogos da edição); campeão e vice da lista em cima. Não a tabela da 1ª fase
        pub = None
    linhas = []
    if pub:
        pj = e.pontos_jogo   # 1933: 3-2-1 (PER2-002, parecer de 23/12/2026)
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pj[0] + r["e"] * pj[1] + (r["d"] or 0) * pj[2]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           # linha sem a coluna de pontos (peru95, América Cochahuayco; PER2-001): pontos e ajuste vazios
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc if r["pts"] is not None else None,
                           "aj_motivo": MOTIVO_AJUSTE.get((e.temporada, r["clube"]), ""),
                           "obs": "; ".join(x for x in (r.get("obs", ""), "pontos 3-2-1 (vitória-empate-derrota)" if pj[1] == 2 else "") if x),
                           "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        # PER2-014, PER2-015: o vencedor de um desempate ou da disputa do 3º lugar fica logo acima do perdedor
        ordem_final.aplica_desempates(linhas, p["jogos"], lambda f: ordem_final.eh_desempate(f) or f == "Disputa do 3º lugar")
        # parte 3b do parecer de 23/12/2026 (como a chi-2 e a chi-3): quem jogou o "Grupo do rebaixamento" fica, entre eles,
        # na ordem da tabela publicada do grupo (com dois grupos, os 1ºs antes dos 2ºs), abaixo de quem não o jogou (D-02);
        # antes, pelos pontos da campanha. Muda 2024, 2025 e 2026 (as três com a tabela do grupo na RSSSF)
        ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, eh_mata, pv, com_jogos=True)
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
# PER2-006 (24/12/2026): 2012 com os W.O. lidos ("awd [0-3]", "nsj [3-0]"); a tabela da RSSSF (peru2012) dá o vice ao
# Deportivo Coopsol (35), e a Wikipédia em inglês (Liga 2, campeões) também. PER2-008 (parecer de 23/12/2026, item 2): com
# o -4 do Sport Áncash na campanha calculada (ajustes_sul), a conta dá o Coopsol em 2º sozinho (35 x 31): o vice forçado saiu
VICE_DECIDIDO: dict[str, str] = {}
OBS_CLASSIF: dict[tuple[str, str], str] = {
    ("2008", "Ayacucho"): "D-206 A (23/12/2026): o Inti Gas Deportes (Ica) da tabela da RSSSF (peru08: \"Olímpico Somos Perú "
                          "were renamed Inti Gas Deportes and moved from Lima to Ica during the season\"; o Ayacucho FC comprou "
                          "a vaga em 2008): uma linha com os 27 jogos, 10 como Olímpico Somos Perú e 17 como Inti Gas",
}
# PER2-009, D-206 A: temporada -> {nome dos jogos de antes da venda: clube da classificação}
FUNDE_CAMPANHA: dict[str, dict[str, str]] = {"2008": {"Olímpico Somos Perú": "Ayacucho"}}
# PER2-002 (parte 2b): diferença de pontos da tabela publicada que não é punição (1933: W.O. vale 0 ponto, não 1)
MOTIVO_AJUSTE: dict[tuple[str, str], str] = {
    ("1933", "Peruvian Boys"): "W.O. vale 0 ponto (a derrota em campo vale 1 no 3-2-1): perdeu um jogo por W.O. "
                               "(Wikipédia em espanhol, División Intermedia 1933)",
    ("1933", "Juventud Chorrillos"): "retirou-se depois de 3 jogos (Wikipédia em espanhol, División Intermedia 1933): as 17 "
                                     "derrotas da tabela valem 0 ponto (W.O.), não 1",
}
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


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Segunda Divisão Peruana", "nome_curto": "Peruano 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "PER", "pais_nome": "Peru", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Peruano 2ª divisão",
        "menu_painel": "Peru · 2ª divisão", "do_painel": "da 2ª divisão peruana", "o_painel": "a 2ª divisão peruana",
        "observacao": "2ª divisão peruana de 1912 a 2026, com o torneio de cada época: as ligas de Lima (Segunda División "
                      "1912-1925, División Intermedia 1926-1934, Primera División B 1936-1940, Segunda División 1943-1972), a "
                      "Segunda División de 1983-1987 e a Intermedia de 1984 e 1985, a Segunda Profesional (1988-2018) e a "
                      "Liga2 (2019 em diante), aberta aos clubes de fora de Lima a partir de 2006. Uma edição por título da "
                      "lista da RSSSF; os anos com dois campeões (1949, 1986, 1987) em duas edições. A Copa Perú fica de fora. "
                      "Jogos de 1998 a 2026; antes, o campeão (e o vice até 1934), com as tabelas de 1983 e 1993-1997."},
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
                not re.match(r"(Quadrangula|Hexagonal|Octogonal|Pentagona|Triangula)", f.split(": ")[-1])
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
            nota_obs = nota_pt(x) if x and x.nota else ""   # RC5-398: em português e sem os "]["
            if nota_obs:
                obs.append(nota_obs)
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
                        autor_ed += 1 if g["jogador"] else 0   # PER2-023: autor desconhecido ("X or Y") não conta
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
            data, obs = suspenso(x, data, gm, esp, obs, cru=nota_obs if x else None)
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("peru", "wiki")) else "classificação final",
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
            # PER2-022 (parecer de 23/12/2026, parte 2b; D-75): a ficha só vale com uma 2ª fonte que confira, a contagem dos
            # gols com autor da RSSSF (mesmo sobrenome, mesmo número de gols); o clube sai dessa contagem quando a ficha não o
            # traz. Sem a 2ª fonte, ou com número diferente, fica de fora (no relatório)
            _sem = lambda s: "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch)).split()
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            conf = sorted((n_, c_) for (n_, c_), x_ in cont.items() if x_ == ng and _sem(jog) and _sem(jog)[-1] in _sem(n_))
            if not conf:
                mais = max((x_ for (n_, _), x_ in cont.items() if _sem(jog) and _sem(jog)[-1] in _sem(n_)), default=0)
                d["log"].append(f"artilheiro da ficha da Wikipédia ({jog}, {ng}) fora (D-75): " +
                                (f"a contagem dos gols com autor da RSSSF dá {mais}" if mais else
                                 "sem 2ª fonte que confira (a contagem dos gols com autor da RSSSF não o tem)"))
            else:
                cs = cs or [conf[0][1]]
                # com dois clubes na temporada (2002/03 a 2004/05), fica o primeiro da ficha; o outro vai para o relatório
                L["artilheiros"].append([e.temporada, jog, cs[0] if cs else "", ng,
                                         "Wikipédia (es), ficha da temporada, conferida com a contagem dos gols com autor (RSSSF)"])
            if conf and len(cs) > 1:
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
        L["clubes"].append([c, prov, cid, "PER", "|".join(partes)])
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
            fase = tb["t"].fase if tb["fonte"].startswith(("peru", "wiki")) else ""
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
    linhas = ["# 2ª divisão peruana (Segunda División, Segunda Profesional, Liga2) — coleta de dados", "",
              "Gerado por `python coleta/per-2/importar.py`. Pacote em `data/coleta/per-2/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1912 a 2026. **Edições:** {n_ed}, "
              "uma por título da lista de campeões da RSSSF (`peru2champ.html`): as ligas de Lima até 1972 (Segunda División, "
              "División Intermedia, Primera División B, Segunda División), a Segunda División de 1983 a 1987 e a Intermedia "
              "de 1984 e 1985 (na lista da Región IX; a Wikipédia em espanhol conta esses campeões como da 2ª divisão), a "
              "Segunda Profesional (1988-2018) e a Liga2 (2019 em diante). Os anos com dois campeões na lista (1949, 1986, "
              "1987) viram duas edições (\"1949 I\" e \"1949 II\"), como a col-2 em 2025 (decisão do Guilherme). Fora: a "
              "Copa Perú (torneio amador nacional, à parte) e a Región IX de 1973 a 1983 (fase regional da Copa Perú). Sem "
              "torneio: 1921, 1927, 1937-1938, 1941-1942 e 1973-1982.", "",
              f"**Edições sem jogos ({n_sem}):** 1912 a 1997: o campeão (e o vice até 1934) da lista; 1983 e 1993 a 1997 "
              "com as tabelas da RSSSF.", "",
              "**Divergências com a Wikipédia em espanhol (fica a RSSSF):** 1929 (RSSSF Sportivo Uruguay, Wikipédia Lawn "
              "Tennis), 1936 (Telmo Carbajo x Deportivo Municipal), 1940 (Telmo Carbajo x Santiago Barranco e Telmo Carbajo); "
              "a Wikipédia dá campeões em 1937, 1938, 1941, 1942 e 1973, anos sem torneio na RSSSF; em 1949, 1986 e 1987 dá "
              "um campeão só.", "",
              "**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/per-1/rsssf/`): base de jogos de "
              "1998 a 2026, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). "
              "Wikipédia em espanhol (`data/coleta/per-2/wikipedia/`): a ficha de cada temporada é a segunda fonte do "
              "campeão e do vice e a fonte do artilheiro.", "",
              "**Clubes:** a identidade segue a da per-1 (`coleta/per-1/clubes_per.py`); os clubes que só jogaram a 2ª "
              "divisão estão em `coleta/per-2/clubes_per2.py`. Times reservas como \"<clube> (reservas)\".", "",
              "**Regras:** o placar é o da RSSSF. A promoção contra a 1ª divisão é a fase \"Desempate da promoção (contra a "
              "1ª divisão)\"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da "
              "classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase "
              "alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1992 e 3 a "
              "partir de 1993.", "",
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
