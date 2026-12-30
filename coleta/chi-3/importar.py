"""Junta as fontes do 3º nível chileno (Tercera División, Segunda División Profesional) e grava o pacote em
data/coleta/chi-3/pacote/ e o relatório em docs/coleta/chi-3.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção do 3º nível das páginas anuais (data/coleta/chi-1/rsssf/, só leitura): jogos e tabelas de
  1981, 1982 e 1994 a 2011; a lista de campeões da Tercera (chile3champ.html, 1981-2011).
- Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py; páginas "Tercera División de Chile <ano>", "Tercera División
  A de Chile <ano>", "Segunda División Profesional de Chile <temporada>" e "Liga de Segunda 2026"): as tabelas (e os
  poucos jogos) de 1983 a 1993 e os jogos e tabelas de 2012 em diante; o historial dos artigos "Tercera División A de
  Chile" e "Liga de Segunda" é a segunda fonte do campeão, a fonte do vice e a fonte do campeão de 2012 em diante.
- A ESPN e o ogol não têm o 3º nível chileno.

Uso: python coleta/chi-3/importar.py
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
from clubes_chi3 import CLUBES, clube  # noqa: E402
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
              "Hexagonal final": 5, "Semifinal": 5, "Final": 6,
              "Desempate da vaga": 0}   # CHI3-003 (2026, a "Promoción")
# ("Terceira fase" fica sem nível, como antes: na RSSSF de 1995 a "Third Stage" tem a liguilla final do rebaixamento, e com
# nível 2 os clubes dela subiam acima dos da segunda fase)


def nivel_fase(f: str) -> int:
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


# CHI3-011 (parte 3b, 25/12/2026): edições da RSSSF cujas tabelas têm fase e grupo pela seção da página
# (ler_rsssf.TABELAS_FASE): entram como as edições da Wikipédia (a fase só com a tabela conta como fase alcançada, o grupo do
# rebaixamento fica abaixo de todos, a fase vai para o fases.csv)
TABELAS_NOMEADAS = {"1994", "1995", "1996"}


def usa_tabelas(e: Edicao) -> bool:
    return not e.trechos or e.temporada in TABELAS_NOMEADAS


# CHI3-013 (parte 3b): torneio preliminar da edição (2003: o Apertura dá bônus para o Clausura, que decide o título): as
# fases dele não contam como fase alcançada
PRELIMINAR = {"2003": "Apertura"}


def nivel_ed(e: Edicao, f: str) -> int:
    if e.temporada in PRELIMINAR and f.split(": ", 1)[0] == PRELIMINAR[e.temporada]:
        return 0
    return nivel_fase(f)


# CHI3-005 e CHI3-006 (parte 3b, 25/12/2026): 1997 e 1998, tabelas da RSSSF só com os pontos (1997) ou com J, pontos e
# saldo (1998), que o leitor comum não lê: a classificação final as lê aqui. (página, linha inicial, linha final, fase,
# nível da fase alcançada)
SO_PONTOS: dict[str, list[tuple[str, int, int, str, int]]] = {
    "1997": [("chile97", 928, 979, "", 0), ("chile97", 981, 1025, "Segunda fase", 0),
             ("chile97", 1026, 1041, "Quadrangulares semifinais", 4)],
    "1998": [("chile98", 1002, 1038, "", 0), ("chile98", 1039, 1055, "Segunda fase", 4)],
}
_GRUPO_SP = {"northern group": "Norte", "north group": "Norte", "central group": "Centro", "central-southern group": "Centro-Sul",
             "southern group": "Sul", "south group": "Sul", "zone 1": "Zona 1", "zone 2": "Zona 2"}
_LINHA_SP = re.compile(r"^\s*(\d+)\.\s*(.+?)\s*([*+#]*)\s{2,}(?:(\d+)\s+)?(\d+)(?:\s+([+-]?\d+))?\s*$")
# grafias da RSSSF que a regra geral não lê: chile98:1033 "Curics Unido" (o Curicó Unido do grupo Sul; es_1998)
_NOMES_SP = {"Curics Unido": "Curicó Unido"}


def tabelas_so_pontos(e: Edicao, log: list[str]) -> list[dict]:
    """As linhas das tabelas de SO_PONTOS: {fase, grupo, k (posição no grupo, 0 = 1º), clube, j, pts, saldo, marca}."""
    saida = []
    for pg, ini, fim, fase, nv in SO_PONTOS.get(e.temporada, []):
        ls = linhas_rsssf(pg)
        grupo, k = "", 0
        for n in range(ini, fim):
            s = re.split(r"\s{2,}", ls[n].strip())[0]   # "North Group                     GP      PTS."
            if s.lower() in _GRUPO_SP:
                grupo, k = _GRUPO_SP[s.lower()], 0
                continue
            m = _LINHA_SP.match(ls[n])
            if not m:
                continue
            nome = m.group(2).strip()
            c = clube(_NOMES_SP.get(nome, nome), e.ano_inicio)
            if not c:
                log.append(f"clube da tabela {pg}:{n} não reconhecido: {nome}")
                continue
            saida.append({"fase": fase, "nivel": nv, "grupo": grupo, "k": k, "clube": c, "nome": nome, "linha": n, "pagina": pg,
                          "j": int(m.group(4)) if m.group(4) else None, "pts": int(m.group(5)),
                          "saldo": int(m.group(6)) if m.group(6) else None, "marca": m.group(3)})
            k += 1
    return saida


def classificacao_so_pontos(e: Edicao, p: dict, calc: dict, nivel: dict, clubes: list[str]) -> list[dict]:
    """D-02 com as tabelas de SO_PONTOS: fase alcançada (a dos jogos ou a da tabela); na fase mais alta, a posição no grupo
    e os pontos dela (a dos jogos: ordem_fases, com a tabela publicada da liguilla); depois a campanha toda (pontos e saldo
    das tabelas mais os dos jogos, sem os desempates). Números: J (quando todas as tabelas do clube dão) e pontos; V, E, D e
    gols vazios (as tabelas não dão)."""
    pv = e.pontos_vitoria
    tabs = p["so_pontos"]
    fg = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
    paginas = sorted({t["pagina"] for t in tabs})
    so_j = all(t["j"] is not None for t in tabs)
    linhas = []
    for c in sorted(set(clubes) | {t["clube"] for t in tabs}):
        ts = [t for t in tabs if t["clube"] == c]
        x = calc.get(c, [0] * 6)
        lvl = max([nivel[c]] + [t["nivel"] for t in ts])
        pos_t = max(((t["nivel"], t["k"], -t["pts"], -(t["saldo"] or 0)) for t in ts if t["nivel"] > 0), default=None)
        chave_f = fg[c][1:] if c in fg and fg[c][0] == lvl else (pos_t[1:] if pos_t and pos_t[0] == lvl else (99,))
        pts = sum(t["pts"] for t in ts) + x[1] * pv + x[2]
        j = sum(t["j"] for t in ts) + x[0] if so_j else None
        saldo = sum(t["saldo"] or 0 for t in ts) + x[4] - x[5]
        linhas.append({"clube": c, "j": j, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": pts, "ajuste": None,
                       "obs": "", "_k": (-lvl, *chave_f, -pts, -saldo, c),
                       "fonte": f"RSSSF ({', '.join(paginas)}: tabelas só com {'J, pontos e saldo' if so_j else 'os pontos'}; "
                                "D-02) e jogos"})
    linhas.sort(key=lambda r: r.pop("_k"))
    return linhas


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
    # RC5-503: fases em que o grupo de cada jogo sai das tabelas da página (rótulo da tabela -> rótulo do grupo)
    for fase, renome in GRUPOS_PELA_TABELA.get(e.temporada, {}).items():
        ts = tabs.get(fase, [])
        assert len(ts) >= 2 and all(not (a & b) for k, (_, a) in enumerate(ts) for _, b in ts[k + 1:]), \
            f"RC5-503: as tabelas de {fase!r} em {e.temporada} mudaram"
        nome = {c: renome.get(g, g) for g, cs in ts for c in cs}
        for j in p["jogos"]:
            if j["fase"] == fase:
                assert nome.get(j["m"]) and nome.get(j["m"]) == nome.get(j["v"]), \
                    f"RC5-503: {j['m']} x {j['v']} fora dos grupos de {fase!r} ({e.temporada})"
                j["grupo"] = nome[j["m"]]


# RC5-503 (30/12/2026): 2008, os grupos depois da Second Phase (chile08:3240-3559). Os jogos herdavam o rótulo do título de
# cima: o "Grupo Nº5 - Repechaje Phase" (os 6 perdedores do centro e do sul na Second Phase; chile08:3240) ficava sem
# grupo, o "Grupo 5 - Norte" (os 2 do norte, Universidad Arturo Prat x Unión Bellavista; chile08:3335) com "5", e os quatro
# "Relegation Groups" (chile08:3353-3389; 6, 4, 4 e 6 clubes) todos com "4" (o rótulo da última tabela, que vem antes das
# rodadas). Agora o grupo de cada jogo é o da tabela da página que tem os dois clubes: "Repechaje" e "Repechaje Norte" (a
# página chama os dois de "Grupo 5") e 1 a 4. A Primeira fase está certa: Group 1 com 14 clubes (26 rodadas) e Groups 2 a 4
# com 8 (21 jogos, três turnos), chile08:2348-2399
GRUPOS_PELA_TABELA: dict[str, dict[str, dict[str, str]]] = {
    "2008": {"Grupo do rebaixamento": {"": "Repechaje", "5": "Repechaje Norte"}},
}


# CHI3-012 (24/12/2026): fase da Wikipédia que é outra coisa na edição. 2017 Transición: a "Final por el ascenso" (Melipilla,
# vice da 2016/17, x Vallenar, campeão do Transición) vale o acesso, não o título (es_2017-T; plano de coleta 2.2)
RENOMEIA_FASE: dict[tuple[str, str], str] = {("2017 Transición", "Final"): "Desempate do acesso"}


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    for j in p["jogos"]:
        j["fase"] = RENOMEIA_FASE.get((e.temporada, j["fase"]), j["fase"])
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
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
    # CHI3-012 (24/12/2026): os desempates (do título, do rebaixamento, da vaga, do acesso) ficam fora da campanha (plano
    # de coleta 2.2), como a promoção contra a 1ª divisão; o vencedor fica acima do perdedor (classificacao)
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
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], nivel_ed(e, j["fase"]))   # CHI3-013: sem as fases do torneio preliminar (2003)
    # CHI3-003, CHI3-004 (25/12/2026; como o CHI2-003 da chi-2): a fase só com a tabela publicada (as liguillas do acesso da
    # Wikipédia) também conta como fase alcançada. Nas edições da Wikipédia (sem trechos da RSSSF) e, desde a parte 3b
    # (CHI3-011), nas de 1994 a 1996, com a fase e o grupo de cada tabela pela seção da página (TABELAS_NOMEADAS); nas outras
    # da RSSSF as tabelas da "Second Stage" juntam os grupos do acesso e os do rebaixamento numa fase só
    for tb in (p.get("so_tabela", []) if usa_tabelas(e) else []):
        for r in tb["linhas"]:
            nivel[r["clube"]] = max(nivel[r["clube"]], nivel_fase(tb["t"].fase))
    # fases que só têm a tabela (sem jogos): entram no fases.csv (CHI3-011, parte 3b), com os grupos e a linha da 1ª tabela
    fases_tab: dict[str, dict] = {}
    for tb in (p.get("so_tabela", []) if usa_tabelas(e) else []):
        if tb["t"].fase not in fases:
            ft = fases_tab.setdefault(tb["t"].fase, {"grupos": set(), "linha": tb["t"].linha})
            ft["grupos"].add(tb["t"].grupo or "")
            ft["linha"] = min(ft["linha"], tb["t"].linha)
    if e.temporada in SO_PONTOS:   # CHI3-005 (parte 3b): 1997 e 1998
        p["so_pontos"] = tabelas_so_pontos(e, log)
        clubes = sorted(set(clubes) | {t["clube"] for t in p["so_pontos"]})
        for t in p["so_pontos"]:
            if t["fase"] not in fases:
                ft = fases_tab.setdefault(t["fase"], {"grupos": set(), "linha": t["linha"]})
                ft["grupos"].add(t["grupo"])
    p["fases_tab"] = fases_tab
    fases = fases | set(fases_tab)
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
    if e.temporada in SO_PONTOS:   # CHI3-005 e CHI3-006 (parte 3b): 1997 e 1998
        linhas = classificacao_so_pontos(e, p, calc, nivel, clubes)
    elif pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc,
                           "obs": r.get("obs", ""), "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
    else:
        notas = ordem_final.notas_rebaixamento(p)   # "Relegated" das tabelas da página
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        aj_pub.update({c: v for (t, c), v in AJUSTES_DECIDIDOS.items() if t == e.temporada})   # CHI3-008
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        # CHI3-013 (parte 3b): 2003, com o nível de cada fase da edição (as do Apertura, torneio preliminar, valem 0)
        niveis = NIVEL_FASE if e.temporada not in PRELIMINAR else \
            {f: nivel_ed(e, f) for f in {j["fase"] for j in p["jogos"]} | set(NIVEL_FASE)}
        fases = ordem_final.ordem_fases(p, p["jogos"], niveis, eh_mata, pv,
                                        fases_tabela={tb["t"].fase for tb in p.get("so_tabela", [])} if usa_tabelas(e) else set())
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        # CHI3-012: o vencedor do desempate do título, do 2º lugar, da vaga ou do rebaixamento fica acima do perdedor; o do
        # acesso não (2017 Transición: o Melipilla, vice da 2016/17, contra o campeão; fica pela campanha)
        ordem_final.aplica_desempates(linhas, p["jogos"], lambda f: ordem_final.eh_desempate(f) and "acesso" not in f)
        if usa_tabelas(e):   # as edições da Wikipédia (1983-1993, 2012 em diante) e 1994-1996 (CHI3-011, parte 3b)
            _ordem_rebaixamento(p, linhas, nivel, pv)
            # 1995: a liguilla final do rebaixamento (os dois últimos de cada grupo do rebaixamento) vai para o fim, na ordem
            # da tabela dela (caíram os dois últimos, Unión Veterana e Deportes Maipo)
            ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, eh_mata, pv,
                                           fases_tabela={tb["t"].fase for tb in p.get("so_tabela", [])},
                                           fase="Liguilla final do rebaixamento")
            if e.temporada in ORDEM_FIM:   # 1994: os quatro do play-off final do rebaixamento, sem tabela
                fim_ = [r for c in ORDEM_FIM[e.temporada][0] for r in linhas if r["clube"] == c]
                linhas[:] = [r for r in linhas if r not in fim_] + fim_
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


def _ordem_rebaixamento(p: dict, linhas: list[dict], nivel: dict, pv: int) -> None:
    """CHI3-003, CHI3-011 (25/12/2026): os clubes que terminaram no grupo do rebaixamento (as liguillas do descenso da
    Wikipédia) ficam, entre eles, na ordem desse grupo (a tabela publicada; com vários grupos, os 1ºs de cada grupo antes
    dos 2ºs), e não pelos pontos da campanha: assim quem caiu fica abaixo de quem ficou (2026: o Santiago Morning, 6º da
    liguilla, ficava acima do Provincial Ovalle, 4º). O bloco vai para o fim da classificação, abaixo de quem não jogou o
    grupo (D-02: os grupos do rebaixamento abaixo de todos; 1987: o Deportes Maipo, da liguilla do descenso, ficava acima de
    clubes que se salvaram na primeira fase)."""
    # (sem a tabela publicada do grupo, 2015/16: só os jogos, ficam os pontos da campanha). Desde a parte 3a do parecer de
    # 23/12/2026 é o ordem_final.ordem_rebaixamento, comum (a chi-2 também usa)
    ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, eh_mata, pv,
                                   fases_tabela={tb["t"].fase for tb in p.get("so_tabela", [])})


# CHI3-008 (25/12/2026): punição que vem da nota da página: (temporada, clube) -> (ajuste, motivo); vale no lugar do ajustes_sul
AJUSTES_DECIDIDOS: dict[tuple[str, str], tuple[int, str]] = {
    ("2024", "Deportes Melipilla"): (-3, "pontos tirados (-3): desafiliação de 23/01/2025 (Tribunal de Disciplina da ANFP), "
                                         "que tirou também o título; Wikipédia em espanhol (Segunda División Profesional de "
                                         "Chile 2024, seção \"Final\")"),
}
# CHI3-011 (parte 3b, 25/12/2026): clubes que vão para o fim da classificação, nessa ordem, com a prova. 1994: os dois
# últimos de cada grupo do rebaixamento ("#", chile94:838-845) jogaram o "final play-off for relegation", que a página não
# traz (só o resultado: "Juventud O'higgins and Defensor Casablanca are relegated to the 4th level. Iberia and Maipo stay
# in 3rd", chile94:855-856); entre os que ficaram e entre os que caíram, a ordem do grupo
ORDEM_FIM: dict[str, tuple[list[str], str]] = {
    "1994": (["Iberia", "Deportes Maipo", "Juventud O'Higgins", "Defensor de Casablanca"], "RSSSF chile94:838-856"),
    # 1996: o Mulchén Unido abandonou na primeira fase ("+ Quit the tournament", chile96:1223 e 1227) e não jogou a segunda
    "1996": (["Mulchén Unido"], "RSSSF chile96:1223, 1227"),
}
# CHI3-006 (parte 3b): rebaixados que o rebaixados_sul não lê (a marca "+" da tabela, com a legenda "+ Relegated" embaixo),
# conferidos com a Wikipédia da temporada seguinte: temporada -> {clube: prova}
REBAIXADOS_MAO: dict[str, dict[str, str]] = {
    "1997": {"Arsenal de Recoleta": "RSSSF chile97:1003 e 1024 (\"+ Relegated\"); es_1998, \"Descendidos a Cuarta División "
                                    "1998\": Arsenal de Recoleta, 8º da zona Centro (\"retornó a su asociación de origen\")",
             "Deportes Rengo": "RSSSF chile97:1012 e 1024 (\"+ Relegated\"); es_1998, \"Descendidos a Cuarta División 1998\": "
                               "Deportes Rengo, 6º da zona Centro-Sul (\"disuelto\")"},
}
# Guilherme, 26/12/2026 (opção A): o Deportes Los Andes de 1993-1997 é o Trasandino (es_1998: "Deportes Los Andes cambió su
# nombre a Trasandino de Los Andes"; clubes_chi3.py). Nesses anos ele só tem tabelas: os nomes delas (o nome da época) vão
# para o nomes_fonte do clubes.csv, como os dos jogos
NOMES_DA_EPOCA = {"Trasandino"}
# observação de um jogo (temporada, texto do jogo "página:linha") -> nota
OBS_JOGO: dict[tuple[str, str], str] = {
    # CHI3-005 (parte 3b): os dois jogos da final de 1998 (a mesma linha da página)
    ("1998", "chile98:1057"): "sem data: a RSSSF dá a final entre 29/11 e 08/12/1998 (\"FINAL (Nov 29 - Dec 8)\") e a "
                              "Wikipédia em espanhol, 25/11 (ida) e 29/11/1998 (volta): as fontes não fecham",
}
# CHI3-018 (parte 3b, 25/12/2026): "[in X]" da RSSSF é a cidade do jogo (vai para a coluna cidade) e "[at X]" já está no
# estádio (sai da observação); grafias da página com erro de digitação
_CIDADE_GRAFIA = {"Melipillla": "Melipilla", "Reinaico": "Renaico", "Maria Pinto": "María Pinto",
                  "Santa Barbara": "Santa Bárbara"}


def _local_da_nota(nota: str, tem_local: bool) -> tuple[str, str | None]:
    partes, cidade = [], None
    for parte in nota.split("; "):
        s = parte.strip()
        if (m := re.fullmatch(r"(?:played )?in ([A-ZÁÉÍÓÚÑ][^\d\],;]*?)", s)) and cidade is None:
            cidade = _CIDADE_GRAFIA.get(m.group(1).strip(), m.group(1).strip())
            continue
        if tem_local and re.fullmatch(r"at [A-ZÁÉÍÓÚÑ][^\d\],;]*", s):
            continue
        partes.append(parte)
    return "; ".join(partes), cidade


VICES: dict[str, str] = {}
VICE_DECIDIDO: dict[str, str] = {}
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


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Terceira Divisão Chilena", "nome_curto": "Chileno 3ª div.", "tipo": "liga", "nivel": 3,
        "pais": "CHI", "pais_nome": "Chile", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Chileno 3ª divisão",
        "menu_painel": "Chile · 3ª divisão", "do_painel": "da 3ª divisão chilena", "o_painel": "a 3ª divisão chilena",
        "observacao": "3º nível chileno de cada época, de 1981 a 2026: a Tercera División (1981-2011; Tercera A de 2009 em "
                      "diante) e a Segunda División Profesional (2012 em diante; Liga de Segunda em 2026). Uma edição por "
                      "título (lista da RSSSF até 2011; historial da Wikipédia em espanhol de 2012 em diante); 1985 com "
                      "Apertura e Clausura e os torneios de Transición de 2013 e 2017 à parte. Times B dos clubes da 1ª "
                      "entram como clube à parte (\"<clube> (reservas)\"). Jogos de 1981-1982, 1997 e 1999-2026 (1983-1996 "
                      "quase só as tabelas; 2012 e 2026 só as tabelas e a promoção)."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        ftab = p.get("fases_tab", {})   # CHI3-011 (parte 3b): fases só com a tabela publicada
        ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate"), nivel_fase(f),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]),
                                                   default=ftab[f]["linha"] if f in ftab else 0)))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            if not js and f in ftab:
                grupos = sorted(ftab[f]["grupos"] - {""})
            # (quadrangulares, hexagonais, octogonais etc. são grupos de pontos corridos, não mata-mata: CO-011)
            mata = eh_mata(f) and f != "Repechaje" and (js or f not in ftab) and \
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
            cidade_nota = None
            if x and x.nota:
                nota_ = x.nota
                if not x.texto.startswith("wiki"):   # CHI3-018 (parte 3b): o local da RSSSF sai da observação
                    nota_, cidade_nota = _local_da_nota(nota_, bool(x.local))
                obs.append(nota_)
            obs.append(OBS_JOGO.get((e.temporada, x.texto), "") if x else "")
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
            cidade = (ex or {}).get("cidade") or cidade_nota
            rodada, data, hora = (x.rodada if x else None), (x.data if x else ex.get("data")), None
            base = ("wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else \
                ("wikipedia" if ex["fonte_id"].startswith("wikipedia") else "rsssf")   # EXTRAS da Wikipédia (2024)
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
                                  x.pen_m if x else ex.get("pen_m"), x.pen_v if x else ex.get("pen_v"), esp, estadio, cidade, publico,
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("chile", "wiki")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if e.temporada in TOPS_FICHA:   # ven-2: o artilheiro da ficha da Wikipédia (2002/03 a 2016)
            jog, cls, ng = TOPS_FICHA[e.temporada]
            cs = [clube(c_, e.ano_inicio) or c_ for c_ in cls]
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
            # (26/12/2026) clube juntado a outro com o nome de outra época: os nomes das tabelas desses anos também entram
            ok = nf.startswith("lista:") or (c in NOMES_DA_EPOCA and not nf.startswith("tabela:"))
            if ok and (sem := [a for a in anos if a not in com_nome]):
                nomes_fonte[c][nf] += sem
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
            fase = tb["t"].fase if tb["fonte"].startswith(("chile", "wiki")) else ""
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
    linhas = ["# 3ª divisão chilena (Tercera División, Segunda División Profesional) — coleta de dados", "",
              "Gerado por `python coleta/chi-3/importar.py`. Pacote em `data/coleta/chi-3/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível de cada época, de 1981 a 2026. **Edições:** {n_ed}: a "
              "Tercera División de 1981 a 2011 (Tercera A de 2009 em diante), uma por título da lista da RSSSF "
              "(`chile3champ.html`; 1985 com Apertura e Clausura), e a Segunda División Profesional de 2012 em diante, uma por "
              "título do historial do artigo \"Liga de Segunda\" da Wikipédia em espanhol (os torneios de Transición de 2013 e "
              "2017 à parte). A \"Tercera\" de 2012 da lista da RSSSF (Trasandino) já era o 4º nível e fica de fora.", "",
              f"**Edições sem jogos ({n_sem}):** nenhuma sem tabela ou campeão: de 1983 a 1996 a Wikipédia e a RSSSF dão quase só "
              "as tabelas (e o campeão e o vice do historial).", "",
              "**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/chi-1/rsssf/`): jogos e tabelas de 1981, "
              "1982 e 1994 a 2011. Wikipédia em espanhol (`data/coleta/chi-3/wikipedia/`): tabelas de 1983 a 1993 e jogos e "
              "tabelas da Segunda División Profesional; o historial dos artigos é a fonte do vice.", "",
              "**Clubes:** a identidade segue a chi-1, a chi-copa e a chi-2 (`coleta/chi-2/clubes_chi2.py`), com as regras da "
              "chi-3 antes (`coleta/chi-3/clubes_chi3.py`) e as abreviações da RSSSF por extenso (\"Dep.\", \"Mun.\", \"G.\", "
              "\"U\" de Unido); cidade e região pelas tabelas da RSSSF e pelas tabelas de participantes da Wikipédia. Times B "
              "dos clubes da 1ª como \"<clube> (reservas)\" (também \"Colo Colo Junior\", \"Stgo. Wanderers\", \"U. Católica\" e "
              "\"O'Higgins\" sem o \"B\" na Tercera de 1981 a 2011).", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). Os playoffs pela vaga na Tercera A (2009, "
              "2010) e contra a Tercera B são desempates: não contam na tabela. A classificação é a tabela publicada que fecha "
              "com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice ficam em 1º e 2º. "
              "Pontos por vitória: 2 até 1994 e 3 a partir de 1995.", "",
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
    for _d in eds:   # CHI3-006 (parte 3b)
        for _c, _prova in REBAIXADOS_MAO.get(_d["e"].temporada, {}).items():
            if any(r["clube"] == _c for r in _d["final"]):
                REBAIXADOS.setdefault(_d["e"].temporada, set()).add(_c)
                _d["log"].append(f"rebaixado (à mão, CHI3-006): {_c} ({_prova})")
    # 1997: o Malleco Unido tem o "+" da RSSSF (chile97:1021), mas o rebaixamento foi anulado com o recesso do Quintero
    # Unido (nota da es_1998) e ele joga a edição de 1998: não marcado
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
