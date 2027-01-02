"""Monta o pacote do Campeonato Singapuriano (sgp-1) em data/coleta/sgp-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975 a 2025/26, as 51 da contagem "since 1975"
  da lista de campeões da RSSSF: a National Football League Division One de 1975 a 1987, a FAS Premier League de 1988 a
  1995 e a S.League/Singapore Premier League de 1996 a 2025/26; fora a liga da FAS antes de 1975, as copas, as divisões
  de baixo e a 2026/27, em andamento). Campeão: a lista da RSSSF (campeoes.py), com o Geylang International em 1995
  (explicacoes.CAMPEAO); vice: a tabela, ou a Wikipédia nos anos sem a tabela (explicacoes.VICE). A temporada é a da
  lista ("2003", "2024/25").
- Por período: 1975, 1977, 1978, 1980, 1981 e 1990 só com o campeão (e o vice, quando há); 1979, 1982 a 1986,
  1989, 1991, 1992 e 1994 com a tabela final da RSSSF (1994 com os 18 jogos do Perth Kangaroos); 1976, 1993 e 1995 com
  a tabela do fórum GIFFA (1988 desde 30/12/2026, D-286) e 1987 com a da primeira fase (extras.giffa_tabela, 26/12/2026); 1996 em duas séries e final
  e 2013 e 2014 com a segunda fase de pontos acumulados (parte2.py); 1997 a 2025/26 em pontos corridos, com todos os
  jogos.
- Pendências de fonte de 26/12/2026 (extras.py): os autores dos gols e o público pelas páginas de rodada do
  transfermarkt (tm_rodadas.py), só nos jogos sem autores e com os gols somando o placar; as datas de 2011 conferidas
  com o transfermarkt; 2005, o Home United x Balestier Khalsa 3-3 (explicacoes.PLACAR_CORRIGE).
- D-228 (25/12/2026): sem caso. Os cabeçalhos de vários dias das páginas da RSSSF ("[Jun 28,29]", "Quarterfinals
  [Aug 14-20]") são todos de copas, fora do pacote; a liga tem um dia por cabeçalho.
- Regras comuns (30/12/2026), sem mudança: a ordem (D-263) já segue a regra em 2013 e 2014 (o grupo do título acima do
  do rebaixamento, cada um pela tabela final da página, D-74); 1996 fica com a soma das duas séries do 3º em diante (as
  duas séries são como um Apertura e um Clausura que todos jogam, D-32; só pela segunda série, a última que todos
  jogaram, o 3º passaria de Balestier Khalsa a Tanjong Pagar United; respondida 02/01/2027, D-295: sem isento, a
  campanha toda, fica o Balestier Khalsa); D-246 e D-258: nenhum caso
  na liga; D-259: nenhum caso (os "abd" da liga são de jogos jogados de novo: 2007, 2008, 2018 e 2021).
- D-313 (02/01/2027, RC5-594): as grafias do mesmo jogador nos gols (ponto, hífen, espaço, maiúscula, acento) viram uma
  só no mesmo clube e temporada e, entre temporadas, no mesmo clube em temporadas seguidas (grafias_jogadores; fica a
  mais usada).
- 2º parecer da revisão (30/12/2026; docs/revisao/sgp-1.md): os rebaixados com prova que a tabela não marca
  (explicacoes.REBAIXADOS: 1976, 1979, 1985, 1988 e o perdedor da repescagem de 1991) e o rebaixamento anulado de 1999
  (NAO_REBAIXADO); os vices de 1987, 1988 e 1990 (D-286, explicacoes.VICE) e a tabela de 1988 do GIFFA; 5 datas da
  RSSSF pelo transfermarkt e pelo ogol (DATA_CORRIGE) e a de 2005 (CONSERTA_TEXTO); a nota do artilheiro de 2002 e 2003
  (ARTILHEIRO_NOTA). 1992 e 1994 ficam sem rebaixado (D-266: sem prova de quem caiu).
- Jogos: da RSSSF (as rodadas, com a data, de 1996 em diante; fontes.rsssf_jogos); o ogol confere (de 2008 em diante);
  2011 (a RSSSF só tem a tabela): os jogos do ogol, conferidos com a tabela da RSSSF.
- Classificação: a tabela final da RSSSF (ou a do GIFFA), com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- D-324 (02/01/2027, RC5-647): o artilheiro da soma só com a 2ª fonte, a tabela "Top scorers" da Wikipédia en
  (explicacoes.ARTILHEIRO_LISTA, conferida no texto por artilheiro_lista) ou o mesmo jogador com outro número
  (ARTILHEIRO_NOTA, D-253).

Uso: python coleta/sgp-1/importar.py [temporada ...]   (ex.: 2003 2011)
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
import extras as E  # noqa: E402
import fontes as F  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_sgp import CLUBES, PAISES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_LISTA, ARTILHEIRO_NOTA, AWD, AWD_SEM_GOLS, DATA_CORRIGE, JOGO_CORRIGE, NAO_REBAIXADO,  # noqa: E402
                         NOTA_JOGO, OBS_LINHA, PLACAR_CORRIGE, PUNICAO, REBAIXADOS, TABELA_CORRIGE, TABELA_RSSSF, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "sgp-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas só com o campeão, embora a página da RSSSF tenha uma tabela ou jogos de antes do fim (1975: a tabela
# depois da 3ª rodada e 7 jogos; 1987: a "Table in June" com 3 rodadas, que não é a da liga, jogada de janeiro a março)
SO_CAMPEAO = {"1975", "1987"}
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# só os primeiros colocados, sem os números: temporada -> [nomes na ordem da RSSSF]. Vazio desde 26/12/2026: 1993
# ("Top Final Table", os dois primeiros) e 1995 (os três primeiros) têm a tabela do GIFFA (extras.giffa_tabela), com a
# mesma ordem da RSSSF
SO_ORDEM: dict = {}
# os participantes de cada temporada só com os primeiros (SO_ORDEM), para o formato
PARTICIPANTES_N: dict = {}
# o formato que a tabela não mostra
FORMATO = {"1987": "turno único, 10 clubes (a tabela da primeira fase, sem os jogos), e mata-mata dos 8 primeiros",
           "1995": "pontos corridos, 9 clubes (a tabela dos 8 que terminaram, sem os jogos: o Darwin Cubs desistiu)"}
PARTICIPANTES: dict = {}
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
TEXTO_TEMPORADA = {
    "1975": "a primeira temporada da National Football League (a FAS reorganizou os 118 clubes da liga em três divisões, "
            "\"NB: in 1975 the Football League was revamped from 118 clubs to 30\"); a RSSSF tem só a tabela depois da 3ª "
            "rodada e 7 jogos, e o campeão; o vice pela Wikipédia",
    "1976": "a RSSSF não tem a página da temporada: o campeão pela lista da RSSSF e a tabela final pelo fórum GIFFA "
            "(giffas.proboards.com/post/96543, a fonte da Wikipédia; fecha: 75 vitórias e 75 derrotas, 431 gols pró e "
            "contra, 2 pontos por vitória), com o vice da Wikipédia (Farrer Park United) em 2º; sem os jogos",
    "1977": "a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia)",
    "1978": "a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia)",
    "1980": "só o campeão e o vice: a página sing80 da RSSSF dá como campeão da Division 1 o Singapore Air-Transport "
            "Workers Union (vice SAFSA), que a lista da RSSSF põe em 1974, e a sing74 dá o Tampines Rovers (vice SAFSA), "
            "que a lista põe em 1980: as duas páginas parecem trocadas; ficam a lista e a Wikipédia (Straits Times de "
            "18/08/1980, \"Rovers are NFL champions again\")",
    "1981": "a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); a NFL passou a dar 3 "
            "pontos por vitória (Wikipédia, Straits Times de 25/03/1981)",
    "1987": "a liga foi em turno único e os 8 primeiros foram ao mata-mata, com a final Tiong Bahru 2-1 Tampines Rovers "
            "(Wikipédia, com o Straits Times de 26/03/1987); a RSSSF tem uma \"Table in June\" de 3 rodadas, que não é a "
            "da liga, e a lista da Wikipédia dá o Police SA de vice, contra o texto do próprio artigo: o vice é o Tampines "
            "Rovers, perdedor da final (decisão do Guilherme, D-286, 30/12/2026), em 2º na classificação. A "
            "classificação é a tabela da primeira fase (os 9 jogos de cada clube, Straits Times de 24/02/1987) pelo fórum "
            "GIFFA (giffas.proboards.com/post/96678; fecha: 33 vitórias e 33 derrotas, 123 gols pró e contra, 3 pontos "
            "por vitória), com o Tiong Bahru (o Tanjong Pagar United) em 1º e o Tampines Rovers em 2º (o vice); sem os jogos do "
            "mata-mata",
    "1988": "a primeira FAS Premier League (semiprofissional, 8 clubes); a página da RSSSF (sing88) só tem a copa "
            "(Presidents Cup 1987/88): o campeão pela lista da RSSSF e a tabela final pelo fórum GIFFA "
            "(giffas.proboards.com/post/96545, \"The final Premier League table\", a fonte da Wikipédia en; fecha: 44 "
            "vitórias e 44 derrotas, 142 gols pró e contra, 2 pontos por vitória), com o vice Balestier Khalsa (Balestier "
            "United) e o Tampines Rovers rebaixado (decisão do Guilherme, D-286, 30/12/2026); sem os jogos",
    "1990": "a RSSSF não tem a página da temporada: o campeão pela lista da RSSSF e o vice (Jurong FC) pela tabela do "
            "fórum GIFFA (decisão do Guilherme, D-286, 30/12/2026); a tabela do GIFFA não entra (não fecha: o SAFSA com "
            "3-5-7 em 14 jogos)",
    "1993": "a RSSSF dá só os dois primeiros (\"Top Final Table\"); a tabela final é a do Straits Times de 27/12/1993 pelo "
            "fórum GIFFA (giffas.proboards.com/post/96608; fecha: 49 vitórias e 49 derrotas, 204 gols pró e contra, 2 "
            "pontos por vitória), com os mesmos dois primeiros; sem os jogos",
    "1994": "a RSSSF tem a tabela e só os 18 jogos do Perth Kangaroos (\"Results Perth Kangaroos\"); o Perth Kangaroos e o "
            "Darwin Cubs eram convidados da Austrália",
    "1995": "9 participantes; a RSSSF dá só os três primeiros (Singapore Lions, Geylang International, Tiong Bahru) e a lista "
            "dos outros (Police, SAFSA, Tampines Rovers, Balestier United, Gibraltar Crescent e Darwin Cubs, que desistiu "
            "perto do fim); a seleção de Singapura jogou como Singapore Lions, fora da disputa do título (\"not entitled "
            "to the league's prize\"), e terminou em 1º; o campeão foi o Geylang International, 2º colocado (Wikipédia, "
            "\"FAS Premier League\"); a lista da RSSSF dá o título às Singapore Lions. A tabela é a do Straits Times de "
            "30/09/1995 pelo fórum GIFFA (giffas.proboards.com/post/96633): os 8 que terminaram com os 14 jogos (fecha: 43 "
            "vitórias e 43 derrotas, 187 gols pró e contra, 3 pontos por vitória; o post diz \"três jogos por fazer\", mas "
            "todos têm os 14 e o Straits Times do dia seguinte dá a liga como encerrada), na mesma ordem da RSSSF; o "
            "Darwin Cubs, que desistiu em agosto, fora da tabela; sem os jogos",
    "1996": "a primeira S.League, profissional",
    "2003": "empate decidido nos pênaltis (só em 2003): 2 pontos ao vencedor e 1 ao perdedor (RSSSF: \"draws won on "
            "penalties yield 2 points\"); o ponto a mais de cada disputa ganha fica em ajuste_pontos",
    "2009": "o DPMM foi excluído depois que a FIFA suspendeu o Brunei (30/09/2009) e os jogos dele foram anulados (RSSSF: "
            "\"excluded; all matches annulled\"; campanha até a exclusão: 28 jogos, 14-8-6, 43-35, 50 pontos): fica fora "
            "da tabela",
    "2020": "turno e returno com 8 clubes (a pandemia de covid-19); o DPMM desistiu em 26/10/2020 e o único jogo dele foi "
            "anulado (RSSSF: \"withdrew on Oct 26; result annulled\"): fica fora da tabela",
    "2024/25": "temporada de transição para o calendário de agosto a maio (10/05/2024 a 25/05/2025), em quatro turnos",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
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
    """2 ou 3 pontos por vitória, pela tabela (os empates ganhos nos pênaltis de 2003 valem 1 ponto a mais)."""
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] + (x.get("e_ganhos") or 0) for x in linhas) >= 0.6 * len(linhas):
            return pv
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


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    tabs = F.rsssf_tabelas(tp) if tp not in SO_CAMPEAO else []
    tab = tabs[0] if tabs else []
    if tp in SO_ORDEM:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Top Final Table"} for k, n in enumerate(SO_ORDEM[tp], 1)]
    if not tab:   # sem a tabela da RSSSF: a do fórum GIFFA, quando fecha (extras.giffa_tabela; 26/12/2026)
        tab = E.giffa_tabela(tp)
        if tab:
            r["fonte_tabela"] = "GIFFA"
    # a tabela publicada fica como a RSSSF dá; a classificação e a conferência com os números corrigidos
    # (explicacoes.TABELA_CORRIGE: o jogo dado que a RSSSF não marca)
    r["tab_pub"] = tab
    if tp in TABELA_CORRIGE:
        tab = [dict(x, **TABELA_CORRIGE[tp].get(x["clube"], {})) for x in tab]
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF and tp not in SO_CAMPEAO else []
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    for j in rj:   # o placar da lista da RSSSF que não fecha a tabela, com a 2ª fonte (explicacoes.PLACAR_CORRIGE)
        c = PLACAR_CORRIGE.get((tp, j["mandante"], j["visitante"], j["data"]))
        if c:
            j["obs"].append(f"placar corrigido ({j['gm']}-{j['gv']} na lista da RSSSF): " + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): {c['gm']}-{c['gv']}; " + c["motivo"])
            j.update(gm=c["gm"], gv=c["gv"], corrigido=True)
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
    tab_liga = tab
    if tab_liga and all(x["jogos"] is not None for x in tab_liga):
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base; o ogol fica para conferir e para 2011 (a RSSSF só com a tabela)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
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
        if not rj:
            r["obs"].append("jogos pelo ogol (a RSSSF só tem a tabela), conferidos com a tabela da RSSSF")
    elif rj:
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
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
    # jogo com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD; na RSSSF ou no ogol), na data dada
    for j in liga:
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and d.get("data") and d["data"] != j["data"]:
            continue
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol (só no jogo do ogol casado
    # com ele: o mesmo par se enfrenta duas ou três vezes no ano)
    par_og = casar([x for x in rj if x["awd"]], [j for j in liga if j["fonte"] == "ogol"])
    for x in (x for x in rj if x["awd"]):
        alvo = par_og.get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (três ou quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    idx = casar(liga, rj)
    # 2011 (os jogos do ogol): onde o ogol discorda e a tabela da RSSSF fecha com outro placar da matriz da Wikipédia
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
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia: fica a do ogol, quando com ela o clube não joga duas vezes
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
    # placares que ficam x a matriz de resultados da Wikipédia
    if wr and liga:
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
    if extra and r["fonte_jogos"] == "nenhuma":
        r["fonte_jogos"] = "RSSSF"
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
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    for c, x in tab0.items():
        w = wt.get(c)
        if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                             f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if wt and tab0:
        r["conf"]["tabela da Wikipédia"] = (sum(1 for c in tab0 if c in wt) - sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x")),
                                            sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x")))
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem o pênalti perdido ou outra nota
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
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
    arq = F.ler_rsssf.ARQUIVO.get(tp, "-.html")[:-5]
    publicadas = [(("Liga", ""), x) for x in r.get("tab_pub", tab)]
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": x.get("fonte_pub") or f"RSSSF ({arq}: {x['secao'][:40]})"}
           for (f, g), x in publicadas]
    obs_linha = {}
    if tp == "1995":
        obs_linha[clube("Singapore Lions", tp)] = ("a seleção de Singapura (\"Singapore Lions\"), 1ª da tabela da RSSSF, fora "
                                                   "da disputa do título")
    ordem = list(tab)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            if x.get("e_ganhos") is not None and ajuste == x["e_ganhos"]:
                obs_linha[x["clube"]] = f"{ajuste} empate(s) ganho(s) nos pênaltis (1 ponto a mais cada)"
            elif (tp, x["clube"]) in PUNICAO:
                r["obs"].append(f"{x['clube']}: {ajuste:+d} pontos ({PUNICAO[(tp, x['clube'])]})")
                obs_linha[x["clube"]] = f"{ajuste:+d} pontos: {PUNICAO[(tp, x['clube'])]}"
            else:
                r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)play-?off", nota)
        # rebaixados com prova que a tabela não marca, e o rebaixamento anulado (explicacoes.REBAIXADOS e NAO_REBAIXADO;
        # 2º parecer da revisão, 30/12/2026)
        if (tp, x["clube"]) in REBAIXADOS:
            caiu = True
            obs_linha[x["clube"]] = "; ".join(filter(None, [obs_linha.get(x["clube"]), REBAIXADOS[(tp, x["clube"])]]))
        if (tp, x["clube"]) in NAO_REBAIXADO:
            caiu = False
            obs_linha[x["clube"]] = "; ".join(filter(None, [obs_linha.get(x["clube"]), NAO_REBAIXADO[(tp, x["clube"])]]))
        if (tp, x["clube"]) in OBS_LINHA:
            obs_linha[x["clube"]] = "; ".join(filter(None, [obs_linha.get(x["clube"]), OBS_LINHA[(tp, x["clube"])]]))
        if tp in SO_ORDEM and x["clube"] not in obs_linha:
            obs_linha[x["clube"]] = "a RSSSF dá só a ordem dos primeiros, sem os números"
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
    if tp in FORMATO:
        return FORMATO[tp]
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in SO_ORDEM:
        n = PARTICIPANTES_N.get(tp)
        return "pontos corridos" + (f", {n} clubes" if n else "") + f" (só os {r['n']} primeiros, sem os números)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # National Football League Division One (1975 a 1987), FAS Premier League (1988 a 1995), S.League (1996 a 2017) e
    # Singapore Premier League (de 2018 em diante)
    ini = int(tp[:4])
    nome = "Singapore Premier League" if ini >= 2018 else "S.League" if ini >= 1996 else "FAS Premier League" if ini >= 1988 \
        else "National Football League Division One"
    return f"{nome} {tp}"


# D-313 (02/01/2027; RC5-594): as grafias do mesmo jogador (acento, hífen, apóstrofo, ponto, espaço,
# maiúscula, transliteração i/y) viram uma só no mesmo clube e na mesma temporada e, entre temporadas, só no mesmo clube
# em temporadas seguidas; a que fica: a mais usada, depois a mais longa
_TR_GRAFIA = str.maketrans({"ý": "y", "Ý": "Y", "ı": "i", "ñ": "n", "ň": "n", "Ň": "N"})


def _chave_grafia(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome.translate(_TR_GRAFIA)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s.\-'’`]+", "", s).replace("i", "y").replace("j", "y")


def grafias_jogadores(res: list[dict]) -> dict[tuple, str]:
    """Troca, nos gols de todas as edições, cada grafia pela que fica (D-313) e devolve {(temporada, clube, grafia):
    a que fica} das trocadas (para o artilheiro da lista da página)."""
    ordem = [r["tp"] for r in res]
    cont: dict = defaultdict(Counter)   # (temporada, clube, chave) -> {grafia: gols}
    for r in res:
        for j in r["jogos"]:
            for g in j.get("gols") or []:
                cont[(r["tp"], g["clube"], _chave_grafia(g["jogador"]))][g["jogador"]] += 1
    pai = {k: k for k in cont}

    def raiz(k):
        while pai[k] != k:
            pai[k] = pai[pai[k]]
            k = pai[k]
        return k
    for (tp, cl, ch) in cont:   # o mesmo clube na temporada seguinte
        i = ordem.index(tp)
        if i + 1 < len(ordem) and (ordem[i + 1], cl, ch) in cont:
            pai[raiz((tp, cl, ch))] = raiz((ordem[i + 1], cl, ch))
    grupos: dict = defaultdict(Counter)
    for k, c in cont.items():
        grupos[raiz(k)].update(c)
    fica = {k: max(c, key=lambda n: (c[n], len(n), n)) for k, c in grupos.items()}
    troca = {(k[0], k[1], n): fica[raiz(k)] for k, c in cont.items() for n in c if n != fica[raiz(k)]}
    for r in res:
        for j in r["jogos"]:
            for g in j.get("gols") or []:
                g["jogador"] = troca.get((r["tp"], g["clube"], g["jogador"]), g["jogador"])
    return troca


def artilheiro_lista(tp: str, jogador: str | None = None, gols: int | None = None) -> str:
    """D-324: o texto da 2ª fonte do artilheiro da soma (explicacoes.ARTILHEIRO_LISTA), conferido na tabela "Top scorers"
    do artigo da temporada na Wikipédia en: o nome e os gols no 1º lugar. Com jogador e gols, confere também com a soma
    (o mesmo número; o nome da Wikipédia pode ser outro: "Rafael Ramazotti" = "Ramazotti"). "" sem a lista."""
    if tp not in ARTILHEIRO_LISTA:
        return ""
    nome, n = ARTILHEIRO_LISTA[tp]
    w = (DADOS / "wikipedia" / "temporadas" / f"{tp.replace('/', '-')}.txt").read_text(encoding="utf-8")
    m = re.search(r"\n=+\s*(?:Top (?:goal)?scorers|Leading goalscorers|Goalscorers)\s*=+", w)
    trecho = w[m.end():m.end() + 1500] if m else ""
    depois = trecho.split(nome, 1)[1][:300] if nome in trecho else ""
    if not re.search(rf"(?<!\d){n}(?!\d)", depois) or (gols is not None and gols != n):
        raise SystemExit(f"{tp}: ARTILHEIRO_LISTA {nome} {n}: não confere com a Wikipédia en ou com a soma ({jogador} {gols})")
    return f"igual à Wikipédia en (artigo da temporada, \"Top scorers\": \"{nome}\", {n}) (D-324)"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    for o in oficiais:   # o vice que a lista não dá (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [parte2.edicao_series(o, sys.modules[__name__]) if o["temporada"] in parte2.SERIES else
           parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else edicao(o)
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:   # pendências de fonte de 26/12/2026: datas de 2011, autores e público do transfermarkt (extras.py)
        E.datas_tm(r["tp"], r["jogos"], r)
        for j in r["jogos"]:   # a data da RSSSF do cabeçalho do dia anterior (explicacoes.DATA_CORRIGE; SGP1-006)
            c = DATA_CORRIGE.get((r["tp"], j["mandante"], j["visitante"], j["data"]))
            if c:
                j["data_ordem"] = j.get("data_ordem") or j["data"]
                j["obs"].append(f"data do {c[1]} (a RSSSF dá {j['data']}: põe o jogo sob o cabeçalho do dia anterior)")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: data {c[0]} ({c[1]}; a RSSSF dá {j['data']})")
                j["data"] = c[0]
            if (r["tp"], j["mandante"], j["visitante"], j["data"]) in NOTA_JOGO:
                j["obs"].append(NOTA_JOGO[(r["tp"], j["mandante"], j["visitante"], j["data"])])
        E.autores(r["tp"], r["jogos"], r)
    grafias_jogadores(res)   # D-313: uma grafia por jogador (RC5-594)
    for r in res:
        if r["of"].get("campeao_motivo"):
            r["obs"].append("campeão: " + r["of"]["campeao_motivo"])
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        vice = "" if of.get("co_campeao") else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else "")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice, "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + ("; vice: GIFFA (D-286)" if tp in ("1988", "1990") else
                                                          "; vice: Wikipédia" if of.get("vice_motivo", "").find("Wikipédia") >= 0 else "") +
                               (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        usados |= {c for c in (of["campeao"], vice) if c}
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # data_ordem: a data da fonte de antes da troca (2011: a do ogol), para a ordem e os ids não mudarem
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}" + (" (2 pontos ao vencedor, 1 ao perdedor)"
                                                                                  if j["fase"] == "Liga" else ""))
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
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
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        # artilheiro: só com uma fonte de autores na temporada (os nomes da RSSSF e do transfermarkt não se casam)
        fontes_aut = {g["fonte"] for j in jogos for g in j["gols"]}
        # D-324 (02/01/2027, RC5-647): a soma só fica com uma 2ª fonte que não seja a página dos jogos (ARTILHEIRO_LISTA:
        # a Wikipédia en com o mesmo jogador e os mesmos gols; ARTILHEIRO_NOTA: o mesmo jogador com outro número, D-253)
        if gols_ed and autores_ed >= 0.95 * gols_ed and len(fontes_aut) == 1 and                 (artilheiro_lista(tp) or tp in ARTILHEIRO_NOTA):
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
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}" +
                                               ("" if fontes_aut == {"RSSSF"} else f"; {min(fontes_aut)}") + ")" +
                                               (f"; {ARTILHEIRO_NOTA[tp]}" if tp in ARTILHEIRO_NOTA else "") +
                                               (f"; {artilheiro_lista(tp, p_, topo)}" if tp in ARTILHEIRO_LISTA else "")})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    temporadas = {x["temporada"] for x in lista()}
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e.get("primeira") or e["rotulo"] not in temporadas:
            continue
        tp = e["rotulo"]
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(tp[:4])))
    for r in res:   # os nomes da lista de campeões
        of = r["of"]
        if of.get("nome_lista") and of["campeao"] and not of.get("campeao_motivo"):
            nomes_fonte[of["campeao"]]["rsssf"].add((re.sub(r"\s+", " ", of["nome_lista"]), int(r["tp"][:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "sgp-1", "nome": "Campeonato Singapuriano", "nome_curto": "Singapuriano", "tipo": "liga", "nivel": 1,
        "pais": "SGP", "pais_nome": "Singapura", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Singapuriano",
        "menu_painel": "Singapura · 1ª divisão", "do_painel": "do Campeonato Singapuriano", "o_painel": "o Campeonato Singapuriano",
        "observacao": "liga nacional desde 1975: National Football League Division One (1975-1987), FAS Premier League "
                      "(1988-1995, semiprofissional), S.League (1996-2017, profissional) e Singapore Premier League (desde "
                      "2018); a liga da FAS de 1904 a 1974 não entra"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    paises_usados = sorted({CLUBES[c][2] for c in usados}, key=lambda p: (p != "SGP", p))
    escrever("paises", ["codigo", "nome", "confederacao"],
             [{"codigo": p, "nome": PAISES[p][0], "confederacao": PAISES[p][1]} for p in paises_usados])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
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
