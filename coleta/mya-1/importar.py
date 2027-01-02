"""Monta o pacote do Campeonato Birmanês (mya-1) em data/coleta/mya-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1995/96 a 2025/26, as 30 da lista de campeões da
  RSSSF, "Number of Titles (30, since 1995/96)"): a Premier League de Rangum (1995/96 a 2008/09, 14 edições, com os
  rótulos de dois anos da RSSSF; a Wikipédia usa o ano de fim) e a Myanmar National League (2009/10 em diante, 16
  edições). 2021 (cancelada antes de começar, pelo golpe militar) fica sem edição; a Rangoon League antiga (1947 a
  1987/88), as copas e a 2026/27 ficam de fora. Campeão: a lista da RSSSF (campeoes.py); vice: o 2º da tabela.
  - só o campeão: 1995/96, 1996/97, 1997/98, 1998/99, 2000/01 e 2001/02 (sem tabela em fonte nenhuma; as páginas de
    1997/98 e 2001/02 só têm o campeão, SO_CAMPEAO); 2006/07 com os 14 participantes (PARTICIPANTES);
  - só a tabela: 1999/00, 2007/08 (a tabela incoerente da RSSSF, como publicada: decisão do Guilherme de 23/12/2026),
    2011 e 2012 na RSSSF (com os jogos do ogol);
  - tabela e parte dos jogos: 2002/03 (42 dos 91), 2003/04 (7 dos 120) e 2004/05 (41 dos 120); 2008/09 só com a tabela
    de março (8 rodadas, PARCIAL_MARCO), a ordem dos 5 primeiros e 2 jogos;
  - todos os jogos: 2005/06 e a MNL de 2009/10 em diante (2020: a tabela válida de 10 clubes e 90 jogos, sem os 21
    anulados do Chin United e do Zwekapin United, decisão do Guilherme de 23/12/2026).
- Jogos: da RSSSF (as rodadas, com a data); o ogol confere (2010 em diante) e dá os jogos de 2011 e 2012 (a RSSSF só tem
  a tabela); as caixas de jogo da Wikipédia dão os autores dos gols, o estádio e o público (2013 em diante).
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados e as caixas de jogo da Wikipédia.

Copiado do coleta/hkg-1/ (que veio do bhr-1, do vie-1 e do jor-1): os exemplos dos comentários das regras genéricas são
das ligas de onde o código veio e ficam como documentação do formato.

Uso: python coleta/mya-1/importar.py [temporada ...]   (ex.: 2005/06 2020)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_mya import CLUBES, clube  # noqa: E402
from explicacoes import ARTILHEIRO_WIKI, NOTA_JOGO, REBAIXAMENTO  # noqa: E402
from explicacoes import ARTILHEIRO_CONFERE, ARTILHEIRO_TM, CIDADE_EPOCA, GRAFIAS  # noqa: E402
from explicacoes import AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, JOGO_CORRIGE, LINHAS_EXTRA, LISTA_WIKI, TABELA_RSSSF, VICE  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mya-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
PONTOS_VITORIA: dict[str, int] = {}
EMPATES_PEN: set = set()
PARTE_2: set = set()
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
SO_PONTOS: dict = {}
MEIO_TURNO: set = set()
# as páginas da RSSSF que só têm o campeão (1997/98: "Champions 1998: Yangon City Development" e o campeonato dos
# estados; 2001/02: "Champions 2002: Ministry of Finance and Revenue", o jogo "Final match of elimination round" e
# torneios de ministérios): não são lidas
SO_CAMPEAO = {"1997/98", "2001/02"}
# só a lista dos clubes (2006/07: "Participants (14)", com "(relegated)" em dois)
PARTICIPANTES: dict = {
    "2006/07": ["Finance and Revenue", "Ministry of Commerce", "Transport", "Ministry of Energy", "YC Development Committee",
                "Kanbawza", "Construction", "Home Affairs", "Forestry", "Defence", "Myanmar Railway", "A&I",
                "Ministry of Electric Power", "Ministry of Communications, Post and Telephone"],
}
REBAIXADOS_PARTICIPANTES = {"2006/07": {"Ministry of Electric Power", "Ministry of Communications, Posts and Telegraphs"}}
# 2008/09: a RSSSF só tem a tabela de março (8 rodadas, "Table (Mar)"), que vai para tabelas_publicadas, e a ordem dos 5
# primeiros da tabela final ("Top Final Table"), que é a classificação
PARCIAL_MARCO = {"2008/09": ["Commerce", "Finance & Revenue", "Energy", "Construction", "Air Bagan"]}
# a tabela final pela Wikipédia
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF = {"2006/07"}   # 2006/07: a página só tem os participantes; os jogos são das copas
# tabela parcial: só os primeiros
PARCIAL: dict = {}
TEXTO_TEMPORADA = {
    "1995/96": "a RSSSF e a Wikipédia (\"1996\") só têm o campeão",
    "1996/97": "a RSSSF e a Wikipédia (\"1997\") só têm o campeão",
    "1997/98": "a RSSSF e a Wikipédia (\"1998\") só têm o campeão (\"Champions 1998: Yangon City Development\")",
    "1998/99": "a RSSSF e a Wikipédia (\"1999\") só têm o campeão",
    "1999/00": "a RSSSF só tem a tabela final, sem os jogos (Wikipédia: \"2000\", a mesma tabela)",
    "2000/01": "a RSSSF e a Wikipédia (\"2001\") só têm o campeão",
    "2001/02": "a RSSSF só tem o campeão (\"Champions 2002\") e um jogo da fase eliminatória (\"Final match of elimination "
               "round\": Ministry of Finance and Revenue 3-2 Ministry of Forestry), que fica fora; a Wikipédia (\"2002\") só "
               "tem o campeão",
    "2002/03": "a RSSSF tem a tabela final e 44 dos 91 jogos (\"Known Results\"), alguns com os autores; os 2 jogos do "
               "\"Infantry\", que não está na tabela, ficam fora (fontes.FORA_DA_TABELA); a Wikipédia (\"2003\") copia a "
               "tabela",
    "2003/04": "a RSSSF tem a tabela final e só 7 jogos (a Wikipédia, \"2004\", copia a tabela)",
    "2004/05": "turno único com 16 clubes: a RSSSF tem a tabela de 15 (o Padamya Naga, = Ruby Dragon, sem os números: \"?\"; "
               "a nota \"12 more wins than losses, overall goal difference 48\" diz que ele teve 12 derrotas a mais que "
               "vitórias e saldo de -48) e 41 dos 120 jogos, de março a maio de 2005; os jogos de junho e julho de 2004 "
               "da página ficam fora (\"2004 matches probably not part of season\", fontes.ANTES); a Wikipédia (\"2005\") "
               "copia a tabela",
    "2005/06": "turno único com 16 clubes, todos os 120 jogos com a data e a rodada (RSSSF); a Wikipédia (\"2006\") copia a "
               "tabela",
    "2006/07": "a RSSSF só tem os 14 participantes e o campeão (\"Champions: Finance and Revenue [aka Customs]\"); a lista "
               "dos participantes marca o Kanbawza com \"(champions)\", que não bate com a lista de campeões da RSSSF nem "
               "com a Wikipédia (\"2007\": Finance and Revenue); o Ministry of Electric Power e o Ministry of "
               "Communications, Post and Telephone caíram",
    "2008/09": "a RSSSF só tem a tabela de março (8 rodadas, \"Table (Mar)\", em tabelas_publicadas, com o Air Bagan com "
               "\"[-3?]\"), a ordem dos 5 primeiros da tabela final (\"Top Final Table\": a classificação) e 2 jogos da 1ª "
               "rodada; a Wikipédia (\"2009\") só tem o campeão",
    "2009/10": "primeira temporada da Myanmar National League (a liga profissional, de setembro de 2009 a janeiro de 2010); "
               "a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 20 dos 28 pares, e não há outra fonte do "
               "mando (o ogol não tem os jogos; a Wikipédia não tem a matriz): fica o mando da lista",
    "2010": "a lista da RSSSF e o ogol põem o mesmo clube na frente nos dois jogos de 12 pares (11 no ogol, os mesmos), e a "
            "Wikipédia não tem a matriz: fica o mando da lista",
    "2011": "a RSSSF só tem a tabela final; os jogos são os do ogol (o ogol põe o Yangon United em casa nos dois jogos com o "
            "Ayeyawady United, 29/05 e 28/09; sem outra fonte do mando)",
    "2012": "a RSSSF só tem a tabela final; os jogos são os do ogol",
    "2017": "o Nay Pyi Taw abandonou a liga no 2º turno: os 5 jogos que faltavam dele foram dados ao adversário por 3-0 "
            "(RSSSF: \"awarded 0-3, Nay Pyi Taw forfeited\"); o GFA x Yadanarbon também foi dado (0-3)",
    "2020": "a liga parou de 24/03 a 21/08/2020 pela covid-19; na parada, o Chin United e o Zwekapin United desistiram e os "
            "jogos deles foram anulados (RSSSF: \"withdrew; all results annulled\", 21 jogos): a tabela válida tem 10 "
            "clubes e 90 jogos, e o Shan United é o campeão (decisão do Guilherme de 23/12/2026); os jogos anulados ficam "
            "fora",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols: só o resultado
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if c == j["vencedor"] else "derrotas"] += 1
                x["pontos"] += pv if c == j["vencedor"] else 0
            continue
        if j["gm"] is None:
            continue
        if j.get("ambos"):   # derrota por 0-3 dada aos dois clubes (2003/04)
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
                t[c]["gols_contra"] += 3
            continue
        zera = sem_gols_awd and j.get("awd")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += 0 if zera else gp
            x["gols_contra"] += 0 if zera else gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def vencedor(j: dict) -> str | None:
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (TABELA_WIKI; não usada em Mianmar); 3 pontos por
    vitória."""
    pv = 3
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": pv * x["v"] + x["e"] + x["ajuste"],
             "obs": "Relegated" if x.get("rebaixado") else "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI and tp not in SO_CAMPEAO else []
    tab = tabs[0] if tabs else []
    if tp in PARCIAL_MARCO:   # 2008/09: a tabela de março vai para tabelas_publicadas; a classificação é a ordem dos 5
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                     "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                     "gols_contra": x["gc"], "pontos": x["pontos"],
                     "fonte": f"RSSSF ({fid}: tabela de março, {x['jogos']} jogos)"} for x in tab]
        r["clf"] = [{"posicao": k, "clube": clube(n, tp), "jogos": None, "vitorias": None, "empates": None,
                     "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                     "situacao": "campeao" if k == 1 else "",
                     "fonte": f"RSSSF ({fid}: \"Top Final Table\", só a ordem dos 5 primeiros)", "observacao": ""}
                    for k, n in enumerate(PARCIAL_MARCO[tp], 1)]
        assert r["clf"][0]["clube"] == of["campeao"], (tp, r["clf"][0], of["campeao"])
        r["n"] = len(tab)
        r["pv"] = pontos_vitoria(tab)
        tab = []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": ob, "secao": "Final Table"}
               for k, (n, jg, pt, ob) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "secao": "Participants",
                "obs": "Relegated" if clube(n, tp) in REBAIXADOS_PARTICIPANTES.get(tp, set()) else ""}
               for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    for extra in LINHAS_EXTRA.get(tp, []):   # a linha que a RSSSF dá sem os números (explicacoes.LINHAS_EXTRA)
        pos, nome, jg, v, e, d, gp, gc, pts, ob = extra
        tab = sorted(tab + [{"pos": pos, "nome": nome, "clube": clube(nome, tp), "jogos": jg, "v": v, "e": e, "d": d,
                             "gp": gp, "gc": gc, "pontos": pts, "obs": "", "obs_bruta": "", "secao": tab[0]["secao"],
                             "nota": ob}], key=lambda x: x["pos"] or 99)
    if tp not in PARCIAL_MARCO:
        r["n"] = len(tab)
    pv = PONTOS_VITORIA.get(tp) or pontos_vitoria(tab) or r["pv"]
    r["pv"] = pv
    if tp in MEIO_TURNO:   # 1988/89: a tabela do meio do turno só em tabelas_publicadas; a classificação, só o campeão
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                     "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                     "gols_contra": x["gc"], "pontos": x["pontos"],
                     "fonte": f"RSSSF ({fid}: tabela do meio do turno, {x['jogos']} jogos)"} for x in tab]
        r["clf"] = [{"posicao": 1, "clube": of["campeao"], "jogos": None, "vitorias": None, "empates": None,
                     "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                     "situacao": "campeao", "fonte": "RSSSF (lista de campeões; a página só tem a tabela do meio do turno)",
                     "observacao": ""}]
        r["formato"] = formato(tp, r)
        return r
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF and tp not in SO_CAMPEAO else []
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            if "data" in muda and muda["data"] is None:   # sem a data, sem a hora do ogol
                j["hora"] = None
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (os que foram excluídos ou desistiram saem da tabela da RSSSF: "-.Tuen Mun Progoal disqualified")
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS and tp not in PARCIAL:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (ela fecha a tabela final em todas as temporadas completas e o ogol não); o
    # ogol fica para conferir e para 2025/26 (a RSSSF só com a tabela)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # 2025/26: o que falta no ogol, pela matriz da Wikipédia
        tem = {(j["mandante"], j["visitante"]) for j in og}
        faltam = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp,
                          obs=["o ogol não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"])
                  for (m, v), (gm, gv) in F.wiki_resultados(tp).items() if (m, v) not in tem]
        if len(og) + len(faltam) <= esperados:
            og = og + faltam
            if faltam:
                r["obs"].append(f"{len(faltam)} jogo(s) que o ogol não tem, pela matriz da Wikipédia (sem a data)")
    if og:
        liga, r["fonte_jogos"] = og, "ogol"
        if esperados and len(og) < esperados and rj:   # o jogo que falta (ou está sem placar) no ogol vem da RSSSF
            tem = {id(x) for x in casar(og, rj).values()}
            falta = [j for j in rj if id(j) not in tem]
            if len(og) + len(falta) <= esperados:
                liga = og + falta
                for j in falta:
                    j["obs"].append("o ogol não tem o placar deste jogo: entra pela RSSSF")
                if falta:
                    r["obs"].append(f"{len(falta)} jogo(s) sem placar no ogol entraram pela RSSSF")
    elif rj:   # o desempate do título (extra) entra depois, com a liga de qualquer fonte
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
        if any(j.get("cruzada") for j in rj):
            r["obs"].append(f"{sum(1 for j in rj if j.get('cruzada'))} jogo(s) só na tabela de confrontos da RSSSF (sem a data)")
    elif F.wiki_resultados(tp):   # 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    for o in F.ogol_sem_placar(tp):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((tp, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA" and not any((j["mandante"], j["visitante"]) == (o["mandante"], o["visitante"])
                                                    and j["fonte"] == "RSSSF" for j in liga):
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # jogo do ogol com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] != "ogol":
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2025/26 não tem os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]
            and tp not in PARCIAL}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par: a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, ou os dois virados; 2022/23: 9 jogos):
    # se os mandos da lista não batem com a matriz nos dois jogos e outra combinação (um jogo em cada mando) bate, fica ela
    if r["fonte_jogos"] == "RSSSF" and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("awd"):
                por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        viradas = 0

        def placar(j, a):   # o placar do jogo com o `a` como mandante
            return (j["gm"], j["gv"]) if j["mandante"] == a else (j["gv"], j["gm"])

        for jj in por_par.values():
            if len(jj) != 2:
                continue
            a, b = sorted({jj[0]["mandante"], jj[0]["visitante"]})
            w_ab, w_ba = wr.get((a, b)), wr.get((b, a))
            if w_ab is None or w_ba is None:
                continue
            atual = [(j["mandante"], j["visitante"]) for j in jj]
            # (o par com o mesmo placar e o mesmo clube na frente nos dois jogos também bate com a matriz num dos
            # mandos: não é pulado; parecer da revisão de 30/12/2026)
            if atual[0] != atual[1] and all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            # o jogo que fica com o `a` em casa
            cands = [c for c in (jj[0], jj[1]) if placar(c, a) == w_ab and placar(jj[1] if c is jj[0] else jj[0], b) == w_ba]
            com_ogol = ""
            if len(cands) == 2:   # os dois jogos com o mesmo placar: a matriz não diz qual é de cada mando; o ogol, pela data
                cands = [c for c in jj if c["data"] and any(o["data"] == c["data"] and (o["mandante"], o["visitante"]) == (a, b)
                                                            for o in og_conf)]
                cands = cands if len(cands) == 1 else []
                com_ogol = " e pelo ogol na data"
            for casa_a in cands[:1]:
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                    if jg["mandante"] != mand:
                        pm = placar(jg, mand)
                        jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                        jg["obs"].append(f"mando pela matriz de resultados da Wikipédia{com_ogol} (a lista da RSSSF não diz o "
                                         "mando)")
                        viradas += 1
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    idx = casar(liga, rj)
    # onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas
    if r["fonte_jogos"] == "ogol" and rj and wr:
        for j in liga:
            x = idx.get(id(j))
            w = wr.get((j["mandante"], j["visitante"]))
            if (j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido") or not x or x.get("awd") or w is None
                    or (x["gm"], x["gv"]) != w or w == (j["gm"], j["gv"])):
                continue
            antes = (j["gm"], j["gv"])
            j["gm"], j["gv"] = w
            j["corrigido"] = True
            j["obs"].append(f"placar da RSSSF e da Wikipédia ({w[0]}-{w[1]}; o ogol dá {antes[0]}-{antes[1]})")
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): placar da RSSSF e da Wikipédia "
                            f"(o ogol dá {antes[0]}-{antes[1]})")
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado
            trocou = False
            for j in liga:
                if j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido"):
                    continue
                x = idx.get(id(j))
                cands = ([((x["gm"], x["gv"]), "RSSSF")] if x else []) + \
                    ([(wr[(j["mandante"], j["visitante"])], "Wikipédia")] if (j["mandante"], j["visitante"]) in wr else [])
                for placar, fonte in cands:
                    if placar == (j["gm"], j["gv"]):
                        continue
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = placar
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da {fonte} ({placar[0]}-{placar[1]}; o ogol dá {antes[0]}-{antes[1]}): a tabela "
                                        "da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da {fonte} (o ogol dá {antes[0]}-{antes[1]})")
                        break
                    j["gm"], j["gv"] = antes
    # data da RSSSF nos jogos do ogol quando difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"]:
                continue
            fora = not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)")
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia : fica a
        # data da RSSSF, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"]:
                continue
            dobra = any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
            livre = all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"]))
            if dobra and livre:
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']}, quando um dos clubes tem outro jogo)")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro "
                            "jogo do clube)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data): fica a
        # do ogol, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        for j in liga:
            x = outro.get(id(j))
            if not x or not x["data"] or not j["data"] or x["data"] == j["data"]:
                continue
            if any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"])) and \
                    all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"])):
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data do ogol (a RSSSF dá {j['data']}, quando um dos clubes tem outro jogo)")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: data do ogol ({x['data']}; a RSSSF dá {j['data']})")
                j["data"] = x["data"]
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    if rj and og:
        outro = casar(liga, rj)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, dif)
    # placares que ficam x a matriz de resultados da Wikipédia
    if wr and liga and r["fonte_jogos"] != "Wikipédia":
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    liga += extra
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título
        r["fonte_jogos"] = "RSSSF"
    # autores e público da RSSSF também nos jogos do ogol (o jogo casado, com o mesmo placar)
    idx = casar(liga, rj)
    for j in liga:
        x = idx.get(id(j))
        if j["fonte"] == "ogol" and x and (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            j["autores"] = j["autores"] or x["autores"]
            j["publico"] = j["publico"] or x["publico"]
            j["gols_texto"] = j.get("gols_texto") or x.get("gols_texto", "")
    # autores (RSSSF)
    for j in liga:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    caixas_wiki(tp, liga, r)
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: {r['fonte_tabela']} {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF" and tp not in EMPATES_PEN:   # a Wikipédia conta o empate nos pênaltis como vitória
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + ("; a classificação é a tabela no momento do abandono" if tab else
                                                               "; sem tabela"))
    if tp not in PARCIAL_MARCO:   # 2008/09: a classificação já é a ordem dos 5 primeiros
        r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga or r["clf"]))
    r["formato"] = formato(tp, r)
    return r


def caixas_wiki(tp: str, jogos: list[dict], r: dict) -> None:
    """Os autores dos gols, o público e o estádio das caixas de jogo do artigo da temporada na Wikipédia ("football box
    collapsible", 2004/05 em diante, em parte) nos jogos que ficam: o jogo casado pelo par de clubes e pela data mais
    perto (até 3 dias; o jogo sem data, 2010/11, pelo par), com o mesmo placar. Os gols só entram quando a caixa tem o autor de todos os gols
    do jogo; a RSSSF não tem os autores da liga."""
    cx = F.wiki_caixas(tp)
    if not cx:
        return
    alvo = [j for j in jogos if j["gm"] is not None and not j.get("awd")]
    idx = casar(alvo, [dict(x, data=x["data"]) for x in cx])
    n_gols = n_jogos = dif = iguais = 0
    for j in alvo:
        x = idx.get(id(j))
        if not x:
            continue
        if j["data"] and x["data"]:
            dias = abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days)
            # jogo com data: só a caixa da mesma data (até 3 dias), ou com o ano errado na caixa (2017, 2018 e 2025/26:
            # "14 January 2016" num jogo de 2017; o mesmo dia e mês)
            if dias > 3 and min(abs(dias - 365), abs(dias - 366)) > 3:
                continue
        elif j["data"]:
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (caixa da Wikipédia "
                             f"{x['gm']}-{x['gv']})")
            continue
        iguais += 1
        j["publico"] = j.get("publico") or x["publico"]
        j["estadio"] = j.get("estadio") or x["estadio"]
        if not j["gols"] and x["gols1"] is not None and x["gols2"] is not None and                 (len(x["gols1"]), len(x["gols2"])) == (j["gm"], j["gv"]) and (j["gm"] or j["gv"]):
            j["gols"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia"}
                         for c, lado in ((j["mandante"], x["gols1"]), (j["visitante"], x["gols2"]))
                         for nome, mi, ac, tipo in lado]
            for g in j["gols"]:   # "90+3" na caixa; "93" vira 90 + 3
                if g["acrescimo"] is None and g["minuto"] > 90 and not j["prorrogacao"]:
                    g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
            n_gols += len(j["gols"])
            n_jogos += 1
    r["conf"]["caixas da Wikipédia"] = (iguais, dif)
    if n_gols:
        r["obs"].append(f"autores dos gols de {n_jogos} jogo(s) pelas caixas de jogo do artigo da Wikipédia ({n_gols} gols)")


def _sem_minuto(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """Os autores sem o minuto ("[Nome A, Nome B; Nome C]", "[Nome A (2); Nome B]", "Nome (pen)"), com o minuto em
    parte ("Nome A 13, Nome B"), nos poucos jogos da RSSSF com autores (as finais de 1995/96 e 1996/97). Autor desconhecido
    ("?") ou um lado sem nome: None (o texto fica em gols_texto)."""
    s = (txt or "").strip().lstrip("[").rsplit("]", 1)[0]
    if not s or "?" in s:
        return None
    lados = s.split(";") if gm and gv else ([s, ""] if gm else ["", s])
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z'][A-Za-z'. -]*?)(?:\s+(\d+)(?:\+(\d+))?\s*(pen|og)?)?\s*(?:\((\d+)\))?\s*(?:\((pen|og)\))?",
                             item)
            if not m:
                return None
            tipo = m.group(4) or m.group(6)
            tipo = "contra" if tipo == "og" else "penalti" if tipo == "pen" else "normal"
            minuto = int(m.group(2)) + int(m.group(3) or 0) if m.group(2) else None
            gols += [(m.group(1).strip(), minuto, tipo)] * int(m.group(5) or 1)
        saida.append(gols)
    if (len(saida[0]), len(saida[1])) != (gm, gv):
        return None
    return saida[0], saida[1]


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    lados = (j["mandante"], j["visitante"])
    if not a or sum(len(x) for x in a) != j["gm"] + j["gv"]:
        a = _sem_minuto(j["autores"], j["gm"], j["gv"]) or a
    if not a:
        return [], j["autores"].strip("[] ")
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    publicadas = [(("Liga", ""), x) for x in tab]
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for (f, g), x in publicadas]
    obs_linha = {}
    pen = F.ler_rsssf.empates_penaltis(tp) if tp in EMPATES_PEN else {}
    for x in tab:
        if x["nome"] in pen:
            g_, p_ = pen[x["nome"]]
            obs_linha[x["clube"]] = (f"dos {x['e']} empates, {g_} ganho(s) nos pênaltis (2 pontos) e {p_} perdido(s) (1 ponto) "
                                     f"(RSSSF: \"{g_}/{p_}\")")
        if x.get("nota"):
            obs_linha[x["clube"]] = x["nota"]
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]] = "co-campeão (título dividido; D-07)"
    ordem = list(tab)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if tp in EMPATES_PEN and x["nome"] in pen:   # o ponto a mais de cada empate ganho nos pênaltis
            ajuste = pen[x["nome"]][0]
        elif pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # o desempate do título
    return saida


def formato(tp: str, r: dict) -> str:
    if r["of"].get("sem_campeao") and not r["n"]:
        return "pontos corridos (não terminou; sem dados)"
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão" + (" e o vice)" if r["of"].get("vice") else ")")
    if tp in PARCIAL:
        return "pontos corridos (só os dois primeiros da tabela), com desempate do título"
    if tp in EMPATES_PEN:
        return f"pontos corridos, {r['n']} clubes, com o empate decidido nos pênaltis (2 pontos para o vencedor, 1 para o perdedor)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return f"pontos corridos, {r['n']} clubes (só os jogos e os pontos da tabela final)"
    if tp in MEIO_TURNO:
        return f"pontos corridos, {r['n']} clubes (só a tabela do meio do turno e o campeão)"
    if tp in PARCIAL_MARCO:
        return (f"pontos corridos, {r['n']} clubes (só a tabela de março, a ordem dos 5 primeiros da tabela final e "
                f"{len(r['jogos'])} jogos)")
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def _tipografia(nome: str) -> str:
    """A grafia sem as diferenças de tipografia: maiúsculas, acentos, hífen ou espaço, apóstrofo, hífen dobrado."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'\-]+", " ", n).strip()


def juntar_grafias(res: list[dict]) -> None:
    """O mesmo jogador escrito de jeitos que só diferem na tipografia (maiúsculas, acentos, hífen, apóstrofo), no mesmo
    clube: fica a grafia mais usada na liga (parecer da revisão de 30/12/2026). Grafias com outra letra ou sem o artigo
    não se juntam: sem prova de que é o mesmo jogador."""
    cont = defaultdict(Counter)
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                cont[(g["clube"], _tipografia(g["jogador"]))][g["jogador"]] += 1
    canon = {}
    for k, c in cont.items():
        if len(c) > 1:
            melhor = sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0]
            for nome in c:
                canon[(k[0], nome)] = melhor
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                g["jogador"] = canon.get((g["clube"], g["jogador"]), g["jogador"])


def _chave_grafia(nome: str) -> str:
    """A chave das grafias do mesmo jogador (regra comum de 02/01/2027): sem acento, apóstrofo, hífen e espaço, com a
    letra dobrada simples."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"(.)\1+", r"\1", re.sub(r"[\s'\-.]+", "", n))


def _completo(nome: str) -> int:
    """Quantas partes de 2 letras ou mais o nome tem (o nome mais completo fica)."""
    return sum(1 for p in re.split(r"[\s\-]+", nome) if len(p.strip(".'")) >= 2)


def juntar_grafias_temporada(res: list[dict]) -> None:
    """As grafias do mesmo jogador no mesmo clube e na mesma temporada (regra comum de 02/01/2027, D-313; MYA1-001): as
    que só diferem no apóstrofo, no hífen, no espaço e na letra dobrada (_chave_grafia) e as da lista conferida
    (explicacoes.GRAFIAS: letra trocada, ordem trocada, nome curto). Fica o nome mais completo (no empate, o mais usado na
    temporada e depois no clube na liga). Os homônimos numerados da Wikipédia ("Nyi Nyi Aung (2)") não se juntam."""
    no_clube = Counter((g["clube"], g["jogador"]) for r in res for j in r["jogos"] for g in j["gols"])
    for r in res:
        alias = {(c, a): b for (t, c), m in GRAFIAS.items() if t == r["tp"] for a, b in m.items()}
        gs = [g for j in r["jogos"] for g in j["gols"] if g["jogador"]]
        grupo = defaultdict(Counter)
        for g in gs:
            n = alias.get((g["clube"], g["jogador"]), g["jogador"])
            grupo[(g["clube"], _chave_grafia(n) if not re.search(r"\(\d\)$", n) else n)][g["jogador"]] += 1
        canon = {}
        for (c, _), cont in grupo.items():
            if len(cont) > 1:
                alvos = {alias[(c, n)] for n in cont if (c, n) in alias} & set(cont)
                # a grafia escolhida na lista (explicacoes.GRAFIAS) fica; sem ela, a mais completa
                melhor = sorted(cont, key=lambda n: (n not in alvos, -_completo(n), -cont[n], -no_clube[(c, n)], n))[0]
                canon.update({(c, n): melhor for n in cont})
        for g in gs:
            g["jogador"] = canon.get((g["clube"], g["jogador"]), g["jogador"])


def homonimos(res: list[dict]) -> None:
    """MYA1-003 (revisão de 02/01/2027): o número que as caixas da Wikipédia põem para separar dois jogadores de mesmo
    nome ("Nyi Nyi Aung(2)", "Aung Moe Htwe(1)") sai do nome: fica o clube e o número ("Nyi Nyi Aung (Hantharwady, n.
    2)"), com a nota na observação da edição. Os numerados ficam à parte do jogador sem o número (no mesmo clube há os
    dois: "Aung Moe Htwe" e "Aung Moe Htwe (2)" em 2020, "Aung Moe Htwe" e "Aung Moe Htwe (1)" na tabela de artilheiros
    de 2022; sem prova de qual é qual entre as temporadas)."""
    for r in res:
        vistos = set()
        for j in r["jogos"]:
            for g in j["gols"]:
                m = re.fullmatch(r"(.+?) \((\d)\)", g["jogador"] or "")
                if m:
                    novo = f"{m.group(1)} ({g['clube'].split()[0]}, n. {m.group(2)})"
                    vistos.add((g["jogador"], novo))
                    g["jogador"] = novo
        for antes, novo in sorted(vistos):
            r["obs"].append(f"autor homônimo: as caixas da Wikipédia escrevem \"{antes.replace(' (', '(')}\" para separar "
                            f"dois jogadores de mesmo nome; fica \"{novo}\"")


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # os nomes dos artigos da Wikipédia: "Myanmar Premier League" até 2008/09 e "Myanmar National League" de 2009/10 em
    # diante (sem o patrocinador: "MNL Grand Royal League" de 2010 a 2015)
    if tp < "2009/10":
        return f"Myanmar Premier League {tp}"
    return f"Myanmar National League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in LISTA_WIKI:
            r["obs"].append(LISTA_WIKI[r["tp"]])
    for r in res:   # o rebaixamento que a tabela não marca ou que a página desfaz (explicacoes.REBAIXAMENTO)
        for c, (caiu, nota) in REBAIXAMENTO.get(r["tp"], {}).items():
            linha = next((x for x in r["clf"] if x["clube"] == c), None)
            if linha is None:
                if not caiu:
                    continue
                linha = {"posicao": len(r["clf"]) + 1, "clube": c, "jogos": None, "vitorias": None, "empates": None,
                         "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                         "situacao": "", "fonte": "RSSSF (a nota da página)", "observacao": ""}
                r["clf"].append(linha)
            if linha["situacao"] != "campeao":
                linha["situacao"] = "rebaixado" if caiu else ""
            linha["observacao"] = "; ".join(x for x in (linha["observacao"], nota) if x)
    juntar_grafias(res)
    juntar_grafias_temporada(res)
    homonimos(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("co_campeao"), of.get("vice")) if c}   # as edições só com o campeão e o vice
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": "" if tp in PARCIAL else r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "oficial": "sim",
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF; a mesma da Wikipédia)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        F.datas_finais(r["jogos"])   # D-259 e D-246 (a data de antes fica em data_ordem: os ids não mudam)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            obs += [NOTA_JOGO[(tp, j["data"], j["mandante"], j["visitante"])]] if (tp, j["data"], j["mandante"], j["visitante"]) in NOTA_JOGO else []
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("sem_placar"):
                    obs.append("a RSSSF dá só o vencedor (\"+:-\"), sem placar: fica 3-0, o placar dos jogos dados da época")
                if j.get("ambos"):
                    obs.append("decidido fora de campo: derrota por 0-3 dada aos dois clubes (RSSSF: \"awarded 0-3 loss to "
                               "both\"; abandonado aos 31 minutos com 0-1, por violência); no placar, 0-3 ao mandante")
                elif not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": j.get("estadio"), "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            for a0, a1, cid, prova in CIDADE_EPOCA.get(c["clube"], []):   # a cidade da época (D-29 a; regra (g))
                if a0 <= ini <= a1:
                    c["observacao"] = "; ".join(x for x in (c["observacao"], f"cidade da época: {cid} ({prova})") if x)
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        if tp in ARTILHEIRO_CONFERE:   # D-75: duas fontes independentes que batem (MYA1-002)
            for jog, cl_, n_, fonte in ARTILHEIRO_CONFERE[tp]:
                usados.add(cl_)
                ar_l.append({"temporada": tp, "jogador": jog, "clube": cl_, "gols": n_, "fonte": fonte + " (D-75)"})
        elif gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:   # D-75: só quando uma fonte independente (o transfermarkt, ARTILHEIRO_TM) dá os mesmos jogadores e gols
                topo = max(sum(c.values()) for c in por.values())
                lideres = sorted(p_ for p_, c in por.items() if sum(c.values()) == topo)
                w = ARTILHEIRO_WIKI.get(tp)
                tm = ARTILHEIRO_TM.get(tp)
                # (os autores da soma vêm das caixas de jogo da Wikipédia en: a Golden Boot, do artigo da liga na mesma
                # Wikipédia, não é fonte independente; recado de 02/01/2027, D-75 e D-312)
                if tm and sorted(n for n, _, _ in tm) == lideres and all(g_ == topo for _, _, g_ in tm):
                    bate_w = w and _tipografia(w[0]) in [_tipografia(x) for x in lideres] and w[1] == topo
                    for p_ in lideres:
                        nome_tm = next(x for n, x, _ in tm if n == p_)
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": por[p_].most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}; caixas de jogo da "
                                              f"Wikipédia en) e transfermarkt (M League, torschuetzenliste: {nome_tm}, {topo})"
                                              + ("; a Golden Boot da Wikipédia dá o mesmo" if bate_w else
                                                 f"; a Golden Boot da Wikipédia dá {w[0]} ({w[1]})" if w else "")
                                              + " (a mesma Wikipédia das caixas: não conta como 2ª fonte) (D-75)"})
                elif tm and all(p_ in [n for n, _, _ in tm] for p_ in lideres):
                    # D-324 caso 3 (D-253), 02/01/2027: o transfermarkt confirma o jogador com outro número (ou empatado
                    # com outro): fica o número da soma, que cobre 95% ou mais dos gols, com os outros números na fonte
                    bate_w = w and _tipografia(w[0]) in [_tipografia(x) for x in lideres] and w[1] == topo
                    outros = [x for n, x, _ in tm if n not in lideres]
                    for p_ in lideres:
                        nome_tm, n_tm = next((x, g_) for n, x, g_ in tm if n == p_)
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": por[p_].most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}; caixas de jogo da "
                                              f"Wikipédia en): {p_}, {topo}; o transfermarkt (M League, torschuetzenliste) "
                                              f"confere o jogador com outro número: {nome_tm}, {n_tm}"
                                              + (f" (empatado com {', '.join(outros)}, que a soma dá com menos)" if outros
                                                 else "")
                                              + ("; a Golden Boot da Wikipédia dá o mesmo da soma" if bate_w else
                                                 f"; a Golden Boot da Wikipédia dá {w[0]} ({w[1]})" if w else "")
                                              + " (a mesma Wikipédia das caixas: não conta como 2ª fonte); fica o número "
                                                "da soma, que cobre 95% ou mais dos gols (D-253, D-324)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(x for x in (ed_l[-1]["observacao"], (
                        f"artilheiro: a soma dos gols com autor ({autores_ed} de {gols_ed}; caixas de jogo da Wikipédia en) "
                        f"dá {', '.join(lideres)} ({topo})"
                        + (f", a Golden Boot da Wikipédia en (Myanmar National League), {w[0]} ({w[1]})" if w else "")
                        + (f", e o transfermarkt, {', '.join(x for _, x, _ in tm)} ({tm[0][2]})" if tm else
                           ", e o transfermarkt não tem a lista completa")
                        + "; sem duas fontes independentes iguais, fica de fora (D-75)")) if x)
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = e["temporada"] if any(x["temporada"] == e["temporada"] for x in lista()) else None   # baixar_ogol.ROTULO
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if tp and clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(tp[:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, provincia, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "mya-1", "nome": "Campeonato Birmanês", "nome_curto": "Birmanês", "tipo": "liga", "nivel": 1,
        "pais": "MYA", "pais_nome": "Mianmar", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Birmanês",
        "menu_painel": "Mianmar · 1ª divisão", "do_painel": "do Campeonato Birmanês", "o_painel": "o Campeonato Birmanês",
        "observacao": "a Premier League de Rangum (1995/96 a 2008/09, liga dos clubes dos ministérios, a 1ª divisão do "
                      "país) e a Myanmar National League (2009/10 em diante, profissional); 2021 não foi disputada (o golpe "
                      "militar); de 1995/96 a 2001/02 e em 2006/07 só o campeão"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "MYA", "nome": "Mianmar", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
