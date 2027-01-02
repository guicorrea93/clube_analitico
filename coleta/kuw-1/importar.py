"""Monta o pacote do Campeonato Kuwaitiano (kuw-1) em data/coleta/kuw-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1961/62 a 2025/26, as 64 edições da lista de
  campeões da RSSSF; 1990/91 não houve, pela Guerra do Golfo; 2026/27, em andamento, fica de fora). De 1961/62 a 1982/83
  só a tabela final e os desempates do título (1963/64, 1971/72 e 1980/81); jogos de 1983/84 em diante, onde houver. As
  temporadas em fases (1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05, 2020/21) pelo
  parte2.edicao; as de fase regular e grupos do título e do rebaixamento com os pontos acumulados (2022/23 a 2025/26)
  pelo parte2.edicao_acumulada. Campeão: a lista da RSSSF (campeoes.py); vice: o 2º da tabela ou o vencido da final.
- Jogos: da RSSSF (as rodadas, com a data, de 1983/84 em diante; fontes.rsssf_jogos); o ogol confere (de 2004/05 em
  diante); sem jogos na RSSSF (2010/11, 2011/12 e 2025/26), os do ogol. Sem jogos (só a tabela): 1961/62 a 1982/83,
  1992/93, 1994/95 e 1997/98, e as primeiras fases de 1991/92, 1993/94 e 1995/96.
- Classificação: a tabela final da RSSSF, com o campeão em cima (o desempate do título decide a ordem dos empatados).
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia (2012/13, 2024/25).
- Pendências de fonte (26/12/2026): D-228 (d228: o jogo da rodada de vários dias da RSSSF fica sem data, com o intervalo
  na observação; 1998/99 e 1999/00); o Soccerway como segunda fonte do mando (mando_repetido; soccerway.py); os autores
  dos gols de 2002/03 e 2003/04 pelo calendário arquivado do goalzz (autores_goalzz; kooora.py).
- Regras comuns (30/12/2026): D-246 (d228: o dia com "?" da RSSSF fica, com "data incerta (a página: 15/05?)"; 1999/00);
  D-259 (fontes.rsssf_jogos: o jogo suspenso e completado depois, "abd" e "[remaining 10']", é um jogo só, com a data do
  início no pacote e a nota; 2008/09 e 2018/19); a ordem da classificação nas temporadas em fases (parte2.py, D-263).
- 2º parecer da revisão (30/12/2026, docs/revisao/kuw-1.md): rebaixados de 1984/85 e 2009/10 (REBAIXADOS) e de 1999/00 e
  2020/21 (parte2.REBAIXADOS_NOTA); 2017/18 vice Al-Qadsia e -3 do Al-Salmiya (explicacoes.VICE e PUNICAO); D-289 (3 pontos
  por vitória de 1983/84 a 1993/94, com a nota da Wikipédia ar); a data de 2019/20 depois da volta de agosto
  (fontes._setembro_depois_do_verao); o jogo dado sem placar de 2003/04 (explicacoes.AWD_SEM_PLACAR); o mando de 2 jogos de
  2008/09 pelo ogol e pelo Soccerway (trocar_mando); as grafias do mesmo jogador (juntar_grafias); os excluídos de
  1980/81 sem posição; notas de 1980/81, 2002/03, 2017/18 e dos artilheiros (ARTILHEIRO_NOTA).
- Reconferência de 02/01/2027: o artilheiro de uma fonte só sai da lista (D-75; ARTILHEIRO_FORA: 2000/01, KUW1-011); a
  ordem dos eliminados pela campanha toda (D-295; parte2.py, RC5-597).
- 3º recado de 02/01/2027: 2020/21 Al-Tadamon e Al-Yarmouk sem a marca, com a nota (D-323, RC5-649; parte2.NOTA_LINHA);
  o jogo dado sem gols com vencedor de 2003/04 é W.O. (wo_m; RC5-651); artilheiro pela soma só com a 2ª fonte
  (ARTILHEIRO_NOTA), o de uma fonte só sai com a nota na edição (D-324).

Uso: python coleta/kuw-1/importar.py [temporada ...]   (ex.: 1983/84 2010/11)
"""
from __future__ import annotations

import csv
import difflib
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
import kooora as K  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_kuw import CLUBES, clube  # noqa: E402
from explicacoes import (AWD, AWD_SEM_GOLS, GRAFIAS, JOGO_CORRIGE, MANDO_TROCADO, NOTA_JOGO, PUNICAO,  # noqa: E402
                         RODADA_REPETIDA, TABELA_RSSSF, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "kuw-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases (parte2.FASES) e as de pontos acumulados (parte2.ACUMULADAS)
PARTE_2 = set(parte2.FASES)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia (nenhuma: a RSSSF tem todas)
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
# rebaixados que a tabela não marca: temporada -> {clube: motivo}
REBAIXADOS = {"1977/78": {"Al-Sulaibikhat": "perdeu a repescagem interna do rebaixamento (Al-Shabab 3-2 Solaybeekhat, "
                                            "18/4/1978; RSSSF), que fica fora do pacote"},
              # KUW1-001 (revisão de 30/12/2026): RSSSF kuw85, "NB: top-5 plus Al-Yarmouk and Fehayheel (presumably after
              # playoffs) remained at top level; remaining 7 clubs relegated"; nenhum dos 7 joga 1985/86
              "1984/85": {c: "rebaixado na redução da liga a 7 clubes (RSSSF kuw85: \"top-5 plus Al-Yarmouk and Fehayheel "
                             "... remained at top level; remaining 7 clubs relegated\")"
                          for c in ("Al-Tadamon de Farwaniya", "Al-Jahra", "Al-Shabab de Ahmadi", "Al-Sahel de Abu Halifa",
                                    "Al-Nasr de Jleeb Al-Shuyoukh", "Khaitan", "Al-Sulaibikhat")},
              # KUW1-001: RSSSF kuw2010, "Promotion/Relegation Playoff [May 12] Tadamon 1-1 Jahra [6-7 pen] NB: Tadamon
              # relegated, Jahra promoted"
              "2009/10": {"Al-Tadamon de Farwaniya": "perdeu a repescagem contra o Al-Jahra (2ª divisão), 1-1 e 6-7 nos "
                                                     "pênaltis (12/05/2010; RSSSF kuw2010: \"Tadamon relegated, Jahra "
                                                     "promoted\"), que fica fora do pacote"}}
# o salvo por ampliação da liga, abaixo da linha do rebaixamento da tabela da RSSSF (D-319, 02/01/2027: sem a marca de
# rebaixado, com a nota): temporada -> {clube: nota}
NAO_REBAIXADO = {
    "2012/13": {"Kazma": "8º, abaixo da linha do rebaixamento (RSSSF kuw2013), sem a marca de rebaixado: salvo pela "
                         "ampliação da liga (\"Kazma not relegated as top level eventually extended to (all) 14 clubs\"; "
                         "D-319)"},
    "2017/18": {"Al-Tadamon de Farwaniya": "8º, abaixo da linha do rebaixamento (RSSSF kuw2018), sem a marca de "
                                           "rebaixado: salvo pela ampliação da liga a 10 clubes (\"Tadamon reprieved "
                                           "from relegation as top level was extended to 10 clubs for 2018/19\"; D-319)"},
    "2019/20": {c: f"{n}º, abaixo da linha do rebaixamento (RSSSF kuw2020), sem a marca de rebaixado: salvo pela "
                   "ampliação da liga (\"no clubs were relegated and all five second level clubs promoted\"; D-319)"
                for c, n in (("Al-Tadamon de Farwaniya", 9), ("Al-Yarmouk de Mishref", 10))},
}
TEXTO_TEMPORADA = {
    "1961/62": "a liga tinha times de colégio, de faculdade e da polícia (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia "
               "Al-Saneia, Al-Shorta); \"since 1963/64 only 'proper' sports or football clubs were represented\" (RSSSF)",
    "1977/78": "o Al-Shabab e o Al-Sulaibikhat, empatados em 7º, fizeram a repescagem interna do rebaixamento (Al-Shabab "
               "3-2, 18/4/1978): fica fora do pacote, como as outras repescagens das temporadas sem jogos",
    "1978/79": "a liga passou a 14 clubes em 1979/80 (\"league extended to 14 clubs\"; 6 promovidos)",
    "1980/81": "o Al-Tadamon e o Al-Sulaibikhat saíram depois do primeiro turno (RSSSF: \"withdrew or excluded after first "
               "half season\"): ficam no fim da tabela, sem posição, com os 13 jogos que fizeram",
    "1983/84": "sem rebaixamento nem acesso (RSSSF: \"no relegation nor promotion\")",
    "2002/03": "a temporada parou em março de 2003 pela guerra do Iraque e voltou em outubro (RSSSF: \"season suspended "
               "due to attack on Iraq and resumed in October\"): jogada toda em 2003; o Al-Sahel caiu (RSSSF: \"Relegated: "
               "Al-Sahel\") e o Al-Nasr perdeu a repescagem (Al-Nasr 1-3 Khitan), mas a liga de 2003/04 passou a 14 clubes "
               "e os dois ficaram (\"in January 2004, it was announced that the top level 2004 will comprise all 14 first "
               "and second level clubs 2003\"): sem a marca de rebaixado",
    "2006/07": "o desempate do rebaixamento (Al-Arabi x Al-Tadamon, empatados em 6º) não foi jogado (RSSSF: \"relegation "
               "playoff cancelled after 3 postponements; both clubs remain at 1st level\")",
    "2015/16": "o Al-Tadamon não jogou (RSSSF: \"Al-Tadamon went bankrupt\"); voltou em 2016/17; o Al-Nasr x Al-Sahel da "
               "segunda volta (28/2/2016, 1-2 em campo) foi dado como derrota por 0-3 aos dois clubes (RSSSF: \"awarded 0-3 "
               "loss against both\"; \"2 more losses than wins and overall goal difference -6\"): no placar fica 0-3 ao "
               "mandante, e a tabela conta a derrota para os dois",
    "2003/04": "a volta da semifinal do 5º ao 8º lugar (Al-Shabab x Al-Tadamon) foi abandonada com 2-1 e dada ao Al-Shabab; "
               "fica sem placar, com a vitória do Al-Shabab (D-59): o 3-0 é só o que a RSSSF presume (\"presumably by "
               "3-0\")",
    "1998/99": "a temporada começou em janeiro de 1999 (RSSSF: \"season started only in January 1999 due to several other "
               "competitions\"); dois placares da primeira fase com dúvida na RSSSF (\"[0-1?]\"): ficam os da lista, que "
               "fecham a tabela",
    "1999/00": "os 6 primeiros da primeira fase jogaram o título (\"Premier League\") e os 8 últimos, duas vagas na 1ª "
               "divisão de 2000/01 (\"First Division\", numerada de 7 a 14 na RSSSF): a classificação junta os dois grupos",
    "2020/21": "fase de classificação em turno único (15 clubes); os 10 primeiros jogaram a \"Premier League\" (tabela "
               "nova, sem os pontos da primeira fase) e os 5 últimos a \"First League\", que é a 2ª divisão de 2021/22 e "
               "fica de fora (os 11º a 15º saem da fase de classificação)",
    "2017/18": "o Al-Tadamon (8º) ficou na 1ª divisão com a ampliação da liga a 10 clubes (RSSSF: \"Tadamon reprieved "
               "from relegation as top level was extended to 10 clubs for 2018/19\"), e o Al-Jahra (7º) ganhou a repescagem "
               "(Jahra 6-0 Fehayheel, 22/04/2018; \"both remain at former level\"): ninguém caiu",
    "2016/17": "15 clubes (a volta do Al-Tadamon e a estreia do Burgan); 7 rebaixados, a liga passou a 8 clubes",
    "2019/20": "parada pela pandemia de covid-19 e retomada em agosto de 2020; ninguém caiu (RSSSF: \"no clubs were "
               "relegated and all five second level clubs promoted\")",
    "2025/26": "ninguém caiu: a liga passou a 12 clubes (RSSSF: \"eventually no clubs were relegated as the top level is "
               "extended to 12 clubs\")",
}
# D-289 (30/12/2026, KUW1-D1): de 1983/84 a 1993/94 fica a RSSSF, com 3 pontos por vitória, e a nota da divergência
_D289 = ("pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a "
         "1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)")
for _tp in ("1983/84", "1984/85", "1985/86", "1986/87", "1987/88", "1988/89", "1989/90", "1991/92", "1992/93", "1993/94"):
    TEXTO_TEMPORADA[_tp] = "; ".join(x for x in (TEXTO_TEMPORADA.get(_tp), _D289) if x)
TEXTO_TEMPORADA["1992/93"] += ("; vice: Al-Salmiya (27 pontos, à frente do Al-Qadsia pelo saldo); com 2 pontos por vitória, "
                               "como na Wikipédia ar (Al-Arabi 21, Al-Qadsia 20, Al-Salmiya 19), o vice seria o Al-Qadsia")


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
        if j.get("ambos"):   # derrota por 0-3 dada aos dois clubes (2015/16, Al-Nasr x Al-Sahel)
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (TABELA_WIKI; nenhuma no Kuwait)."""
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
    # (a linha com 0 jogos seria a do clube com os jogos anulados: nenhum no Kuwait)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base; o ogol fica para conferir e para 2010/11 e 2011/12 (a RSSSF só com a tabela)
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
    elif F.wiki_resultados(tp):   # nem a RSSSF nem o ogol têm os jogos (não acontece no Kuwait)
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
    # (só sobre os jogos do ogol, o mais perto na data: com a RSSSF de base, o outro jogo do mesmo par é outro jogo; em
    # 2012/13 o 1-1 da 1ª rodada virava o 0-3 dado da 15ª)
    do_ogol = [j for j in liga if j["fonte"] == "ogol"]
    for x in (x for x in rj if x["awd"]):
        alvo = casar([x], do_ogol).get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2010/11 e 2011/12 não têm os jogos na RSSSF: a tabela dela confere os placares do ogol)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1989/90 e de 2009/10 a 2012/13: três turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando):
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
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1],
                                      lados_trocados=not jg.get("lados_trocados"))
                            jg["obs"].append("mando pela matriz de resultados da Wikipédia (a lista da RSSSF não diz o mando)")
                            viradas += 1
                    break
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    if r["fonte_jogos"] == "RSSSF":
        mando_repetido(liga, og_conf + F.soccerway(tp), wr, r)
        trocar_mando(r, liga, og_conf + F.soccerway(tp))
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
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia: fica a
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (1963/64, 1971/72, 1980/81)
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
        n_wiki = sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x Wikipédia"))
        fecha = n_liga >= (esperados or 1) and not any(d.startswith("tabela,") for d in r["difs"])
        if n_wiki and fecha and tp not in TABELA_RSSSF:
            r["obs"].append(f"a tabela do artigo da Wikipédia difere da da RSSSF em {n_wiki} clube(s) (quase sempre 1 ou 2 "
                            f"gols); a da RSSSF fecha com os jogos ({r['fonte_jogos']}) e fica")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


# a 2ª fonte do artilheiro (D-75; KUW1-011): a Wikipédia ar (الدوري_الكويتي, "قائمة هدافي كل موسم")
ARTILHEIRO_NOTA = {
    ("2000/01", "Bashar Abdullah"): "confere com a Wikipédia ar (10 gols); a RSSSF dá também Faraj Laheeb (Al-Kuwait), 10 "
                                    "(fica fora: uma fonte só, D-75)",
    ("2001/02", "Malek John"): "confere com a Wikipédia ar (10 gols)",
}
# o artilheiro de uma fonte só, que sai da lista (D-75; KUW1-011, reconferência de 02/01/2027): 2000/01, o Faraj Laheeb
# (Al-Kuwait, 10), que só a RSSSF dá (a soma dos gols e a lista "Topscorers" são da mesma página; a Wikipédia ar dá só o
# Bashar Abdullah)
ARTILHEIRO_FORA = {("2000/01", "Faraj Laheeb")}


def juntar_grafias(r: dict) -> None:
    """KUW1-006: o mesmo jogador com outra grafia no mesmo clube e na mesma temporada fica na grafia mais usada
    (explicacoes.GRAFIAS)."""
    gr = GRAFIAS.get(r["tp"], {})
    if not gr:
        return
    n = 0
    for j in r["jogos"]:
        for g in j["gols"]:
            novo = gr.get(g["clube"], {}).get(g["jogador"])
            if novo:
                g["jogador"] = novo
                n += 1
    if n:
        r["obs"].append(f"{n} gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo "
                        "jogador de vários jeitos)")


def trocar_mando(r: dict, liga: list[dict], outras: list[dict]) -> None:
    """KUW1-012: o mando trocado nos jogos de explicacoes.MANDO_TROCADO, só quando o ogol e o Soccerway dão os dois o
    jogo com o mando e o placar invertidos no mesmo dia."""
    tp = r["tp"]
    for j in liga:
        motivo = MANDO_TROCADO.get((tp, j["data"], j["mandante"], j["visitante"]))
        if not motivo:
            continue
        m, v = j["mandante"], j["visitante"]
        fontes_ = sorted({x["fonte"] for x in outras if (x["mandante"], x["visitante"], x["gm"], x["gv"], x["data"]) ==
                          (v, m, j["gv"], j["gm"], j["data"])})
        if fontes_ != ["Soccerway", "ogol"]:
            r["difs"].append(f"mando de {m} x {v} ({j['data']}): sem as duas fontes ({fontes_})")
            continue
        antes = f"{m} {j['gm']}-{j['gv']} {v}"
        j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"], lados_trocados=not j.get("lados_trocados"))
        j["obs"].append(f"mando trocado: a RSSSF dá {antes}; o ogol e o Soccerway dão {v} {j['gm']}-{j['gv']} {m} no mesmo "
                        f"dia ({motivo}: o mando não se deduz pelo returno)")
        r["obs"].append(f"{v} x {m} ({j['data']}): mando pelo ogol e pelo Soccerway (a RSSSF dá {antes})")


def _chave_nome(n: str) -> str:
    s = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\bal[-_ ]", "al", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", "", s)).strip()


def grafia_rsssf(nome: str, clube_: str, grafias: dict[str, Counter]) -> str:
    """O nome do goalzz na grafia da RSSSF do mesmo clube ("Firas Al-Khateeb" -> "Firas Al-Khatib", "Adel Oqla" -> "Adel
    Aqla"): o nome da RSSSF parecido (difflib, 0,85 ou mais) com mais gols no clube; sem um parecido, fica o do goalzz."""
    k = _chave_nome(nome)
    cands = [(n, x) for x, n in grafias.get(clube_, {}).items()
             if difflib.SequenceMatcher(None, k, _chave_nome(x)).ratio() >= 0.85]
    return max(cands)[1] if cands else nome


def autores_goalzz(r: dict, grafias: dict[str, Counter]) -> None:
    """Autores dos gols do calendário do goalzz arquivado (kooora.GOALZZ: 2002/03 e 2003/04; pendência de fonte de
    26/12/2026) nos jogos que ficaram sem autor pela RSSSF: o jogo do goalzz com o mesmo mando e o mesmo placar, no mesmo
    dia (ou 1 dia de diferença), só quando os gols listados somam o placar lado a lado e todos têm o nome. O gol contra vem
    no lado que ganhou o gol, como no resto do pacote. O nome fica na grafia da RSSSF do mesmo clube quando há um parecido
    (grafia_rsssf). Conferência com a RSSSF onde as duas têm os autores (2003/04 a 2005/06): quase sempre os mesmos
    jogadores com outra grafia ("Yakouba" e "Ya'aqoub Douma"); em 2005/06 cerca de um jogo em quatro tem outro autor (o
    goalzz não entra nos jogos que a RSSSF já tem)."""
    tp = r["tp"]
    if tp not in K.GOALZZ:
        return
    gz = [g for a in K.GOALZZ[tp] for g in K.jogos(K.CACHE / a)]

    def nome(n: str) -> str | None:
        return clube(n, tp) or clube("Al-" + n[2:], tp)   # "AlQadsia"
    n = 0
    for j in r["jogos"]:
        if j["gols"] or j["gm"] is None or not (j["gm"] + j["gv"]) or not j["data"]:
            continue
        x = next((x for x in gz if (nome(x["m"]), nome(x["v"]), x["gm"], x["gv"]) == (j["mandante"], j["visitante"], j["gm"], j["gv"])
                  and x["data"] and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1), None)
        if not x or len(x["gols"]) != j["gm"] + j["gv"] or sum(g[0] == "m" for g in x["gols"]) != j["gm"] \
                or not all(g[2] for g in x["gols"]):
            continue
        j["gols"] = [{"clube": (c := j["mandante"] if lado == "m" else j["visitante"]), "jogador": grafia_rsssf(nm, c, grafias),
                      "minuto": min(mi, 90) if mi is not None else None,
                      "acrescimo": mi - 90 if mi is not None and mi > 90 else None, "tipo": tipo, "fonte": "goalzz"}
                     for lado, mi, nm, _, tipo in x["gols"]]
        j["gols_texto"] = ""
        j["obs"].append("autores dos gols do goalzz (calendário arquivado no Web Archive; a RSSSF não tem os autores)")
        n += 1
    if n:
        r["obs"].append(f"autores dos gols de {n} jogo(s) pelo goalzz (calendário arquivado; a RSSSF não os tem)")


def d228(r: dict) -> None:
    """D-228 (25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 1 [Jan 30,31]", "Round 5 [Feb 27-29]", "Round 6
    [Feb 29, Mar 1]"; 1998/99 e 1999/00, ler_rsssf._intervalo) fica sem data no pacote, com "data entre ... (a página dá
    só o intervalo)" na observação. O jogo com a data própria na linha ("[Apr 12]") fica com ela. Nenhuma outra fonte tem
    esses anos (o ogol e o Soccerway começam em 2004/05; o goalzz arquivado, em 2002/03). O 1º dia fica só por dentro
    (ordem dos jogos: os ids não mudam)."""
    n = 0
    for j in r["jogos"]:
        if j.get("entre") and j["fonte"] == "RSSSF":
            j["obs"].append(F.ler_rsssf.entre(*j["entre"]))
            n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação "
                        "(a página não dá o dia do jogo; D-228)")
    # D-246 (26/12/2026): o dia marcado com "?" na página ("Round 5 [May 15?]", 1999/00) fica, com a nota; sem data se o
    # clube jogaria duas vezes no mesmo dia (nenhuma outra fonte tem 1999/00)
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] and not j.get("entre") for c in (j["mandante"], j["visitante"]))
    n = 0
    for j in r["jogos"]:
        if j.get("incerto") and j["fonte"] == "RSSSF" and not j.get("entre") and j["data"] == j["incerto"]:
            d = j["data"]
            if any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
                j["entre"] = (d, d)   # sem data no pacote (o dia fica por dentro, para a ordem)
                j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
            else:
                j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
            n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) com o dia marcado como incerto na RSSSF (\"?\"): fica o dia, com a nota (D-246)")


def mando_repetido(jogos: list[dict], og: list[dict], wr: dict, r: dict) -> None:
    """O par de clubes com os dois jogos da fase (do grupo) com o mesmo mando na lista da RSSSF (o returno teria o mando
    trocado): o jogo que o ogol ou o Soccerway (og traz os dois; 26/12/2026) dá no mesmo dia (ou no dia seguinte) com o
    mando e o placar invertidos fica com o mando dessa fonte; sem ele, o jogo cujo placar invertido é o da matriz de
    resultados da Wikipédia para o outro mando (e o outro jogo bate com a matriz no mando dele). Quando as outras fontes
    também dão os dois jogos com o mesmo mando (2014/15, 2015/16, 2018/19, 2021/22), fica como na lista, com a nota. Sem
    segunda fonte (1998/99 a 2000/01), fica como na lista (a varredura avisa)."""
    por = defaultdict(list)
    for j in jogos:
        if not j.get("awd") and j["gm"] is not None:
            por[(j["fase"], j["grupo"])].append(j)
    for js in por.values():
        pares = Counter((j["mandante"], j["visitante"]) for j in js)
        for (m, v), n in pares.items():
            if n != 2 or pares.get((v, m)):
                continue
            dois = [j for j in js if (j["mandante"], j["visitante"]) == (m, v)]
            alvo, prova = None, ""
            for j in dois:
                x = next((x for x in og if (x["mandante"], x["visitante"]) == (v, m) and (x["gm"], x["gv"]) == (j["gv"], j["gm"])
                          and x["data"] and j["data"]
                          and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1), None)
                if x:
                    alvo, prova = j, f"o {x['fonte']} dá {v} {x['gm']}-{x['gv']} {m} em {x['data']}"
                    break
            if alvo is None and wr.get((v, m)) is not None:
                for j, outro in ((dois[0], dois[1]), (dois[1], dois[0])):
                    if wr[(v, m)] == (j["gv"], j["gm"]) and wr.get((m, v)) == (outro["gm"], outro["gv"]):
                        alvo, prova = j, f"a matriz de resultados da Wikipédia dá {v} {j['gv']}-{j['gm']} {m}"
                        break
            if alvo is None:
                # os dois jogos com o mesmo mando (e o mesmo placar) também nas outras fontes (ogol, Soccerway): o
                # mando repetido é o da partida, não um erro da lista (pendência de fonte de 26/12/2026)
                confirma = set()
                for j in dois:
                    xs = [x for x in og if (x["mandante"], x["visitante"]) == (m, v) and (x["gm"], x["gv"]) == (j["gm"], j["gv"])
                          and x["data"] and j["data"]
                          and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 1]
                    if not xs:
                        break
                    confirma |= {x["fonte"] for x in xs}
                else:
                    fontes_ = " e no ".join(sorted(confirma))
                    for j in dois:
                        j["obs"].append(f"os dois jogos do par com o {m} em casa também no {fontes_}: o mando fica como na "
                                        "lista da RSSSF")
                    r["obs"].append(f"{m} x {v}: os dois jogos com o {m} em casa na RSSSF e no {fontes_} (fica)")
                continue
            antes = f"{m} {alvo['gm']}-{alvo['gv']} {v}"
            alvo.update(mandante=v, visitante=m, gm=alvo["gv"], gv=alvo["gm"], lados_trocados=not alvo.get("lados_trocados"))
            alvo["obs"].append(f"mando trocado: a lista da RSSSF dá {antes}, com o mesmo mando do outro jogo do par; {prova}")
            r["obs"].append(f"{v} x {m} ({alvo['data']}): mando trocado ({prova}; a RSSSF dá os dois jogos com o "
                            f"{m} em casa)")


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    troca = j.get("lados_trocados")   # o mando trocado depois da leitura: os lados dos autores vêm na ordem da lista
    a = F.ler_rsssf.autores(j["autores"], j["gv"] if troca else j["gm"], j["gm"] if troca else j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    if troca:
        a = (a[1], a[0])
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
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        if x["clube"] in REBAIXADOS.get(tp, {}):
            caiu = True
            obs_linha[x["clube"]] = REBAIXADOS[tp][x["clube"]]
        if x["clube"] in NAO_REBAIXADO.get(tp, {}):   # salvo pela ampliação da liga (D-319)
            obs_linha[x["clube"]] = "; ".join(o for o in (obs_linha.get(x["clube"]), NAO_REBAIXADO[tp][x["clube"]]) if o)
        pontos = x["pontos"]
        if x["clube"] in PUNICAO.get(tp, {}):   # punição depois da tabela da fonte (KUW1-002)
            pu, motivo = PUNICAO[tp][x["clube"]]
            pontos += pu
            ajuste = (ajuste or 0) + pu
            obs_linha[x["clube"]] = f"{pu:+d} pontos: {motivo}"
            r["obs"].append(f"{x['clube']}: {pu:+d} pontos depois da tabela da {r['fonte_tabela']} ({motivo})")
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        # o excluído no meio da temporada ("-." da RSSSF, KUW1-010) fica sem número de posição
        sem_pos = x.get("pos") is None and r["fonte_tabela"] == "RSSSF" and tp not in PARTICIPANTES
        clf.append({"posicao": "" if sem_pos else i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                    "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": pontos, "ajuste_pontos": ajuste,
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
    # o nome da Wikipédia em inglês ("Kuwaiti Premier League"; a RSSSF: "Kuwaiti League" e, de 2021/22 em diante,
    # "Premier League")
    return f"Kuwaiti Premier League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else
           edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        d228(r)
    # a grafia da RSSSF de cada autor, por clube (para os nomes do goalzz: autores_goalzz); rode o importar inteiro (com
    # só algumas temporadas, a lista sai menor)
    grafias: dict[str, Counter] = defaultdict(Counter)
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["fonte"] == "RSSSF":
                    grafias[g["clube"]][g["jogador"]] += 1
    for r in res:
        autores_goalzz(r, grafias)
        juntar_grafias(r)
        for j in r["jogos"]:
            nota = NOTA_JOGO.get((r["tp"], j["mandante"], j["visitante"]))
            if nota:
                j["obs"].append(nota)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, gols fora de casa, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "",
                                                j.get("rodada") or 0))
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
                    obs.append("decidido fora de campo: derrota por 0-3 dada aos dois clubes (RSSSF: \"awarded 0-3 loss "
                               "against both\"); no placar, 0-3 ao mandante")
                elif not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
                # código comum (a), D-229 (RC5-651): o jogo dado sem gols COM vencedor é W.O. (wo_m/wo_v), não "awd"
                # ("awd" sem gols é só a derrota dada aos dois); 2003/04, 200304-0095
                if j.get("vencedor") and j["gm"] is None:
                    if j["vencedor"] not in (j["mandante"], j["visitante"]):
                        raise SystemExit(f"{tp}: vencedor {j['vencedor']!r} fora do jogo {j['mandante']} x {j['visitante']}")
                    esp = "wo_m" if j["vencedor"] == j["mandante"] else "wo_v"
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j.get("data_pacote") or (None if j.get("entre") else j["data"]),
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
        if gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) != topo:
                        continue
                    # D-324 (02/01/2027): a soma só vale com uma lista de outra página que dá o mesmo número
                    # (ARTILHEIRO_NOTA); de uma fonte só, sai da lista, com a explicação na nota da edição
                    if (tp, p_) in ARTILHEIRO_FORA or (tp, p_) not in ARTILHEIRO_NOTA:
                        ed_l[-1]["observacao"] = "; ".join(x for x in (
                            ed_l[-1]["observacao"],
                            f"artilheiro fora: {p_} ({c.most_common(1)[0][0]}), {topo} gols, só pela RSSSF (a soma dos "
                            "gols com autor e a lista \"Topscorers\" são da mesma página; nenhuma outra lista o dá; "
                            "D-75, D-324)") if x)
                        continue
                    ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                 "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); {ARTILHEIRO_NOTA[(tp, p_)]}"})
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
        "slug": "kuw-1", "nome": "Campeonato Kuwaitiano", "nome_curto": "Kuwaitiano", "tipo": "liga", "nivel": 1,
        "pais": "KUW", "pais_nome": "Kuwait", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Kuwaitiano",
        "menu_painel": "Kuwait · 1ª divisão", "do_painel": "do Campeonato Kuwaitiano", "o_painel": "o Campeonato Kuwaitiano",
        "observacao": "a liga nacional desde 1961/62 (Kuwaiti League; hoje Kuwaiti Premier League); a liga não oficial de "
                      "1953 a 1961 não entra; 1990/91 não houve (Guerra do Golfo)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "KUW", "nome": "Kuwait", "confederacao": "AFC"}])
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
