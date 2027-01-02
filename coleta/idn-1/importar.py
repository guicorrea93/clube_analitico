"""Monta o pacote do Campeonato Indonésio (idn-1) em data/coleta/idn-1/pacote/. Cópia adaptada do coleta/vie-1/importar.py.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1979/80 a 2025/26, as 43 da lista de campeões da
  RSSSF, indochamp.html): a Galatama (13, 1979/80 a 1993/94), a Liga Indonesia (13, 1994/95 a 2007), a ISL (7, 2008/09
  a 2015), o Torabika Soccer Championship de 2016 (edição não oficial, `oficial` = "não", sem contar título, como a D-53
  B do Japão) e a Liga 1/Super League (9, 2017 a 2025/26). 2011/12: vale a ISL (Sriwijaya), a LPI (Semen Padang) fica na
  observação. Sem campeão: 1997/98 (interrompida), 2015 (abandonada) e 2020 (anulada), com a tabela da parada. Fora: a
  Perserikatan amadora (1951-1994), a LPI, a Piala Liga, as copas, as repescagens e 2026/27 (em andamento). Campeão e
  vice: a lista da RSSSF (campeoes.py). A temporada é a da lista ("1979/80", "1980/82", "2007").
- Temporadas de tabela única (edicoes.TRECHO): os jogos da RSSSF (as datas e, na Galatama 1990/92, os autores); o ogol
  confere (2008/09, 2009/10 e de 2017 em diante); 2010/11 e 2011/12 sem jogos na RSSSF nem no ogol: os da matriz de
  resultados da Wikipédia, com a data do site da PT Liga Indonesia (site_liga.py, cópias do Internet Archive; em 2011/12
  a mesma do transfermarkt, com a rodada) e, em 2010/11, os 15 jogos que faltam na matriz em inglês pelo site (o placar
  conferido com a matriz em indonésio; pelo_site, 26/12/2026); 1980/82 só com os 34 jogos do Cahaya Kita (a RSSSF não tem os outros); a Galatama
  de 1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990 e 1992/93 só com a tabela final.
- Temporadas em fases (parte2.FASES): 1983/84, 1993/94, 1994/95 a 2002, 2005 a 2007, 2014 e 2023/24, pela RSSSF.
- Classificação: a tabela final da RSSSF, com o campeão em cima (nas em fases: parte2.classificacao).
- D-228 (25/12/2026, data com intervalo na página): procurada em 26/12/2026 nas páginas da RSSSF da liga (os trechos de
  edicoes.TRECHO e de parte2.FASES): nenhum jogo sob cabeçalho de vários dias (o único, "Playoffs [Mar 16-Apr 9]" de
  1998/99, é o título da fase, e cada jogo tem a sua data logo abaixo); o site da liga e o transfermarkt dão um dia só.
- Regras comuns (30/12/2026; D-295 em 02/01/2027, RC5-597: sem isento, a campanha toda): a ordem da classificação nas
  temporadas em fases (parte2.py, D-263, D-268, D-247, D-295); D-259
  (explicacoes.SUSPENSO: o jogo suspenso e completado depois é um jogo só, com o placar final, a data do início e
  "suspenso em ... e completado em ..."; 22 jogos de 1979/80 a 2022/23; a ordem e o id pela data de antes); D-246 (o dia
  com "?" no cabeçalho de data): nenhum caso nos trechos da liga; D-258: nenhum caso.
- 2º parecer da revisão (30/12/2026, docs/revisao/idn-1.md): os rebaixados que a tabela não marca (a repescagem, a nota
  fora da tabela; explicacoes.REBAIXADOS) e os anulados (2004; NAO_REBAIXADO), com a nota da prova (D-290: 2007, os 18 fora
  da ISL nova; D-319, 02/01/2027: o PSIS e o PKT, fora da ISL pela tabela e nela pelas vagas do Persiter e do Persmin,
  ficam com a marca); placares, pênaltis e datas da RSSSF corrigidos com prova e o jogo que faltava em 2002 (RSSSF_CORRIGE; a
  data corrigida não muda a ordem nem o id, e o jogo novo vai para o fim da temporada); as grafias do mesmo jogador
  (NOME_JOGADOR) e os artilheiros que a Wikipédia en e o transfermarkt dão iguais (ARTILHEIRO_FONTE_NOVA, D-75; na
  Galatama, 02/01/2027, a Wikipédia en e o Arsip, com a Wikipédia id onde bate, D-312).
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Recado 3 da revisão (02/01/2027): grafias do mesmo jogador juntas (juntar_grafias, D-313, RC5-644; o caractere de
  controle de "Hilton Mauro Moreira" sai); artilheiro pela D-324 (RC5-646, RC5-647: a 2ª fonte de cada lista da RSSSF em
  explicacoes.ARTILHEIRO_RSSSF_2A; a Galatama pelo Arsip, com a Wikipédia id ou o bola.com; 1997/98 sai,
  ARTILHEIRO_SAI); a conta da ordem na linha dos semifinalistas (parte2, RC5-645); datas de clube com dois jogos no dia
  (explicacoes.DATA_MESMO_DIA, RC5-648).

Uso: python coleta/idn-1/importar.py [temporada ...]   (ex.: 2003 2011/12)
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
import parte2  # noqa: E402
from campeoes import NAO_OFICIAL, lista  # noqa: E402
from clubes_idn import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_FONTE_NOVA, ARTILHEIRO_RSSSF, ARTILHEIRO_RSSSF_2A, ARTILHEIRO_SAI,
                         ARTILHEIRO_SOMA_2A, AWD, AWD_SEM_GOLS, DATA_MESMO_DIA, JOGO_CORRIGE, NAO_REBAIXADO,  # noqa: E402
                         NOME_JOGADOR, REBAIXADOS, SUSPENSO, TABELA_RSSSF, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "idn-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver (1986/87: o empate fora valia 2 pontos, um a mais que o de casa)
PONTOS_VITORIA: dict[str, int] = {"1986/87": 3}
# as temporadas em fases (parte2.py)
PARTE_2 = set(parte2.FASES)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
SO_PONTOS: dict = {}
PARTICIPANTES: dict = {}
TABELA_WIKI: set = set()
SEM_JOGOS_RSSSF: set = set()
# a data dos jogos pelo site da PT Liga Indonesia (pelo_site; pendências de fonte, 26/12/2026)
SITE_LIGA = {"2010/11", "2011/12"}
TEXTO_TEMPORADA = {
    "1979/80": "primeira edição da Galatama, a liga semiprofissional de clubes (a Perserikatan, das seleções das cidades, "
               "corria em paralelo até 1994); o BBSA Tama desistiu depois do primeiro turno (fica na tabela com os 13 "
               "jogos, sem posição)",
    "1980/82": "de 11/10/1980 a 13/03/1982; a RSSSF só tem os jogos do Cahaya Kita (fonte: o jornal Pikiran Rakyat)",
    "1983/84": "dois grupos regionais de 9 (Wilayah Barat e Timur), dois grupos de 4 no \"8 Besar\", semifinais, 3º lugar "
               "e final; a RSSSF só tem os jogos do mata-mata",
    "1984": "o Yanita Utama foi dissolvido depois da temporada e substituído pelo Krama Yudha Tiga Berlian",
    "1985": "o Krama Yudha Tiga Berlian entrou no lugar do Yanita Utama, dissolvido",
    "1986/87": "o empate fora valia 2 pontos e o de casa 1 (RSSSF: \"away draws yielded 2 points, home draws 1 point\"): os "
               "pontos a mais de cada clube são os empates fora (entre parênteses na tabela da RSSSF); a RSSSF observa que "
               "os números do Tunas Inti e do NIAC Mitra somam 17 jogos",
    "1990": "de 7 de janeiro a 4 de agosto de 1990",
    "1990/92": "de 11/11/1990 a fevereiro de 1992; o Krama Yudha Tiga Berlian foi suspenso por três anos em 27/06/1991 e "
               "dissolvido em 08/07/1991, depois de 19 jogos (fica na tabela com eles)",
    "1993/94": "a última Galatama: dois grupos regionais (vitória valia 2 pontos), a fase final em turno único com os dois "
               "primeiros de cada (vitória valia 3) e a final",
    "1994/95": "primeira Liga Indonesia (a Galatama e a Perserikatan juntas): dois grupos regionais de 17, o \"8 Besar\" em "
               "dois grupos de 4, semifinais e final",
    "1995/96": "dois grupos regionais, o \"Final 12\" em três grupos de 4, semifinais e final",
    "1996/97": "três grupos regionais, o \"Final 12\" em três grupos de 4 (os campeões e o melhor 2º nas semifinais), "
               "semifinais e final",
    "1997/98": "o Bandung Raya não jogou (problemas financeiros)",
    "1998/99": "PSB, Arseto, Mitra Surabaya e Bandung Raya desistiram antes do começo; cinco grupos na primeira fase, dois "
               "grupos de 5 na segunda, semifinais e final; a repescagem do rebaixamento fica de fora (o Persita e o Persikabo "
               "perderam e caíram; o Persiba caiu direto)",
    "2001": "o Putra Samarinda desistiu depois de 22 jogos e os resultados do segundo turno dele foram anulados (fica na "
            "tabela com os 13 jogos do primeiro turno); o Gelora Dewata mudou de Denpasar para Sidoarjo depois de 5 "
            "rodadas (Gelora Delta Putra, depois Deltras); o Persema jogou o segundo turno como Malang United",
    "2007": "de fevereiro de 2007 a fevereiro de 2008 (a Wikipédia chama de 2007-08); as semifinais e a final foram adiadas "
            "pela morte do ex-presidente Soeharto, e a final foi jogada de portões fechados em Soreang; a temporada de "
            "transição para a Indonesia Super League (2008/09): os 9 primeiros de cada grupo iam para ela, e os 18 que "
            "ficaram fora (os 16 de baixo e o Persiter e o Persmin, que desistiram ou foram excluídos; entraram o PSIS e o "
            "PKT) contam como rebaixados (D-290), porque a Divisi Utama passou a ser a 2ª divisão",
    "2004": "o PSPS, o Pelita Jaya e o Deltras caíram no campo, mas a PSSI anulou o rebaixamento em 30/01/2005 e ampliou a "
            "liga para 28 clubes em 2005: ficam sem a marca de rebaixado (D-290)",
    "2010/11": "o PSM, o Persema e o Persibo saíram da liga antes do começo e foram para a Liga Primer Indonesia (RSSSF "
               "indo2011: \"three clubs ... withdrew from the league and entered the Liga Primer Indonesia instead\"; a "
               "Wikipédia id dá os três com 0 jogos); o Bontang perdeu a repescagem para o Persidafon e caiu",
    "2011/12": "dualismo de 2011 a 2013: a ISL (esta, a que a RSSSF conta como 1ª divisão, com o Sriwijaya campeão) correu "
               "ao lado da LPI (Liga Prima Indonesia, reconhecida pela PSSI na época), que teve o Semen Padang como campeão e "
               "o Persebaya 1927 como vice; a LPI fica fora do pacote",
    "2013": "dualismo: a LPI de 2013, reconhecida pela PSSI, não terminou; vale a ISL (RSSSF)",
    "2016": "Torabika Soccer Championship, organizado no lugar da liga enquanto a Indonésia estava suspensa pela FIFA",
    "2020": "anulada pela PSSI em janeiro de 2021, depois de 3 rodadas (o ogol lista os outros jogos como \"ANU\", que não "
            "entram)",
    "2023/24": "fase regular em turno e returno e a \"Championship Series\" com os 4 primeiros (semifinais e 3º lugar em "
               "ida e volta, final em ida e volta)",
    "2025/26": "a Liga 1 passou a se chamar Super League",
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997 e 1998: TABELA_WIKI)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"],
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
                "gc": None, "pontos": pt, "obs": "", "secao": "Final Table"} for k, (n, jg, pt) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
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
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos é a do clube com os jogos anulados: 1999/00, o Vĩnh Long)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (de 2018/19 a 2024/25 ela fecha a tabela final sem erro e o ogol não); o ogol
    # fica para conferir e para 2025/26 (a RSSSF ainda sem os jogos)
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
    elif F.wiki_resultados(tp):   # 1979/80, 1989/90, 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    if tp in SITE_LIGA and r["fonte_jogos"] == "Wikipédia":
        pelo_site(tp, liga, r, tab, pv)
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
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    # (sem a linha de 0 jogos do clube com os jogos anulados: 1999/00)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1986/87, 1992/93: três e quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, 1974/75 e 1975/76, ou os dois virados, 1981/82):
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
            # (os dois jogos com o mesmo mandante não estão certos, mesmo com os placares batendo: 1979/80)
            if len(set(atual)) == 2 and all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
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
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia (2014): fica a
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
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data, 2024/25): fica a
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (1972, 1977, 1996/97)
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
    if r["fonte_tabela"] == "RSSSF":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def pelo_site(tp: str, liga: list[dict], r: dict, tab: list[dict], pv: int | None) -> None:
    """2010/11 e 2011/12 (SITE_LIGA): os jogos da matriz da Wikipédia ganham a data do site da PT Liga Indonesia
    (F.site_liga; em 2011/12 a mesma do transfermarkt nos 306 jogos, que dá também a rodada); os jogos que a matriz em
    inglês não tem entram pelo site, se a matriz em indonésio dá o mesmo placar (2010/11: 15); onde o site e a matriz
    dão placares diferentes, fica o que fecha a tabela da RSSSF. A ordem dos jogos que já existiam fica a da matriz
    (`_ordem`, para os ids não mudarem); os novos vão para o fim, na ordem do site."""
    site, tm, wid = F.site_liga(tp), F.tm_calendario(tp), F.wiki_resultados_id(tp)
    if not site:
        return
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}

    def erros() -> int:
        calc = tabela(liga, pv)
        return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                   for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))

    igual_tm = 0
    for k, j in enumerate(liga, 1):
        j["_ordem"] = k
        x = site.get((j["mandante"], j["visitante"]))
        if not x:
            continue
        t = tm.get((j["mandante"], j["visitante"]))
        j["data"], j["fonte"] = x["data"], "Wikipédia + site da liga (data)"
        j["obs"] = [o for o in j["obs"] if not o.startswith("da matriz de resultados da Wikipédia")]
        nota = "da matriz de resultados da Wikipédia; a data do site da PT Liga Indonesia (jogo nº " + str(x["np"]) + ")"
        if t and t["data"] == x["data"]:
            nota += ", a mesma do transfermarkt (com a rodada)"
            j["rodada"] = t["rodada"]
            igual_tm += 1
        j["obs"].insert(0, nota)
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and tab0 and pv:
            antes, base = (j["gm"], j["gv"]), erros()
            j["gm"], j["gv"] = x["gm"], x["gv"]
            outros = [f"a matriz da Wikipédia dá {antes[0]}-{antes[1]}"] + \
                ([f"o transfermarkt {t['gm']}-{t['gv']}"] if t else [])
            if erros() < base:
                j["obs"].append(f"placar do site da PT Liga Indonesia ({x['gm']}-{x['gv']}), que fecha a tabela da RSSSF ("
                                + ", ".join(outros) + ")")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar do site da PT Liga Indonesia "
                                f"({x['gm']}-{x['gv']}; {', '.join(outros)}), que fecha a tabela da RSSSF")
            else:
                j["gm"], j["gv"] = antes
                j["obs"].append(f"o site da PT Liga Indonesia dá {x['gm']}-{x['gv']}")
    tem = {(j["mandante"], j["visitante"]) for j in liga}
    novos = 0
    for (m, v), x in sorted(site.items(), key=lambda it: it[1]["np"]):
        if (m, v) in tem:
            continue
        if wid.get((m, v)) != (x["gm"], x["gv"]):
            r["difs"].append(f"site da liga, {m} {x['gm']}-{x['gv']} {v} ({x['data']}): a matriz em indonésio dá "
                             f"{wid.get((m, v))}; não entra")
            continue
        novos += 1
        liga.append(F._novo(m, v, x["gm"], x["gv"], x["data"], "site da liga", f"liga-indonesia.co.id:{tp}:{x['np']}",
                            _ordem=len(liga) + 1,
                            obs=[f"a matriz da Wikipédia em inglês não tem o jogo: do site da PT Liga Indonesia (jogo nº "
                                 f"{x['np']}), o mesmo placar da matriz da Wikipédia em indonésio"]))
    for j in liga:   # decidido fora de campo (explicacoes.AWD)
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and (d["gm"], d["gv"]) == (j["gm"], j["gv"]):
            j.update(awd=True, campo=d.get("campo"))
            j["obs"].append(d["motivo"])
    r["obs"] = [o for o in r["obs"] if not o.startswith("jogos da matriz de resultados da Wikipédia")]
    r["fonte_jogos"] = "Wikipédia + site da liga"
    r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), com a data do site da "
                    "PT Liga Indonesia (liga-indonesia.co.id, cópia do Internet Archive)" +
                    (f", a mesma do transfermarkt em {igual_tm} jogos" if igual_tm else "") +
                    (f"; {novos} jogo(s) que a matriz em inglês não tem, pelo site (o placar confere com a matriz da "
                     "Wikipédia em indonésio)" if novos else ""))


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    for g in gols:   # a grafia do mesmo jogador (explicacoes.NOME_JOGADOR: nome e clube do gol)
        g["jogador"] = NOME_JOGADOR.get((g["jogador"], g["clube"]), g["jogador"])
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
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]] = "co-campeão (título dividido; D-07)"
    ordem = list(tab)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = (bool(re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota))
                or x["clube"] in REBAIXADOS.get(tp, {})) and x["clube"] not in NAO_REBAIXADO.get(tp, {})
        nota_reb = REBAIXADOS.get(tp, {}).get(x["clube"]) or NAO_REBAIXADO.get(tp, {}).get(x["clube"])
        if nota_reb:   # 2º parecer da revisão (30/12/2026): a repescagem, a nota fora da tabela, D-290
            obs_linha[x["clube"]] = "; ".join(y for y in (obs_linha.get(x["clube"], ""), nota_reb) if y)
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
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return "pontos corridos (só os dois primeiros, com os jogos e os pontos)"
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
    # os nomes da RSSSF e da Wikipédia: Galatama (Liga Sepakbola Utama, 1979/80 a 1993/94), Liga Indonesia (Divisi Utama,
    # 1994/95 a 2007), Liga Super Indonesia/Indonesia Super League (2008/09 a 2015), Torabika Soccer Championship (2016),
    # Liga 1 (2017 a 2024/25) e Super League (2025/26)
    a = int(tp[:4])
    nome = "Galatama (Liga Sepakbola Utama)" if a < 1994 else "Liga Indonesia (Divisi Utama)" if a < 2008 else         "Indonesia Super League" if a < 2016 else "Torabika Soccer Championship A" if a == 2016 else         "Super League" if tp >= "2025/26" else "Liga 1"
    return f"{nome} {tp}"


def _chave_grafia(nome: str) -> str:
    """A chave da grafia: sem acento, apóstrofo, hífen, espaço e ponto, em minúsculas (como no jor-1; "Đại Ninh" =
    "Ðại Ninh", com a letra Ð islandesa)."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'`´\-.]", "", s)


def juntar_grafias(res: list[dict]) -> None:
    """D-313 (02/01/2027; RC5-644, o modelo do jor-1/importar.py): tira os caracteres de controle do nome ("Hilton
    \x93Mauro Moreira") e junta as grafias do mesmo jogador (a mesma _chave_grafia) no mesmo clube, na mesma temporada e
    nas temporadas seguidas da lista em que ele marcou pelo clube (uma cadeia); a que fica é a mais usada no clube (no
    empate, a mais usada na cadeia, depois a ordem alfabética). Temporadas não seguidas ficam separadas (D-313)."""
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"] and re.search(r"[\x00-\x1f\x7f-\x9f]", g["jogador"]):
                    g["jogador"] = re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f-\x9f]", "", g["jogador"])).strip()
                    r["obs"].append(f"o nome \"{g['jogador']}\" vinha com um caractere de controle da página (tirado)")
    pos = {r["tp"]: i for i, r in enumerate(res)}
    uso = defaultdict(lambda: defaultdict(Counter))   # (clube, chave) -> temporada -> grafia -> gols
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"]:
                    uso[(g["clube"], _chave_grafia(g["jogador"]))][r["tp"]][g["jogador"]] += 1
    troca_: dict[tuple, str] = {}   # (temporada, clube, grafia) -> a grafia que fica
    for (cl, _), por in uso.items():
        if len({n for c in por.values() for n in c}) < 2:
            continue
        no_clube = sum(por.values(), Counter())
        tps = sorted(por, key=pos.get)
        cadeias = [[tps[0]]]
        for t in tps[1:]:
            if pos[t] == pos[cadeias[-1][-1]] + 1:
                cadeias[-1].append(t)
            else:
                cadeias.append([t])
        for cad in cadeias:
            cnt = sum((por[t] for t in cad), Counter())
            if len(cnt) < 2:
                continue
            fica = min(cnt, key=lambda n: (-no_clube[n], -cnt[n], n))
            for t in cad:
                for n in por[t]:
                    if n != fica:
                        troca_[(t, cl, n)] = fica
    for r in res:
        n = 0
        for j in r["jogos"]:
            for g in j["gols"]:
                novo = troca_.get((r["tp"], g["clube"], g["jogador"]))
                if novo:
                    g["jogador"] = novo
                    n += 1
        if n:
            ex = sorted({f"{a} -> {b}" for (t, _, a), b in troca_.items() if t == r["tp"]})
            r["obs"].append(f"{n} gol(s) com a grafia do jogador unificada no clube (D-313: {'; '.join(ex)})")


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
        if r["of"].get("sem_campeao") and not any(o.startswith("sem campeão") for o in r["obs"]):
            r["obs"].append("sem campeão: " + r["of"]["sem_campeao"] + "; a classificação é a tabela no momento da parada")
        if r["of"].get("oficial") == "não":
            r["obs"].insert(0, "edição não oficial: " + NAO_OFICIAL[r["tp"]])
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
    juntar_grafias(res)   # D-313 (RC5-644)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    n_susp = 0   # D-259: os jogos de explicacoes.SUSPENSO achados
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        if tp in ARTILHEIRO_SAI:
            r["obs"].append(ARTILHEIRO_SAI[tp])
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"]), "oficial": of.get("oficial") or ""})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # (_ordem: 2010/11 e 2011/12, a ordem da matriz da Wikipédia, para os ids não mudarem com as datas do site)
        # (data_ordem e _fim: explicacoes.RSSSF_CORRIGE; a data corrigida não muda a ordem, e o jogo que faltava vai para o
        # fim da temporada, para os ids não mudarem)
        jogos = sorted(r["jogos"], key=lambda j: (j.get("_fim", 0), ordem_fase[j["fase"]], j["grupo"], j.get("_ordem", 0),
                                                  j.get("data_ordem") or j["data"] or "", j.get("rodada") or 0))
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
                if not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            data = j["data"]
            susp = SUSPENSO.get((tp, j["mandante"], j["visitante"], j["data"]))
            if susp:   # D-259: a data do início (a ordem e o id ficam pela data de antes)
                data = susp[0]
                br = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
                obs = [o.replace(f"; data da RSSSF (o ogol dá {susp[0]})", "") for o in obs
                       if o != f"data da RSSSF (o ogol dá {susp[0]})"]   # o ogol dá o dia do início
                obs.append(f"suspenso em {br(susp[0])} e completado " +
                           (f"em {br(susp[1])}" if susp[1] else "depois (a página não dá o dia)"))
                n_susp += 1
            # RC5-648 (D-245, D-246): o clube com dois jogos no dia pela data da página (a ordem e o id pela data de antes)
            md = DATA_MESMO_DIA.get((tp, j["mandante"], j["visitante"], j["data"]))
            if md:
                data = md[0]
                obs.append(md[1])
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": data,
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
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
        if tp in ARTILHEIRO_RSSSF:   # o artilheiro que a RSSSF publica (o de todas as fases), no lugar da soma
            fonte_art, linhas_art = ARTILHEIRO_RSSSF[tp]
            for jogador, clube_art, n_art in linhas_art:   # D-324: com a 2ª fonte (ARTILHEIRO_RSSSF_2A)
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_art, "gols": n_art,
                             "fonte": f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {fonte_art}) e {ARTILHEIRO_RSSSF_2A[tp]}"})
        elif tp in ARTILHEIRO_FONTE_NOVA:   # D-75: a Wikipédia en e o transfermarkt (2º parecer da revisão, IDN1-017)
            fonte_art, linhas_art = ARTILHEIRO_FONTE_NOVA[tp]
            for jogador, clube_art, n_art in linhas_art:
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_art, "gols": n_art, "fonte": fonte_art})
        elif gols_ed and autores_ed >= 0.95 * gols_ed and tp in ARTILHEIRO_SOMA_2A:
            # D-324 (02/01/2027): a soma sozinha não basta; só com uma lista de outra página (nenhuma temporada hoje)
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
                                              f"{ARTILHEIRO_SOMA_2A[tp]} (D-324)"})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        rot = {v: k for k, v in F.OGOL_ROTULO.items()}.get(e["rotulo"], e["rotulo"])
        tp = rot if any(x["temporada"] == rot for x in oficiais) else None   # o rótulo é a temporada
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
        "slug": "idn-1", "nome": "Campeonato Indonésio", "nome_curto": "Indonésio", "tipo": "liga", "nivel": 1,
        "pais": "IDN", "pais_nome": "Indonésia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Indonésio",
        "menu_painel": "Indonésia · 1ª divisão", "do_painel": "do Campeonato Indonésio", "o_painel": "o Campeonato Indonésio",
        "observacao": "a liga nacional de clubes desde 1979/80: a Galatama (semiprofissional, 1979/80 a 1993/94), a Liga "
                      "Indonesia (1994/95 a 2007), a Indonesia Super League (2008/09 a 2015), o Torabika Soccer "
                      "Championship de 2016 (não oficial) e a Liga 1/Super League (2017 em diante); a Perserikatan amadora "
                      "(1951-1994), a LPI de 2011 (fora da PSSI) e a IPL de 2011/12 e 2013 (a liga da PSSI no "
                      "dualismo; vale a ISL, como na RSSSF) não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "IDN", "nome": "Indonésia", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    if not so and n_susp != len(SUSPENSO):
        print(f"AVISO: D-259, {n_susp} dos {len(SUSPENSO)} jogos de explicacoes.SUSPENSO achados")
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
