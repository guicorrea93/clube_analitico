"""Junta as fontes do 3º nível paraguaio (Primera B, região de Assunção) e grava o pacote em data/coleta/par-3/pacote/ e o
relatório em docs/coleta/par-3.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção do 3º nível das páginas anuais da par-1 (só leitura): jogos de 1964 (o fim), 2000 (parcial),
  2002-2003 (semifinais e final) e 2004-2010; tabelas (conferência; 2004 só a ordem final); a lista de campeões
  para3champ.html (1939-2025, só a parte da região de Assunção).
- Wikipédia em espanhol: jogos de 2012 (parcial), 2013 (repechaje) e 2015-2026; tabelas de classificação (conferência); a
  ficha das páginas (2005-2026) e a "Lista de campeones" do artigo "Primera División B Metropolitana (Paraguay)" são a
  segunda fonte do campeão e a fonte do vice.
- O torneio do interior (Copa de Campeones da UFI, Primera B Nacional) fica de fora (escopo A). A ESPN e o ogol não têm a
  Primera B.

Uso: python coleta/par-3/importar.py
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
from clubes_par3 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import AJUSTE_PONTOS, CORRIGE, EXPLICACOES, EXTRAS, NOTA_CLASSIF, OBS_EDICAO  # noqa: E402
from ler_rsssf import campeoes, ranking, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
# ordem das fases (quanto maior, mais longe o clube chegou). Os torneios do ano (etapas, Apertura, Clausura, Finalización)
# ficam no nível 0 e as fases dentro deles valem até 5; desempates e a promoção contra a 1ª divisão, no 0.
NIVEL_FASE = {"": 0, "Primera etapa": 0, "Segunda etapa": 0, "Apertura": 0, "Clausura": 0, "Finalización": 0,
              "Segunda fase": 1, "Grupo do rebaixamento": 0, "Grupo Descenso": 0, "Grupo Ascenso": 4, "Fase final": 4,
              "Pentagonais": 4, "Quadrangulares semifinais": 4, "Hexagonal final": 5, "Quartas de final": 3, "Semifinal": 5,
              "Quadrangular final": 6, "Final": 6, "Desempate do título": 6, "Desempate do acesso": 0, "Desempate da vaga": 0,
              "Desempate do 2º lugar": 0, "Desempate do rebaixamento": 0, PROMOCAO: 0}


def nivel_fase(f: str) -> int:
    if f.startswith("Competencia"):   # torneio dentro da temporada: vale vaga no playoff de acesso, não o título
        return 0
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
BONUS: dict[str, dict[str, str]] = NOTA_CLASSIF   # par-2: temporada -> clube -> observação da linha (PAR2-019)
# PAR3-007: edições sem classificação (2000: 18 jogos de 3 ou 4 rodadas, que não fazem a tabela da temporada)
SEM_CLASSIF = {"2000"}
# PAR3-008: formato pela estrutura da temporada quando os jogos do pacote são só de uma fase (2013: só o repechaje)
FORMATO = {"2013": "pontos corridos + desempate"}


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
        # PAR2-007 (11/12/2026): a 2ª parte da tabela da liga, cortada pela linha do rebaixamento (2018, 2019: a numeração
        # continua, "13." depois de "12."), não é outro grupo
        if cs and tb["linhas"] and (tb["linhas"][0].get("pos") or 1) > 1 and not tb["t"].grupo:
            continue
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
    clubes = sorted({x for j in jogos if not j["fase"].startswith("Desempate") for x in (j["m"], j["v"]) if x})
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
    # PAR2-006 (11/12/2026): os desempates ficam fora dos números da campanha (plano 2.2; as tabelas publicadas dão 26/30
    # jogos); a ordem continua decidida por eles
    calc = soma([j for j in jogos if not j["fase"].startswith("Desempate")], set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], nivel_fase(j["fase"]))
    # campeão pela lista da RSSSF (colchamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if e.temporada in CAMPEAO_DECIDIDO:   # decisão do Guilherme (D-29 f): o campeão da lista é outro clube
        campeao, nota = CAMPEAO_DECIDIDO[e.temporada]
        log.append(nota)
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


# PAR3-006 (23/12/2026): edições cuja tabela da Wikipédia em espanhol só tem a posição, os jogos e os pontos
# ("||1.||align="left"|'''[[Club 29 de Setiembre|29 de Setiembre]]||22||'''47"): a classificação sai dela
TABELA_SO_PONTOS = {"2011", "2014"}


def _tabela_so_pontos(e: Edicao) -> list[dict]:
    from edicoes import RAIZ
    arq = RAIZ / "data" / "coleta" / "par-3" / "wikipedia" / f"es_{e.temporada}.txt"
    linhas = []
    for n, l in enumerate(arq.read_text(encoding="utf-8").split("\n"), 1):
        m = re.match(r"^\|\|(\d{1,2})\.\|\|[^|]*\|(?:''')?\[\[([^\]|]*)(?:\|([^\]]*))?\]\]\s*\|\|(\d+)\|\|(?:''')?(\d+)\s*$", l)
        if not m:
            continue
        nome = m.group(3) or m.group(2)
        c = clube(nome, e.ano_inicio) or clube(m.group(2), e.ano_inicio)
        assert c, f"{e.temporada}: clube da tabela da Wikipédia não reconhecido: {nome} (linha {n})"
        assert int(m.group(1)) == len(linhas) + 1, f"{e.temporada}: posição fora de ordem na linha {n}"
        linhas.append({"clube": c, "j": int(m.group(4)), "v": None, "e": None, "d": None, "gp": None, "gc": None,
                       "pts": int(m.group(5)), "ajuste": None, "obs": "", "pos": len(linhas) + 1,
                       "fonte": f"Wikipédia (es) (es_{e.temporada}, linha {n}; só jogos e pontos)"})
    assert linhas, f"{e.temporada}: tabela da Wikipédia não lida"
    return linhas


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    if e.temporada in TABELA_SO_PONTOS:   # PAR3-006: 2011 e 2014, a tabela da Wikipédia só com jogos e pontos
        return _tabela_so_pontos(e)
    if p.get("ranking"):   # "Final Ranking" da RSSSF: a ordem oficial; os números são os dos jogos (sem jogos, em branco)
        ordem = {c: k for k, (_, c, _) in enumerate(p["ranking"])}
        nota = {c: nt for _, c, nt in p["ranking"]}
        linhas = []
        # PAR3-001 (parecer de 23/12/2026, item 2): a "Final Standing" de 2004 dá jogos e pontos com as punições ("(-1)",
        # "(-6)"); os jogos do pacote são 167 dos 210, e os números deles não são os da temporada: jogos e pontos da página,
        # vitórias, empates, derrotas e gols em branco
        from ler_rsssf import ranking_numeros
        nums = ranking_numeros(e)
        for c in clubes:
            x = calc.get(c) if not e.sem_jogos else None
            rn = nums.get(p.get("ranking_nomes", {}).get(c, ""))
            if rn:
                aj_m = f"pontos tirados ({rn[2]}; RSSSF {e.ranking[0]}, Final Standing, sem motivo)" if rn[2] else ""
                linhas.append({"clube": c, "j": rn[0], **{k: None for k in ("v", "e", "d", "gp", "gc")}, "pts": rn[1],
                               "ajuste": rn[2], "obs": "; ".join(o for o in (
                                   {"Promoted": "promovido", "Relegated": "rebaixado (relegated)"}.get(nota.get(c, ""), ""), aj_m,
                                   "a RSSSF só dá jogos e pontos; os jogos do pacote são parte da temporada") if o),
                               "fonte": f"RSSSF ({e.ranking[0]}, Final Standing)"})
                continue
            linhas.append({"clube": c, **({"j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                                           "pts": x[1] * pv + x[2]} if x else
                                          {k: None for k in ("j", "v", "e", "d", "gp", "gc", "pts")}),
                           "ajuste": 0 if x else None, "obs": {"Promoted": "promovido", "Relegated": "rebaixado (relegated)"}.get(nota.get(c, ""), ""),
                           "fonte": f"RSSSF ({e.ranking[0]}, Final Ranking)" + (" e jogos" if x else "")})
        linhas.sort(key=lambda r: (ordem.get(r["clube"], 999), -nivel[r["clube"]], -(r["pts"] or 0), r["clube"]))
        for k, r in enumerate(linhas, 1):
            r["pos"] = k
        return linhas
    # D-02 (ECU2-001, 04/12/2026): a tabela publicada só quando tem todos os jogos da edição (a "Tabla acumulada"); a de
    # uma etapa só não é a classificação
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
        if pub is None and p["tabelas"]:   # CO-003 (1987, 1991-1995): a maior tabela da página (a da temporada inteira)
            pub = max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))
    elif any(nivel[c] > 0 for c in clubes):
        # D-02 (A), CO-002: com fase final, a ordem é a da fase alcançada e, dentro dela, a da fase final de liga e os pontos
        # da campanha toda (números = soma de todos os jogos da edição); campeão e vice da lista em cima
        pub = None
    if e.classif_tabela:   # par-2 (2017): só parte dos jogos; vale a tabela final publicada que tem todos os clubes
        cheias = [tb for tb in p["tabelas"] if {r["clube"] for r in tb["linhas"]} >= set(clubes)]
        # PAR2-013: a tabela com linhas que fecham (V + E + D = J); 2017: a da Wikipédia dá 11 vitórias ao Ovetense (31 jogos)
        cheias = [tb for tb in cheias if all(r["v"] + r["e"] + r["d"] == r["j"] for r in tb["linhas"])] or cheias
        pub = max(cheias, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"])) if cheias else None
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
            aj, aj_m = AJUSTE_PONTOS.get(e.temporada, {}).get(c, (0, ""))   # par-2 (2011): pontos tirados sem jogo identificável
            aj_pm = ""
            if not aj:   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
                aj, aj_pm = aj_pub.get(c, (0, ""))
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj,
                           "ajuste": aj, "aj_motivo": aj_pm, "obs": "; ".join(o for o in (notas.get(c, ""), aj_m) if o),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # PAR2-005 (11/12/2026): a "Fase final" é liga (o eh_mata, copiado do uru-2, a põe fora das somas da conferência):
        # a ordem dela vale abaixo do campeão e do vice (2001, 2003)
        mata_ordem = lambda f: eh_mata(f) and not f.split(": ", 1)[-1].startswith("Fase final")
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, mata_ordem, pv)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        ordem = _ordem_fase_final(e, p)
        if ordem:   # fase final sem jogos (só a tabela, 2000) ou com tabela que o leitor não lê (1999): a ordem dela primeiro
            na = [r for c in ordem for r in linhas if r["clube"] == c]
            linhas = na + [r for r in linhas if r["clube"] not in ordem]
            for r in na:
                r["obs"] = "; ".join(x for x in (r["obs"], ORDEM_FASE_FINAL[e.temporada][1]) if x)
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # CO-001: vice da lista da RSSSF (coluna Runners Up) logo abaixo do campeão
    # com a tabela da página que tem todos os jogos, vale a ordem dela (ECU2-002: 2018, América de Quito 2º na RSSSF)
    vice = clube(VICES[e.temporada], e.ano_inicio) if VICES.get(e.temporada) and campeao and not (pub and not e.sem_jogos)         else None
    if vice and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas[2:]):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


# PAR2-005 (11/12/2026): ordem da fase final quando ela não tem jogos no pacote: a tabela da página ("fonte:linha") ou, sem
# tabela lida, a lista da página; os outros clubes vêm depois, na ordem calculada
ORDEM_FASE_FINAL: dict[str, tuple[str | list[str], str]] = {}


def _ordem_fase_final(e: Edicao, p: dict) -> list[str]:
    alvo = ORDEM_FASE_FINAL.get(e.temporada, (None, ""))[0]
    if isinstance(alvo, list):
        return alvo
    if alvo:
        tb = next((tb for tb in p["tabelas"] if "t" in tb and f"{tb['fonte']}:{tb['t'].linha}" == alvo), None)
        return [r["clube"] for r in tb["linhas"] if r["clube"]] if tb else []
    return []


def tops_rsssf(e: Edicao) -> list[tuple[str, str, int]]:
    """PAR2-014: artilheiro(s) da lista "Topscorer(s)" da seção do 3º nível na página do ano (2000-2010): só os de mais
    gols. Linha "Jogador   Clube   gols [nota]" (o jogador separado do clube por 2 espaços ou mais)."""
    from ler_rsssf import linhas
    saida = []
    for pg, ini, fim in e.trechos:
        ls = linhas(pg)
        for k in range(ini, min(fim or len(ls), len(ls))):
            if re.match(r"(?i)^\s*top ?scorers?:?\s*$", ls[k]):
                for l in ls[k + 1:k + 30]:
                    if not l.strip():
                        if saida:
                            break
                        continue
                    m = re.match(r"^\s*(.+?)\s{2,}(.+?)\s+(\d+)\s*(\[\d+\])?\s*$", l)
                    if not m:
                        break
                    saida.append((m.group(1).strip(), m.group(2).strip(), int(m.group(3))))
    topo = max((g for _, _, g in saida), default=0)
    return [x for x in saida if x[2] == topo]


VICES: dict[str, str] = {}
CAMPEAO_DECIDIDO: dict[str, tuple[str, str]] = {}   # (nenhum na par-3)
REBAIXADOS: dict[str, set[str]] = {}   # preenchido por rebaixados_wiki() (PAR2-002)
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte
REBAIXADOS_PARCIAL: set[str] = set()     # anos em que a ficha tem nome não reconhecido: vale a ficha e a nota da tabela


def rebaixados_wiki() -> dict[str, set[str]]:
    """PAR2-002 (11/12/2026): rebaixados de cada ano pelo campo "descendidos" da ficha da Wikipédia em espanhol
    (data/coleta/par-3/wikipedia/es_<ano>.txt; 2000-2026). Os nomes passam por clube(); o que não for reconhecido vai
    para o log do relatório."""
    from edicoes import RAIZ
    saida: dict[str, set[str]] = {}
    for e in EDICOES:
        arq = RAIZ / "data" / "coleta" / "par-3" / "wikipedia" / f"es_{e.temporada}.txt"
        if not arq.exists():
            continue
        m = re.search(r"^\|\s*descendidos\s*=(.*)$", arq.read_text(encoding="utf-8"), re.I | re.M)
        if not m:
            continue
        txt = re.sub(r"\[\[(?:Archivo|File):[^\]]*\]\]|\{\{bandera\|[^}]*\}\}", "", m.group(1), flags=re.I)   # 2026: "{{Bandera|"
        nomes = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", x).strip() for x in re.split(r"<br\s*/?>", txt)]
        saida[e.temporada] = {c for n in nomes if n and (c := clube(n, e.ano_inicio))}
        fora = [n for n in nomes if n and not clube(n, e.ano_inicio)]
        if fora:   # ano com nome que não é clube da edição (1998, 1999: a página lista clubes de fora): vale junto com a nota
            print(f"{e.temporada}: descendido da Wikipédia não reconhecido: {fora}")
            REBAIXADOS_PARCIAL.add(e.temporada)
    return saida


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao:
        return "vice"
    if r["clube"] in REBAIXADOS_FORA.get(temporada, set()):   # parecer de 23/12/2026, item 1: joga a edição seguinte (rebaixados_sul)
        return ""
    if r["clube"] in REBAIXADOS.get(temporada, set()):   # PAR2-002: o campo "descendidos" da Wikipédia em espanhol
        return "rebaixado"
    if temporada in REBAIXADOS and temporada not in REBAIXADOS_PARCIAL:
        return ""
    # PAR2-003 (11/12/2026): "Relegation Playoff" não é queda (2008: o playoff do Fernando de la Mora foi anulado)
    if re.search(r"\brelegated\b|descendi|rebaix", r.get("obs", ""), re.I) and not re.search(r"annul", r.get("obs", ""), re.I):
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
        "slug": SLUG, "nome": "Terceira Divisão Paraguaia", "nome_curto": "Paraguaio 3ª div.", "tipo": "liga", "nivel": 3,
        "pais": "PAR", "pais_nome": "Paraguai", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Paraguaio 3ª divisão",
        "menu_painel": "Paraguai · 3ª divisão", "do_painel": "da 3ª divisão paraguaia", "o_painel": "a 3ª divisão paraguaia",
        "observacao": "3º nível paraguaio da região de Assunção (a Primera B Metropolitana), 1939 a 2026, com o nome de cada "
                      "época: Tercera División (1939-1951), Segunda de Ascenso (1952-1996), Primera de Ascenso (1997-2007) e "
                      "Primera División B (2008 em diante). Uma edição por título da lista da RSSSF (2026 pela Wikipédia). O "
                      "torneio do interior (Copa de Campeones da UFI, Primera B Nacional) não entra. Jogos de 2000 a 2026 (2000, "
                      "2002-2004 e 2012-2013 parciais; 2001, 2011 e 2014 sem jogos; 2020 cancelado) e o fim de 1964; os outros "
                      "anos com o campeão e o vice."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        # PAR2-018: os desempates (no fim) na ordem das datas (2002, 2003: o do rebaixamento, em outubro, antes do da promoção)
        # (PAR3-008: em 1964 o "Desempate da vaga" da Serie A decide quem joga a final: vem antes dela)
        ordem_f = sorted(fases, key=lambda f: (f.startswith("Desempate") and not (e.temporada == "1964" and f == "Desempate da vaga"),
                                               nivel_fase(f),
                                               min((j["j"].data or "9" for j in p["jogos"] if j["fase"] == f and j["j"]), default="9")
                                               if f.startswith("Desempate") else "",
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
        og = {"ligado": {}}   # a ESPN e o ogol não têm a Primera B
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
                # (par-2: clube corrigido à mão, com outro nome na página, não leva a grafia errada para a lista de nomes)
                if clube(x.mandante, e.ano_inicio) == j["m"]:
                    nomes_fonte[j["m"]][f"{pref}:{x.mandante.strip('| ')}"].append(e.ano_inicio)
                if clube(x.visitante, e.ano_inicio) == j["v"]:
                    nomes_fonte[j["v"]][f"{pref}:{x.visitante.strip('| ')}"].append(e.ano_inicio)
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
                obs.append(x.nota)
            if j.get("obs"):   # par-2: observação da correção à mão (explicacoes.CORRIGE)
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
            rodada, data, hora = (x.rodada if x else ex.get("rodada")), (x.data if x else ex.get("data")), None
            base = ("wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else ex["fonte_id"].split(":")[0]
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
        # classificação final (PAR3-007: 2000 sem ela; o campeão e o vice ficam na edição)
        if e.temporada in SEM_CLASSIF:
            d["final"] = []
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in (("punição/bônus de pontos (tabela publicada)" if not r["fonte"].startswith("calculada") and "Final Standing" not in r["fonte"]
                                                                    else "; ".join(x for x in (r["obs"], r.get("aj_motivo", "")) if x))
                                                                   # PAR3-003: com a nota da linha (o motivo), a genérica sai
                                                                   if r["ajuste"] and not BONUS.get(e.temporada, {}).get(r["clube"]) else "",
                                                                   BONUS.get(e.temporada, {}).get(r["clube"], "")) if x)])
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            # PAR2-021: a tabela repetida é a de linhas iguais por inteiro (2013 e 2017: a da RSSSF tem os mesmos pontos que a
            # da Wikipédia, mas não as mesmas vitórias e gols, e caía)
            # (e cada fonte entra com a sua: a da RSSSF igual à da Wikipédia também fica, PAR2-021)
            ch = (tb["fonte"][:4],) + tuple((r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]) for r in tb["linhas"])
            # (2017, jogos parciais: a tabela final tem mais jogos que o pacote, mas é a classificação: entra)
            if ch in vistas or (tb.get("acumulada") and not e.classif_tabela) or tb.get("parcial") or tb.get("desempate"):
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
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng,
                                         f"RSSSF ({e.trechos[0][0]}, Topscorers)"])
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
        # sem classificação (edições só com o campeão): o vice da edição ou o da lista da Wikipédia
        v_lista = e.vice or VICES.get(e.temporada, "")
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else (clube(v_lista, e.ano_inicio) or "" if v_lista else "")
        # (PAR3-008: clubes da edição: os dos jogos ou, se forem mais, os da classificação, como em 2013)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, max(len(d["clubes"]), len(final)),
                             e.pontos_vitoria,
                             # PAR3-008: sem jogos nem tabela, "só o campeão e o vice"; 2013 pela estrutura da temporada
                             (("sem jogos (só o campeão e o vice)" if e.so_campeao and e.temporada not in TABELA_SO_PONTOS
                               else "sem jogos (só a tabela final)")
                              if e.sem_jogos else FORMATO.get(e.temporada) or formato(ordem_f, L["fases"], e.temporada)),
                             d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas or e.so_campeao else []) +
                                       (["Wikipédia (es)"] if e.wiki or e.so_campeao else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])),
                             "; ".join(x for x in (f"jogos parciais: {e.parcial}" if e.parcial else "", e.obs,
                                                     OBS_EDICAO.get(e.temporada, "")) if x)])
        # (as que a conferência olhou: tabelas iguais por inteiro contam uma vez; sem jogos, nada a conferir)
        n_tab = 0 if e.sem_jogos else sum(1 for tb in p["tabelas"] if "ok" in tb)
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
        # o vice da lista entra também nas edições só com o campeão
        for nome_ in (d["camp_txt"], e.vice or (VICES.get(e.temporada, "") if len(d["final"]) < 2 else "")):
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
    # PAR2-015: clube com jogos que também é campeão/vice de lista num ano sem jogos (1923 Deportivo Meilicke = General
    # Caballero): o nome da lista entra nesses anos (nome da época, D-03)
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
        L["clubes"].append([c, prov, cid, "PAR", "|".join(partes)])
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
    linhas = ["# 3ª divisão paraguaia (Primera B) — coleta de dados", "",
              "Gerado por `python coleta/par-3/importar.py`. Pacote em `data/coleta/par-3/pacote/`.", "",
              f"**Escopo (ok do Guilherme, 22/12/2026, opção A):** a Primera B da região de Assunção, 1939-2026. **Edições:** "
              f"{n_ed}, uma por título da lista da RSSSF (`para3champ.html`, até 2025; 2026 pela Wikipédia): Tercera División "
              "(1939-1951), Segunda de Ascenso (1952-1996), Primera de Ascenso (1997-2007) e Primera División B (2008-2026). Não "
              "houve torneio em 1945-1947; o de 1954 não terminou; o de 2020 foi cancelado (pandemia).", "",
              f"**Edições sem jogos ({n_sem}):** 1939-1999 (menos 1964), 2001, 2011 e 2014 entram com o campeão (lista da RSSSF) e "
              "o vice (Wikipédia em espanhol; antes de 1951 a lista não tem vice). **Jogos parciais:** 1964 (desempate e final), "
              "2000 (18 jogos), 2002 (semifinais), 2003 (semifinais e final), 2004 (sem as rodadas 4 a 9), 2012 (5 rodadas) e "
              "2013 (só o repechaje).", "",
              "**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/par-1/rsssf/`): jogos de 1964 e "
              "2000-2010, tabelas e a lista de campeões. Wikipédia em espanhol (`data/coleta/par-3/wikipedia/`, páginas "
              "\"Primera de Ascenso <ano>\" e \"Primera División B <ano>\", e o artigo \"Primera División B Metropolitana "
              "(Paraguay)\"): jogos de 2012-2026, tabelas, segunda fonte do campeão e fonte do vice. A ESPN e o ogol não têm a "
              "Primera B.", "",
              "**Fora do pacote:** o torneio do interior (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026), "
              "que é outro 3º nível paralelo; o desempate de promoção contra o 2º nível de 1964 e de 2008.", "",
              "**Clubes:** a identidade segue a par-1, a par-copa e a par-2, com regras da par-3 antes delas. Os três General "
              "Caballero de Assunção são clubes diferentes: o de Zeballos Cué (\"General Caballero\", o da par-1), o de Campo "
              "Grande (Club General Bernardino Caballero) e o de San Felipe. O 3 de Febrero da Primera B é o de Assunção (Ricardo "
              "Brugada). Times B campeões (Rubio Ñu 1941-1942, Sport Colombia 1944) entram como \"(reservas)\". Os repechajes "
              "contra o campeonato do interior (2012-2025) trazem clubes de lá, e em 2012 a seleção da Liga Concepcionera.", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela); protestos ganhos no tribunal ficam com o "
              "placar de campo quando a tabela da página também fica. O repechaje e os desempates começam por \"Desempate\" e "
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
        itens = (EXPLICACOES.get(e.temporada, []) + ([f"Jogos parciais: {e.parcial}."] if e.parcial else []) + ([e.obs] if e.obs else [])
                 + fontes + diagnostico(d) + d["log"] + especiais)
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
    REBAIXADOS.update(rebaixados_wiki())
    # D-75 (PAR3-004, 23/12/2026): a lista "Topscorers" da RSSSF (2006-2010) é a única fonte (a lista da Wikipédia em
    # inglês cita a própria RSSSF; as páginas da es não têm goleadores): sem artilheiro até uma 2ª fonte
    if False:
        TOPS.update({e.temporada: t for e in EDICOES if (t := tops_rsssf(e))})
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
