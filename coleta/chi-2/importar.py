"""Junta as fontes da 2ª divisão chilena (Serie B, DIVHA, Segunda División, Primera B, Liga de Ascenso) e grava o pacote em
data/coleta/chi-2/pacote/ e o relatório em docs/coleta/chi-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): seção da 2ª divisão das páginas anuais (data/coleta/chi-1/rsssf/, só leitura): base de jogos, fases,
  grupos, rodadas, datas e autores dos gols de 1952 a 1983, das liguillas de 1987 a 1991 e de 1996 a 2013 (Transición);
  tabelas publicadas (conferência); o resumo da Primera B de 2012 em diante (tabelas e playoffs); a lista de campeões
  (chile2champ.html, 1935-2020).
- Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py; páginas "Primera B de Chile <ano>" e "Liga de Ascenso de
  Chile <ano>"): jogos de 2012 em diante (2012 e 2013/14 só as fases finais); a ficha de cada página (1952 em diante) é a
  segunda fonte do campeão e do vice e a fonte do artilheiro.
- A ESPN e o ogol não entram (o ogol não foi baixado para a 2ª divisão).

Uso: python coleta/chi-2/importar.py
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
from clubes_chi2 import CLUBES, clube  # noqa: E402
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
              "Final da promoção": 6}   # CHI2-007: 2019, o 2º da tabela contra o vencedor da liguilla interna


def nivel_fase(f: str) -> int:
    if ": " in f:
        return min(NIVEL_FASE.get(f.split(": ", 1)[1], 0), 5)
    return NIVEL_FASE.get(f, 0)


def nivel_alcancado(f: str) -> float:
    """A fase alcançada na classificação (D-02): como o nivel_fase, mas a final de um torneio do ano ("Apertura: Final")
    fica acima da semifinal do torneio (5) e abaixo da final do título (6) (RC5-463, 30/12/2026: em 2015/16 o Iberia e o
    La Serena, que perderam as finais do Clausura e do Apertura, ficavam abaixo do Cobreloa e do Rangers, que perderam as
    semifinais). O nivel_fase continua o mesmo para a ordem das fases (e os ids dos jogos)."""
    if ": " in f and NIVEL_FASE.get(f.split(": ", 1)[1], 0) >= 6:
        return 5.5
    return nivel_fase(f)


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_ES: dict[str, tuple[list[str], int]] = {}
TOPS_FICHA: dict[str, tuple[str, list[str], int]] = {}   # ven-2: campeoes_wiki.artilheiros()
ARTILHEIROS_D75: dict[str, tuple[str, str, int, str]] = {}   # CHI2-018 (parte 3b): explicacoes.ARTILHEIROS_D75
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


# CHI2-006 (25/12/2026): fase da Wikipédia que é outra coisa na edição. 2017 Transición: a "Final" da Liguilla de Promoción
# (Unión La Calera x Santiago Wanderers, o último da 1ª divisão) é a promoção contra a 1ª; a semifinal (San Marcos x La
# Calera) é interna da 2ª e fica
RENOMEIA_FASE: dict[tuple[str, str], str] = {("2017 Transición", "Final"): PROMOCAO}
# CHI2-026 (parte 3b, 25/12/2026): 2015/16, a fase pela seção da página da Wikipédia (es_2015-16): a "Liguilla Postemporada:
# primera rueda" (linhas 2060-2258) e o "Reducido Postemporada: segunda rueda" (3825-4032) são do Apertura e do Clausura; a
# "Final de la Liguilla por el 2º Ascenso" (4033-4565), entre os dois vencedores, é a final da promoção. Antes os 13 jogos
# viravam uma "Semifinal" (8) e uma "Final" (5, com 4 clubes). (temporada, chave da página) -> [(linha inicial, final, fase;
# "{}" = a fase lida)]
RENOMEIA_FAIXA: dict[tuple[str, str], list[tuple[int, int, str]]] = {
    ("2015/16", "es_2015-16"): [(2060, 2258, "Apertura: {}"), (3825, 4032, "Clausura: {}"), (4033, 4565, "Final da promoção")],
}
# CHI2-025 (parte 3b): datas da fase regular pelo anexo da Wikipédia (baixar_wikipedia.py 2014-15-resultados): temporada ->
# chave do anexo. Só em jogo sem data, com o mesmo mandante, visitante e placar (e a mesma rodada, quando o par se repete)
DATAS_ANEXO = {"2014/15": "2014-15-resultados"}


def _nome_wiki(s: str) -> str:
    links = [m for m in re.findall(r"\[\[([^\]]+)\]\]", s) if not re.match(r"(?i)(archivo|file|imagen):", m)]
    return links[-1].split("|")[-1].strip() if links else re.sub(r"\[\[.*?\]\]|\{\{.*?\}\}|'''", "", s).strip()


def datas_anexo(e: Edicao, jogos: list[dict], log: list[str]) -> dict[int, tuple[str, str]]:
    """{id(jogo): (data, nota)} pelos {{partidos}} do anexo (fecha = "2 de agosto de 2014, 16:00"; "Fecha N" no título)."""
    from wikipedia_jogos import MESES
    arq = PASTA_DADOS / "wikipedia" / f"es_{DATAS_ANEXO[e.temporada]}.txt"
    ls = arq.read_text(encoding="utf-8").splitlines()
    anexo, lidos, rodada, campos = [], [], None, None
    for k, l in enumerate(ls):
        if m := re.match(r"^=+\s*Fecha (\d+)\s*=+", l.strip()):
            rodada = int(m.group(1))
        if re.match(r"(?i)^\{\{partidos", l.strip()):
            campos = {"linha": k, "rodada": rodada}
            continue
        if campos is not None:
            if mc := re.match(r"^\|\s*(\w+)\s*=\s*(.*)$", l):
                campos[mc.group(1).lower()] = mc.group(2)
                campos[f"linha_{mc.group(1).lower()}"] = k + 1   # CHI2-025: a linha do campo, para a nota
            if l.strip() == "}}":
                anexo.append(campos)
                campos = None
    por_par: dict[tuple, list[dict]] = defaultdict(list)
    for a in anexo:
        # o placar pode vir dentro de um link ("[[Clásico del Maule|1:1''' (1:1)]]")
        res = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", a.get("resultado", ""))
        mp = re.match(r"^\s*(\d+)\s*:\s*(\d+)", res)
        md = re.search(r"(\d{1,2}) de ([a-zé]+) de (\d{4})", a.get("fecha", "").lower())
        cm, cv = clube(_nome_wiki(a.get("local", "")), e.ano_inicio), clube(_nome_wiki(a.get("visita", "")), e.ano_inicio)
        if not (mp and md and cm and cv and md.group(2) in MESES):
            log.append(f"anexo {arq.name}:{a['linha']}: jogo não lido (clube, placar ou data)")
            continue
        a["data"] = f"{md.group(3)}-{MESES[md.group(2)]:02d}-{int(md.group(1)):02d}"
        a["par"] = (cm, cv, int(mp.group(1)), int(mp.group(2)))
        lidos.append(a)
    dentro = lambda d: f"{e.ano_inicio}-07-01" <= d <= f"{e.ano_fim}-06-30"
    dias_rodada: dict = defaultdict(set)
    for a in lidos:
        if dentro(a["data"]):
            dias_rodada[a["rodada"]].add(a["data"])
    for a in lidos:
        if not dentro(a["data"]):   # erro de digitação do ano na página
            # CHI2-025 (reconferência de 29/12/2026): o ano trocado no meio de uma rodada cujos outros jogos são todos do
            # outro ano da temporada ("18 de enero de 2014" na Fecha 23, de 17 e 18/01/2015): vale o dia e o mês, com o ano
            # da rodada e uma nota; fora disso, sem data
            ds = sorted(dias_rodada.get(a["rodada"], ()))
            outro = next((f"{ano}{a['data'][4:]}" for ano in (e.ano_inicio, e.ano_fim) if ds and
                          ds[0] <= f"{ano}{a['data'][4:]}" <= ds[-1]), None)
            if not outro:
                log.append(f"anexo {arq.name}:{a['linha']}: data {a['data']} fora da temporada ({a.get('fecha', '').strip()}): "
                           f"o jogo fica sem data")
                continue
            dmy = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
            a["nota"] = (f"data {dmy(outro)} pelo anexo da Wikipédia em espanhol, com o ano corrigido: o anexo escreve "
                         f"\"{a.get('fecha', '').split(',')[0].strip()}\" no meio da Fecha {a['rodada']}, cujos outros jogos "
                         f"são de {' e '.join(dmy(d) for d in ds)} ({arq.name}, linha {a.get('linha_fecha')})")
            log.append(f"anexo {arq.name}:{a['linha']}: data {a['data']} fora da temporada: {outro}, o ano da rodada (nota)")
            a["data"] = outro
        por_par[a["par"]].append(a)
    saida, sem = {}, 0
    for j in jogos:
        x = j["j"]
        if not x or x.data or j["gm"] is None:
            continue
        cands = por_par.get((j["m"], j["v"], j["gm"], j["gv"]), [])
        if len(cands) > 1:
            cands = [a for a in cands if a["rodada"] == x.rodada]
        if len(cands) == 1:
            saida[id(j)] = (cands[0]["data"], cands[0].get("nota", ""))
        else:
            sem += 1
    log.append(f"CHI2-025: {len(saida)} datas pelo anexo da Wikipédia ({arq.name}, {len(anexo)} jogos); {sem} jogos sem par único")
    return saida


# RC5-390 (29/12/2026): em 1986 e 1987 o bônus vem como "[+N]" ao lado dos pontos, que já o somam (chilecup86:124
# "O'Higgins 22 11 7 4 45-29 31 [+2]": 2x11 + 7 + 2 = 31; chile87:99 "Deportes La Serena ... 37 [+2]"); a página não diz de
# onde ele vem. Só nessas duas: nas outras, "[+N]" é ponto levado de uma fase para a outra (ajustes_sul, PER2-008)
BONUS_MAIS = {"1986", "1987"}


def _bonus_tabelas(p: dict, temporada: str = "") -> dict[str, tuple[int, str]]:
    """CHI2-011 (25/12/2026): o bônus do Campeonato de Apertura (Copa Polla) que as tabelas da RSSSF levam nos pontos
    ("[bônus N]", ler_rsssf._bonus): {clube: (N, fonte)}, o maior de cada clube (as tabelas da 2ª fase repetem o bônus).
    RC5-390: em BONUS_MAIS, também o "[+N]"."""
    saida: dict[str, tuple[int, str]] = {}
    rx = r"\[(?:bônus |\+)(\d+)\]" if temporada in BONUS_MAIS else r"\[bônus (\d+)\]"
    for tb in p["tabelas"]:
        for r in tb["linhas"]:
            m = re.search(rx, r.get("obs") or "")
            if m and int(m.group(1)) > saida.get(r["clube"], (0, ""))[0]:
                saida[r["clube"]] = (int(m.group(1)), f"{tb['fonte']}, linha {tb['t'].linha}")
    return saida


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    for j in p["jogos"]:
        j["fase"] = RENOMEIA_FASE.get((e.temporada, j["fase"]), j["fase"])
        if j["j"] and (mt := re.match(r"wiki-(es_[^:]+):(\d+)$", j["j"].texto)):   # CHI2-026 (parte 3b)
            for a_, b_, nova in RENOMEIA_FAIXA.get((e.temporada, mt.group(1)), []):
                if a_ <= int(mt.group(2)) <= b_:
                    j["fase"] = nova.format(j["fase"])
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
    # CHI2-005, CHI3-012 (24/12/2026): os desempates e a promoção contra a 1ª divisão ficam fora da campanha (plano de
    # coleta 2.2); os clubes da 2ª da "Promotion/Relegation Liguilla" de 1976-1982 tinham 3 jogos a mais
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
    # ven-2: fases que só têm a tabela publicada (a fase regular de 2015 a 2019, 2024 e 2025, só com as fases finais em
    # jogos): os números dela entram na campanha dos clubes, somados aos jogos das outras fases
    if not e.sem_jogos:
        # CHI2-012, BOL2-001 (24/12/2026): fora a tabela que fecha com os jogos de outra fase, a do ano e a acumulada
        so_tab = ordem_final.tabelas_so_fase(p, jogos, soma)
        # CHI2-003: as tabelas das liguillas de 1985 já somam a fase regular (26 jogos = 18 + 8): a linha da zona do
        # clube que está numa liguilla sai da campanha
        acum = {r["clube"] for tb in so_tab if tb["t"].fase for r in tb["linhas"]} if e.temporada in LIGUILLA_ACUMULADA else set()
        # tabelas da mesma fase sem rótulo de grupo e com clubes diferentes (as liguillas Norte e Sur): grupos A, B
        por_fase: dict[str, list] = defaultdict(list)
        for tb in so_tab:
            por_fase[tb["t"].fase].append(tb)
        for f_, tbs in por_fase.items():
            cjs = [frozenset(r["clube"] for r in tb["linhas"]) for tb in tbs]
            if f_ and len(tbs) >= 2 and not any(tb["t"].grupo for tb in tbs) and \
                    all(not (a & b) for k, a in enumerate(cjs) for b in cjs[k + 1:]):
                for k, tb in enumerate(tbs):
                    tb["t"].grupo = "ABCDEFGH"[k]
        for tb in so_tab:
            p.setdefault("so_tabela", []).append(tb)
            for r in tb["linhas"]:
                if not tb["t"].fase and r["clube"] in acum:
                    continue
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
            nivel[x] = max(nivel[x], nivel_alcancado(j["fase"]))
    # CHI2-003: a fase só com a tabela (as liguillas do acesso de 1984-1990) também conta como fase alcançada
    for tb in p.get("so_tabela", []):
        for r in tb["linhas"]:
            nivel[r["clube"]] = max(nivel[r["clube"]], nivel_alcancado(tb["t"].fase))
    # campeão pela lista da RSSSF (colchamp.html)
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    log += p.pop("log_ordem", [])   # RC5-590: a ordem da tabela da página (ordem_da_pagina, empates_da_pagina)
    p["datas_anexo"] = datas_anexo(e, p["jogos"], log) if e.temporada in DATAS_ANEXO else {}   # CHI2-025 (parte 3b)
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
        aj_pub.update({c: v for (t, c), v in AJUSTES_DECIDIDOS.items() if t == e.temporada})   # CHI2-010
        # CHI2-011 (25/12/2026): o bônus do Campeonato de Apertura vale na classificação, como na chi-1 (CH-005); o
        # ajustes_sul deixa os "[bônus N]" de fora (regra da per-2, PER2-008)
        for c_, (n_, f_) in _bonus_tabelas(p, e.temporada).items():
            if c_ in clubes and c_ not in aj_pub:
                aj_pub[c_] = (n_, f"bônus de pontos (+{n_}, marca \"[+{n_}]\" da tabela da fase regular; a página não diz "
                                  f"de onde vem), tabela da RSSSF ({f_})" if e.temporada in BONUS_MAIS else
                              f"bônus de pontos do Campeonato de Apertura (+{n_}), tabela da RSSSF ({f_})")
        for c in clubes:
            x = calc.get(c, [0] * 6)
            aj_c, aj_m = aj_pub.get(c, (0, ""))   # parecer de 23/12/2026, item 2: a punição da tabela publicada (ajustes_sul)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2] + aj_c,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"})
        # D-02: fase alcançada; na fase final de liga (quadrangulares, hexagonal), a ordem dela; depois a campanha (CO-002)
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv,
                                        fases_tabela={tb["t"].fase for tb in p.get("so_tabela", [])})
        if e.temporada in ORDEM_DA_PAGINA:   # RC5-590 (D-74; D-263, item 4): a ordem da tabela da página
            fases.ordem_pagina = ordem_da_pagina(e, p, clubes, calc)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        if e.temporada in ORDEM_DA_PAGINA and not fases.ordem_pagina:
            empates_da_pagina(e, p, linhas)
        # o vencedor do desempate do título, do 2º lugar ou do rebaixamento fica acima do perdedor (não o da promoção nem
        # o do acesso, que são contra clubes de fora ou de outra posição)
        ordem_final.aplica_desempates(linhas, p["jogos"], lambda f: ordem_final.eh_desempate(f) and
                                      not re.search(r"acesso|promoção|tabela anual", f))
        # RC5-389 (29/12/2026): na final de mata-mata (a da liguilla de 2024 e 2025, que dá a vaga), o vencedor fica acima
        # do perdedor; antes, os dois na mesma fase alcançada, valiam os pontos da fase (o campeão e o vice da lista
        # continuam em 1º e 2º, abaixo)
        ordem_final.aplica_desempates(linhas, p["jogos"], lambda f: f == "Final")
        # parte 3a do parecer de 23/12/2026 (como a chi-3, CHI3-003): quem terminou no grupo do rebaixamento fica, entre
        # eles, na ordem da tabela publicada do grupo, abaixo de quem não o jogou (antes, pelos pontos da campanha)
        ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, eh_mata, pv,
                                       fases_tabela={tb["t"].fase for tb in p.get("so_tabela", [])}, com_jogos=True)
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


# RC5-590 (D-74; D-263, item 4; como o RC5-477 da arg-2 1971): a ordem da tabela da página entre os clubes empatados com
# os mesmos jogos e pontos. 1960: 5º Trasandino, 6º Unión La Calera (22 J e 23 pontos; a tabela não fecha com os jogos em
# Ñublense e na UTE, nos gols, e a classificação é calculada); 1967: 13º Iberia, 14º Deportes Ovalle (26 J e 20 pontos; a
# página os separa pela média de gols, 30:52 e 24:42, não pelo saldo). Pelo ordem_final.ordem_publicada (todos os clubes,
# os mesmos jogos; a ordem da página vale dentro da fase alcançada, fases.ordem_pagina); quando ela não serve, só entre os
# empatados: empates_da_pagina. (RC5-620, 02/01/2027: 1967 saiu daqui: com o Colchagua 1-1 Deportes Concepción da rodada
# 25, explicacoes.CONSERTA_TEXTO, a Final Table da página fecha com os jogos e é a classificação, na ordem dela; antes a
# página dava 26 J ao Concepción e ao Antofagasta, 25 e 27 nos jogos, e valia o empates_da_pagina, hoje sem uso)
ORDEM_DA_PAGINA: dict[str, str] = {"1960": "chile60"}


def _tabela_da_pagina(e: Edicao, p: dict) -> list:
    pg = ORDEM_DA_PAGINA[e.temporada]
    return [tb["t"] for tb in p["tabelas"] if tb.get("fonte") == pg and "t" in tb and not tb["t"].fase]


def ordem_da_pagina(e: Edicao, p: dict, clubes: list[str], calc: dict) -> dict | None:
    """A ordem da tabela da página ORDEM_DA_PAGINA (ordem_final.ordem_publicada: todos os clubes, os mesmos jogos)."""
    pg = ORDEM_DA_PAGINA[e.temporada]
    ordem, prova = ordem_final.ordem_publicada(_tabela_da_pagina(e, p), lambda n: clube(n, e.ano_inicio), clubes,
                                               {c: x[0] for c, x in calc.items()})
    p.setdefault("log_ordem", []).append(f"RC5-590/D-74: ordem dentro da fase alcançada pela tabela da página ({pg}{prova})"
                                         if ordem else f"RC5-590/D-74: tabela da página não usada inteira ({pg}{prova})")
    return ordem


def empates_da_pagina(e: Edicao, p: dict, linhas: list[dict]) -> None:
    """RC5-590, quando a tabela da página não serve inteira (ordem_da_pagina): entre os clubes seguidos da classificação com
    os mesmos jogos e pontos, e com esses mesmos jogos e pontos na tabela da página (a última que traz todos eles), a ordem
    da página, nas mesmas posições. Os outros clubes não mudam."""
    pg = ORDEM_DA_PAGINA[e.temporada]
    for t in reversed(_tabela_da_pagina(e, p)):
        pos = {}
        for r in t.linhas:
            c = clube(r["nome"], e.ano_inicio)
            if c:
                pos[c] = r
        k = 0
        feito = []
        while k < len(linhas):
            fim = k + 1
            while fim < len(linhas) and (linhas[fim]["j"], linhas[fim]["pts"]) == (linhas[k]["j"], linhas[k]["pts"]):
                fim += 1
            grupo = linhas[k:fim]
            if len(grupo) > 1 and all(r["clube"] in pos and (pos[r["clube"]]["j"], pos[r["clube"]]["pts"]) == (r["j"], r["pts"])
                                      for r in grupo):
                novo = sorted(grupo, key=lambda r: int(pos[r["clube"]]["pos"]))
                if novo != grupo:
                    linhas[k:fim] = novo
                    feito.append(f"{k + 1}º-{fim}º: {', '.join(r['clube'] for r in novo)}")
            k = fim
        if feito:
            p.setdefault("log_ordem", []).append(f"RC5-590/D-74: empatados nos jogos e pontos na ordem da tabela da página "
                                                 f"({pg}:{t.linha}): {'; '.join(feito)}")
        return


VICES: dict[str, str] = {}
VICE_DECIDIDO: dict[str, str] = {}
# CHI2-020 e D-199 B (25/12/2026): vices de 1935 a 1951 pelos historiais das Wikipédias em espanhol e em inglês (Serie B,
# División de Ascenso e División de Honor Amateur; as duas iguais; data/cache/revisao/CHI2/es_serie_b.txt, en_serie_b.txt,
# es_div_ascenso.txt, es_divha.txt, en_divha.txt). A lista da RSSSF só tem os de 1945 e 1947 (iguais ou sem os outros: o
# de 1947, Walter Müller, só a RSSSF; fica). 1942-1943 da Serie B (reservas) ficam fora (D-199 B)
VICES_WIKI_ANTIGOS: dict[str, str] = {
    "1935": "Carlos Walker", "1936": "Ferroviarios", "1937": "Santiago National", "1938": "Santiago National",
    "1940": "Colo-Colo B", "1941": "Maestranza Central", "1943": "Metropolitano", "1944": "Iberia",
    "1945": "Bernardo O'Higgins", "1949": "Maestranza Central", "1950": "Rangers", "1951": "Maestranza Central",
}
# CHI2-010 (25/12/2026): punição que a tabela publicada não traz como marca e vem da nota da página: (temporada, clube) ->
# (ajuste, motivo). Vale no lugar do ajustes_sul
AJUSTES_DECIDIDOS: dict[tuple[str, str], tuple[int, str]] = {
    ("2021", "San Marcos de Arica"): (-23, "pontos tirados (-23): Tribunal de Disciplina da ANFP, caso Zederick Vega (jogador "
                                           "mal inscrito em 12 jogos), Wikipédia em espanhol (Primera B de Chile 2021, "
                                           "\"Sanciones\"); com os dois 0-3 do tribunal, os 16 pontos das tabelas da RSSSF e "
                                           "da Wikipédia"),
}
LIGUILLA_ACUMULADA = {"1985"}   # CHI2-003: as tabelas das liguillas da RSSSF somam a fase regular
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
        "slug": SLUG, "nome": "Segunda Divisão Chilena", "nome_curto": "Chileno 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "CHI", "pais_nome": "Chile", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Chileno 2ª divisão",
        "menu_painel": "Chile · 2ª divisão", "do_painel": "da 2ª divisão chilena", "o_painel": "a 2ª divisão chilena",
        "observacao": "2ª divisão chilena de 1935 a 2026, com o torneio de cada época: Serie B (1935-1941, a divisão de "
                      "baixo da liga profissional), División de Ascenso (1943-1948), División de Honor Amateur (1949-1951), "
                      "Segunda División (1952-1995), "
                      "Primera B (1996-2024) e Liga de Ascenso (2025 em diante). Uma edição por título da lista de campeões "
                      "(RSSSF até 2020, Wikipédia em espanhol de 2021 em diante); 1997 com Apertura e Clausura e os "
                      "torneios de Transición de 2013 e 2017 à parte. Jogos de 1952 a 1983 e de 1996 a 2026 (2012 e 2013/14 "
                      "só as fases finais); de 1984 a 1995, as tabelas e as liguillas; antes de 1952, só o campeão "
                      "e o vice."},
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
            # (30/12/2026: no W.O. com o placar de campo a observação já diz "pontos para o X (decisão fora de campo);
            # placar em campo"; o "decidido fora de campo" de baixo era repetição, 2009-0002)
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of) and not (obs and obs[0].startswith("pontos para o ")):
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
            if j.get("obs"):   # CHI2-016 (parte 3b): a observação escrita no CORRIGE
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
            if "rodada" in j:   # parte 3b: a rodada do CORRIGE (o desempate do 6º lugar de 2002 não é da rodada 14)
                rodada = j["rodada"]
            if not data and id(j) in p.get("datas_anexo", {}):   # CHI2-025 (parte 3b): 2014/15, o anexo da Wikipédia
                data, nota_anexo = p["datas_anexo"][id(j)]
                if nota_anexo:   # CHI2-025 (29/12/2026): o ano corrigido, com a nota
                    obs.append(nota_anexo)
            base = ("wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else                 ("wikipedia" if ex["fonte_id"].startswith("wikipedia") else "rsssf")   # EXTRAS da Wikipédia (2021)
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
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if tb["fonte"].startswith(("chile", "wiki")) else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], (f"Wikipédia (es) ({tb['fonte'][5:]}, linha {tb['t'].linha})" if tb["fonte"].startswith("wiki")
                                                                     else f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})")])
        # artilheiros: lista da RSSSF (até 2007); sem ela, a da Wikipédia em espanhol (CO-017, 2008 em diante, com o clube
        # tirado dos gols com autor); sem as duas, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if e.temporada in ARTILHEIROS_D75:   # CHI2-018 (parte 3b): a lista da es e a página da RSSSF dão o mesmo artilheiro
            jog, ctxt, ng, prova = ARTILHEIROS_D75[e.temporada]
            L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng,
                                     f"Wikipédia em espanhol (Liga de Ascenso de Chile, Goleadores por torneo) e RSSSF ({prova})"])
        elif e.temporada in TOPS_FICHA:   # ven-2: o artilheiro da ficha da Wikipédia (2002/03 a 2016)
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
            if nf.startswith("lista:") and (sem := [a for a in anos if a not in com_nome]):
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
    linhas = ["# 2ª divisão chilena (Segunda División, Primera B, Liga de Ascenso) — coleta de dados", "",
              "Gerado por `python coleta/chi-2/importar.py`. Pacote em `data/coleta/chi-2/pacote/`.", "",
              f"**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1935 a 2026. **Edições:** {n_ed}: a "
              "Serie B de 1935 a 1941 (sem torneio em 1939), a División de Ascenso de 1943 a 1948 (o campeão subiu em 1945) e "
              "a División de Honor Amateur de 1949 a 1951 (o campeão subiu em 1949), só com o campeão e o vice (lista da "
              "RSSSF, `chile2champ.html`; 1946, 1950 e 1951 e os vices pelas Wikipédias em espanhol e em inglês, D-199 B); "
              "de 1952 em "
              "diante, uma por título (lista da RSSSF até 2020; historial da Wikipédia em espanhol de 2021 a 2026, D-30). "
              "1997 teve Apertura e Clausura com campeão; 2013 e 2017, os torneios de Transición. Fora: o \"Campeonato de "
              "Apertura de la Segunda División\" (1969-1990, sem título) e a copa curta de 1983; a \"Segunda División "
              "Profesional\" de 2012 em diante é o 3º nível.", "",
              f"**Edições sem jogos ({n_sem}):** 1935 a 1951 (só o campeão e o vice), 1993 a 1995 (só as tabelas da "
              "RSSSF) e 1992 (só o campeão). De 1987 a 1991, as tabelas e os jogos das liguillas.", "",
              "**1974:** a lista da RSSSF dá o Everton campeão; a página da temporada da própria RSSSF e a Wikipédia em "
              "espanhol (as duas finais) dão o Santiago Morning, com o Everton de vice: fica o Santiago Morning.", "",
              "**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/chi-1/rsssf/`): base de jogos de "
              "1952 a 1983 e de 1996 a 2013 (Transición), com fases, grupos, rodadas, datas e autores dos gols, e tabelas "
              "publicadas (conferência); de 2012 em diante, só o resumo (tabelas e playoffs). Wikipédia em espanhol (páginas "
              "\"Primera B de Chile <ano>\" e \"Liga de Ascenso de Chile <ano>\", `data/coleta/chi-2/wikipedia/`): jogos de "
              "2012 em diante; a ficha é a segunda fonte do campeão e do vice e a fonte do artilheiro.", "",
              "**Clubes:** a identidade segue a da chi-1 e a da chi-copa (`coleta/chi-1/clubes_chi.py`, "
              "`coleta/chi-copa/clubes_copa.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/chi-2/clubes_chi2.py`. "
              "Times reservas como \"<clube> (reservas)\".", "",
              "**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "
              "\"Desempate da promoção (contra a 1ª divisão)\"; ela e os desempates não contam na tabela, e quem só joga "
              "desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a "
              "calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: "
              "2 até 1994 e 3 a partir de 1995.", "",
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
    # CHI2-018 (parte 3b, 25/12/2026; D-75): o artilheiro da ficha da Wikipédia de uma temporada (1975, Jaime Fonseca) é
    # fonte única; fica só o de ARTILHEIROS_D75 (a lista da es conferida com a RSSSF)
    from explicacoes import ARTILHEIROS_D75 as _A75
    ARTILHEIROS_D75.update(_A75)
    from ler_rsssf import vices
    VICES.update(vices())
    from campeoes_wiki import vices as vices_wiki   # 2025 e 2026: a lista da RSSSF vai até 2024
    for _t, _v in vices_wiki().items():
        VICES.setdefault(_t, _v)
    for _t, _v in VICES_WIKI_ANTIGOS.items():   # CHI2-020 (25/12/2026)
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
