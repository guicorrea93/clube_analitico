"""Monta o pacote do Campeonato Honconguês (hkg-1) em data/coleta/hkg-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1908/09 a 2025/26, as 115 da lista de campeões
  da RSSSF e da Wikipédia: a First Division de 1908/09 a 2013/14 e a Premier League de 2014/15 em diante; de 1942 a 1945
  não houve campeonato; 2026/27, em andamento, fica de fora). Campeão e vice: a lista da RSSSF (campeoes.py). Os anos de
  antes da guerra (1908/09 a 1941/42) entram como oficiais, com a nota da RSSSF de que a federação só reconhece os
  títulos desde 1945 (campeoes.NOTA_ANTES_DA_GUERRA). Sem campeão: 1941/42 (não terminou) e 2021/22 (abandonada).
  - só o campeão (17): 1910/11, 1911/12, 1913/14, 1915/16 a 1917/18, 1919/20, 1920/21, 1922/23, 1927/28, 1931/32,
    1937/38 a 1939/40, 1945/46 e 1946/47; e 1941/42, sem dados;
  - só a tabela: as outras de antes da guerra (1921/22 só com os dois primeiros e o desempate, PARCIAL; 1926/27 pela
    tabela da Wikipédia, porque a da RSSSF vem sem as posições) e de 1947/48 a 1994/95 (1963/64 com a tabela de
    confrontos; 1987/88 e 1988/89 com os empates decididos nos pênaltis, EMPATES_PEN; alguns resultados soltos);
  - em fases (parte2.py): 1995/96 a 2000/01 (duas fases ou fase de classificação e grupos do título e do rebaixamento
    com metade dos pontos, e a Grand Final), 2020/21 e 2025/26 (fase regular e grupos com os pontos acumulados);
  - tabela única com jogos: 2001/02 a 2024/25 (menos 2020/21); 2010/11 pela matriz da Wikipédia e 2011/12 pelo ogol.
- Jogos: da RSSSF (as rodadas, com a data); o ogol confere (2008/09 em diante); sem jogos na RSSSF, os do ogol (2011/12)
  ou os da matriz da Wikipédia (2010/11, sem a data).
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.

Uso: python coleta/hkg-1/importar.py [temporada ...]   (ex.: 1963/64 2019/20)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2  # noqa: E402
from campeoes import NOTA_ANTES_DA_GUERRA, lista  # noqa: E402
from clubes_hkg import CLUBES, clube  # noqa: E402
from explicacoes import AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, JOGO_CORRIGE, LINHAS_EXTRA, LISTA_WIKI, TABELA_RSSSF, VICE  # noqa: E402
from explicacoes import NAO_REBAIXADO, REBAIXADO  # noqa: E402
from explicacoes import ARTILHEIRO, ARTILHEIRO_CONFERE, GRAFIA_UMA_LETRA, TM_DATAS, WIKI_CORRIGE  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "hkg-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver (1987/88 e 1988/89: os empates decididos nos pênaltis valiam 2 ou 1)
PONTOS_VITORIA: dict[str, int] = {"1987/88": 3, "1988/89": 3}
# os empates decididos nos pênaltis ("19  5/2  1": 5 empates ganhos nos pênaltis, que valiam 2 pontos, e 2 perdidos, que
# valiam 1): a tabela fica com os 7 empates; o ponto a mais de cada empate ganho vai para a observação da linha
EMPATES_PEN = {"1987/88", "1988/89"}
# as temporadas em fases (parte2.py)
PARTE_2 = {"1995/96", "1996/97", "1997/98", "1998/99", "1999/00", "2000/01", "2020/21", "2025/26"}
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
SO_PONTOS: dict = {}
MEIO_TURNO: set = set()
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga (1926/27: os jogos da página são de exibição, "Gala matches", e de seleções)
SEM_JOGOS_RSSSF = {"1926/27"}
# tabela parcial: só os primeiros (o número de clubes não é conhecido)
PARCIAL = {"1921/22": "a RSSSF só tem os dois primeiros (\"Top Final Standings\", 29 pontos cada) e o desempate do "
                      "título; a Wikipédia só tem o campeão"}
TEXTO_TEMPORADA = {
    "1909/10": "tabela \"reported\" (RSSSF: \"unclear whether final match was played; total goal difference -9\")",
    "1912/13": "o King's Own Yorkshire Light Infantry foi transferido para Singapura em janeiro de 1913 (RSSSF)",
    "1915/16": "o vice não é conhecido (RSSSF: \"runners-up not known but Hong Kong West were relegated\")",
    "1918/19": "tabela \"reported\" (RSSSF: \"unclear whether remaining 3 matches RGA were played\"); o Manchester "
               "Regiment desistiu (RSSSF: \"withdrew\") e fica fora da tabela",
    "1923/24": "a RSSSF tem a tabela de 2 de maio (\"Table (May 2)\"), com os clubes entre 10 e 22 jogos; a Wikipédia só tem "
               "o campeão",
    "1924/25": "tabela \"reported\" (RSSSF: \"unclear whether final match was played; total goal difference -1\")",
    "1926/27": "a tabela é a da Wikipédia (a da RSSSF, \"published 14th April 1927\", vem sem as posições e com dois jogos "
               "por fazer, HKFC x Kowloon e HKFC x South China); o HMS Tamar desistiu depois de 9 jogos (\"results "
               "annulled\")",
    "1928/29": "tabela \"reported\" (RSSSF: \"unclear whether remaining 2 matches of Recreio were played; total goal "
               "difference +1\"); Somerset Light Infantry e Chinese AA empataram em pontos e o título foi decidido no "
               "desempate (1-1 na prorrogação e 2-1 no segundo jogo)",
    "1929/30": "Chinese AA e Royal Navy empataram em pontos; a RSSSF diz \"Chinese AA champions, presumably after a playoff "
               "against Royal Navy\" (o jogo não é conhecido)",
    "1933/34": "tabela \"reported\" (RSSSF: \"total goal difference -7\"); South Wales Borderers e St. Joseph's empataram em "
               "pontos e o título foi decidido no desempate (3-0, 04/05/1934)",
    "1934/35": "tabela \"reported\" (RSSSF: \"total goal difference -1\"); o último jogo, RGA x St. Joseph's, foi dado ao RGA "
               "porque o St. Joseph's se apresentou com menos jogadores, e a tabela não conta os gols dele",
    "1935/36": "a RSSSF dá os nomes curtos (\"Athletic\", \"Club\", \"Rifles\", \"Fusiliers\", \"RA (Lyemun)\"), ligados pela "
               "tabela da Wikipédia com os mesmos números; \"no guaranteed promotion or relegation between divisions\"",
    "1936/37": "tabela \"reported\" (RSSSF: \"total goal difference +20\")",
    "1937/38": "o campeão é o South China B, o segundo time do South China, que jogava a mesma 1ª divisão (decisão do "
               "Guilherme de 23/12/2026: clube à parte, como na RSSSF); a Wikipédia e o South China contam o título para o "
               "South China (41 títulos)",
    "1940/41": "a última temporada completa antes da ocupação japonesa (dezembro de 1941)",
    "1945/46": "a primeira temporada depois da guerra, a da reconstrução da federação; só o campeão e o vice são conhecidos",
    "1947/48": "um jogo não foi disputado (RSSSF: \"one match not played\"); a RSSSF tem só um resultado solto (Sing Tao 6-0 "
               "South China, sem a data)",
    "1958/59": "a RSSSF cita outra fonte com os gols um pouco diferentes em três clubes (Tung Wah 52-41, Kitchee 69-49, "
               "Caroline Hill 40-105)",
    "1963/64": "jogos da tabela de confrontos da RSSSF (sem a data); a RSSSF avisa que Kitchee x Kwong Wah e Caroline Hill x "
               "Kwong Wah também aparecem como 1-3, e não 0-3, mas isso não fecha a tabela",
    "1982/83": "a RSSSF só tem um resultado solto (rodada 18, Bulova 0-0 Sea Bee); o South China não caiu porque o Police "
               "recusou o acesso",
    "1983/84": "Bulova e Zindabad deixaram a liga depois da temporada (o limite de 3 estrangeiros), e ninguém caiu",
    "1987/88": "os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os "
               "empates; o número de cada um na observação da linha)",
    "1988/89": "os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os "
               "empates; o número de cada um na observação da linha)",
    "1989/90": "a RSSSF só tem um resultado solto (\"Known score\": Sea Bee 2-2 Eastern)",
    "1990/91": "a RSSSF só tem dois resultados soltos (\"Known Results\")",
    "1999/00": "grupo do título: o Happy Valley deixou o campo aos 87 minutos com 2-2 contra o Sun Hei (04/05/2000), e o "
               "jogo foi dado ao Sun Hei por 3-0 (RSSSF: \"awarded\"); o Happy Valley perdeu 3 pontos (\"3 points deducted\")",
    "2002/03": "o Fukien x Happy Valley (0-1 em campo) foi dado ao Fukien por 3-0 (o Happy Valley usou um jogador sem registro)",
    "2003/04": "Nancheng Real Estate x Buler Rangers foi abandonado aos 31 minutos com 0-1, por violência, e a derrota por 0-3 "
               "foi dada aos dois (\"awarded 0-3 loss to both\")",
    "2009/10": "o Tuen Mun Progoal foi desclassificado em novembro de 2009 e os jogos dele foram anulados (RSSSF: "
               "\"disqualified; all results annulled\"): fica fora da tabela e dos jogos",
    "2013/14": "o Tuen Mun e o Happy Valley foram excluídos em janeiro de 2014 e os jogos deles foram anulados (RSSSF: "
               "\"excluded; all results annulled\"): ficam fora da tabela e dos jogos; o \"Season Playoff\" das vagas da Ásia "
               "fica fora",
    "2014/15": "o \"Season Playoff\" das vagas da Ásia fica fora",
    "2019/20": "a liga parou em março de 2020 pela covid-19 e voltou em 19/09/2020; Wofoo Tai Po, HK Pegasus, Yuen Long e "
               "BC Rangers desistiram (Tai Po em 29/05, os outros em 30/04) e os jogos deles foram anulados (RSSSF: \"all "
               "their results were annulled\"): a tabela oficial tem 6 clubes e 10 jogos cada, e o Kitchee é o campeão",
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (1926/27, sem a tabela inteira na RSSSF); 2 pontos por
    vitória até 1986/87."""
    pv = 2 if tp < "1987/88" else 3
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
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": ob, "secao": "Final Table"}
               for k, (n, jg, pt, ob) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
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
    r["n"] = len(tab)
    pv = PONTOS_VITORIA.get(tp) or pontos_vitoria(tab)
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
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF else []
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
        for j in liga:   # o placar da matriz corrigido por outra fonte (explicacoes.WIKI_CORRIGE; HKG1-003)
            c = WIKI_CORRIGE.get((tp, j["mandante"], j["visitante"]))
            if c:
                j["obs"].append(f"corrigido: {c[2]}")
                j.update(gm=c[0], gv=c[1], corrigido=True)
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
            if all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            for casa_a in (jj[0], jj[1]):   # o jogo que fica com o `a` em casa
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                if placar(casa_a, a) == w_ab and placar(fora_a, b) == w_ba:
                    for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                        if jg["mandante"] != mand:
                            pm = placar(jg, mand)
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                            jg["obs"].append("mando pela matriz de resultados da Wikipédia (a lista da RSSSF não diz o mando)")
                            viradas += 1
                    break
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
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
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
        if j["data"] and (not x["data"] or abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3):
            continue   # jogo com data: só a caixa da mesma data (até 3 dias)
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


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # os nomes dos artigos da Wikipédia: "Hong Kong First Division League" até 2013/14 e "Hong Kong Premier League" de
    # 2014/15 em diante
    if tp >= "2014/15":
        return f"Hong Kong Premier League {tp}"
    return f"Hong Kong First Division League {tp}"


def rebaixamento(cf_l: list[dict]) -> None:
    """Revisão de 30/12/2026: os rebaixados que a página prova e os readmitidos (explicacoes.REBAIXADO e NAO_REBAIXADO)."""
    achou = set()
    for c in cf_l:
        t, cl = c["temporada"], c["clube"]
        for tab, sit in ((REBAIXADO, "rebaixado"), (NAO_REBAIXADO, "")):
            nota = tab.get(t, {}).get(cl)
            if nota and c["situacao"] != "campeao":
                c["situacao"] = sit
                c["observacao"] = "; ".join(x for x in (c.get("observacao") or "", nota) if x)
                achou.add((t, cl))
    falta = [(t, cl) for tab in (REBAIXADO, NAO_REBAIXADO) for t, d in tab.items() for cl in d if (t, cl) not in achou]
    if falta:
        raise SystemExit(f"rebaixamento: clube fora da classificação: {falta}")


def _chave_nome(nome: str) -> str:
    """O nome sem acento, caixa, apóstrofo e hífen (a junção de grafias do mesmo jogador)."""
    import unicodedata
    n = re.sub(r"['’‘`´ʻʼ]", "", nome.replace("ı", "i"))
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z]+", " ", n).split())


def _maiusculas(nome: str) -> bool:
    """O primeiro e o último nome com a maiúscula ("Mohammad Kassas", não "Mohammad kassas" nem "wAlid Al-Miri")."""
    p = [w for w in re.split(r"[\s.]+", nome.strip(" *}")) if w and w[0].isalpha()]
    return bool(p) and p[0][0].isupper() and p[-1][0].isupper() and not (len(p[0]) > 1 and p[0][1].isupper() and
                                                                           p[0][0].islower())


def grafias(jogos: list[dict], curtos: bool = False) -> tuple[int, int]:
    """Recado da revisão de 02/01/2027 (regra comum d): as grafias do mesmo autor no mesmo clube e temporada ficam com
    uma só, a mais usada: (1) as que só mudam por acento, caixa, espaço, apóstrofo ou hífen; (2) o nome curto, só o
    sobrenome, com o nome com inicial ou prenome, quando ele é o único com aquele sobrenome no clube e na temporada (a prova do
    nome curto; com dois ou mais, como "S.Kutsov" e "V.Kutsov", ficam separados), só com curtos (a kgz-1, KGZ1-006; nas
    outras ligas o nome curto só junta com prova). Fica a grafia sem sobra da página ("*", "}"), com a maiúscula no
    primeiro e no último nome e, entre essas, a mais usada. Devolve (pares, curtos)."""
    por = defaultdict(Counter)
    for j in jogos:
        for g in j.get("gols") or []:
            if g.get("jogador"):
                por[g["clube"]][g["jogador"]] += 1
    troca, n1, n2 = {}, 0, 0
    for c, cont in por.items():
        grupos = defaultdict(list)
        for nm in cont:
            grupos[_chave_nome(nm).replace(" ", "")].append(nm)   # (o espaço também: "P J Jose" = "PJ Jose")
        final = {}
        for k, nms in grupos.items():
            alvo = max(nms, key=lambda x: (not re.search(r"[*{}\[\]´`]", x), _maiusculas(x), cont[x], len(x), x))
            for nm in nms:
                if nm != alvo:
                    troca[(c, nm)] = alvo
                    n1 += 1
            final[k] = sum(cont[x] for x in nms), alvo
        longos = defaultdict(list)   # sobrenome -> os nomes com mais de uma parte
        for k, (_, alvo) in final.items():
            partes = _chave_nome(alvo).split()
            if len(partes) > 1:
                longos[partes[-1]].append(alvo)
        for k, (_, alvo) in final.items():
            t = _chave_nome(alvo).split()
            if curtos and len(t) == 1 and len(longos.get(t[0], [])) == 1:
                for nm in grupos[k]:
                    troca[(c, nm)] = longos[t[0]][0]
                n2 += 1
    for j in jogos:
        for g in j.get("gols") or []:
            novo = troca.get((g["clube"], g.get("jogador")))
            if novo:
                g["jogador"] = novo
    return n1, n2


def tm_datas(tp: str, r: dict) -> None:
    """A data e a rodada do transfermarkt nos jogos sem data (explicacoes.TM_DATAS; HKG1-004): casa pelo par (um jogo
    por par e mando); a ordem dos jogos e os ids não mudam ("data_ordem" e "rodada_ordem" ficam vazias)."""
    if tp not in TM_DATAS:
        return
    sid, nomes = TM_DATAS[tp]
    tm = json.loads((DADOS / "transfermarkt" / f"{sid}.json").read_text(encoding="utf-8"))
    nm = lambda n: nomes.get(n) or clube(n, tp)
    por_par = defaultdict(list)
    for t in tm:
        por_par[(nm(t["m"]), nm(t["v"]))].append(t)
    n = 0
    for j in r["jogos"]:
        ts = por_par.get((j["mandante"], j["visitante"]), [])
        if j["data"] or len(ts) != 1 or not ts[0]["data"]:
            continue
        t = ts[0]
        j.update(data_ordem=None, rodada_ordem=j.get("rodada"), data=t["data"], rodada=t["rodada"])
        j["obs"].append(f"data e rodada do transfermarkt (gesamtspielplan, saison_id {sid})" +
                        (f"; o transfermarkt dá {t['gm']}-{t['gv']}" if (t["gm"], t["gv"]) != (j["gm"], j["gv"]) else ""))
        n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) com a data e a rodada do transfermarkt (a matriz da Wikipédia não tem a data)")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] < "1945/46":
            r["obs"].insert(0, NOTA_ANTES_DA_GUERRA)
        if r["tp"] in LISTA_WIKI:
            r["obs"].append(LISTA_WIKI[r["tp"]])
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
        tm_datas(tp, r)
        n_ast = 0
        for j in r["jogos"]:   # RC5-667: o "*" do começo do nome (o marcador de lista das caixas de jogo da Wikipédia)
            for g in j.get("gols") or []:
                if (g.get("jogador") or "").startswith("*"):
                    g["jogador"] = g["jogador"].lstrip("*").strip()
                    n_ast += 1
        n1, n2 = grafias(r["jogos"])
        for j in r["jogos"]:   # RC5-667: as grafias a uma letra do mesmo jogador (explicacoes.GRAFIA_UMA_LETRA)
            for g in j.get("gols") or []:
                g["jogador"] = GRAFIA_UMA_LETRA.get((tp, g["clube"], g.get("jogador")), g.get("jogador"))
        n_d1 = sum(1 for (t, _, _) in GRAFIA_UMA_LETRA if t == tp)
        if n1 or n2 or n_d1:
            r["obs"].append("autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): " + "; ".join(
                t for t in (f"{n1} que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)" if n1 else "",
                            f"{n2} com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube" if n2
                            else "", f"{n_d1} a uma letra, a letra trocada (fica a mais usada)" if n_d1 else "") if t))
        if n_ast:
            r["obs"].append(f"autores: {n_ast} gols com o \"*\" do começo do nome tirado (o marcador de lista das caixas de "
                            "jogo da Wikipédia)")
        ed_l[-1]["observacao"] = "; ".join(r["obs"])   # (com as notas do transfermarkt e das grafias)
        # (a data e a rodada de antes, quando vieram de outra fonte depois: "data_ordem", "rodada_ordem"; os ids não mudam)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], (j["data_ordem"] if "data_ordem" in j
                                                  else j["data"]) or "9999",
                                                  (j["rodada_ordem"] if "rodada_ordem" in j else j.get("rodada")) or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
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
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        # (e só com a 2ª fonte que confere, D-75: explicacoes.ARTILHEIRO_CONFERE; ou pelas listas, ARTILHEIRO)
        if gols_ed and autores_ed >= 0.95 * gols_ed and tp in ARTILHEIRO_CONFERE:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); "
                                              + ARTILHEIRO_CONFERE[tp]})
        for jog, clu, n_a, fonte_a in ARTILHEIRO.get(tp, []):
            ar_l.append({"temporada": tp, "jogador": jog, "clube": clu, "gols": n_a, "fonte": fonte_a})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = e["rotulo"] if any(x["temporada"] == e["rotulo"] for x in lista()) else None   # o rótulo é a temporada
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
        "slug": "hkg-1", "nome": "Campeonato Honconguês", "nome_curto": "Honconguês", "tipo": "liga", "nivel": 1,
        "pais": "HKG", "pais_nome": "Hong Kong", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Honconguês",
        "menu_painel": "Hong Kong · 1ª divisão", "do_painel": "do Campeonato Honconguês", "o_painel": "o Campeonato Honconguês",
        "observacao": "liga desde 1908/09 (Hong Kong First Division League até 2013/14; Hong Kong Premier League de "
                      "2014/15 em diante); de 1942 a 1945 não houve campeonato (a guerra); antes de 1995/96 só as tabelas "
                      "(e o campeão nos anos sem tabela); a federação só reconhece os títulos desde 1945 (RSSSF), mas os "
                      "de antes da guerra entram, como na Wikipédia e no South China"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "HKG", "nome": "Hong Kong", "confederacao": "AFC"},
                                                            {"codigo": "CHN", "nome": "China", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    rebaixamento(cf_l)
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
