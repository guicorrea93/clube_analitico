"""Monta o pacote do Campeonato Catariano (qat-1) em data/coleta/qat-1/pacote/.

- Edições: as 62 temporadas de 1963/64 a 2025/26 da lista de campeões da RSSSF (campeoes.py; escopo aprovado pelo
  Guilherme em 02/12/2026): 1963/64 a 1971/72 não oficiais (`oficial` = "não", com o campeão), 1972/73 em diante
  oficiais; 1974/75 sem campeonato (sem edição). O vice é o 2º da tabela da RSSSF (ou o perdedor do desempate do
  título de 1979/80); sem a página da temporada, só o campeão.
- Jogos: da RSSSF até 2007/08 (1996/97 em parte, 1998/99 em diante completos) e do ogol de 2008/09 em diante (a RSSSF
  completa os jogos que faltam no ogol, vale no "awd" e confere os placares). Jogos de desempate da RSSSF: o do título
  de 1979/80 e o do rebaixamento de 2010/11 (fases próprias); a repescagem contra a 2ª divisão fica de fora.
- Pendência de fonte de 25/12/2026: em 2010/11 a data e a hora do site da liga (qsl.qa; o ogol dá a data da rodada;
  datas_qsl); em 2011/12 o transfermarkt e o qsl.qa como 2ª fonte (um mando e uma data em JOGO_CORRIGE); autores dos
  gols do transfermarkt de 2011/12 em diante (autores_tm); artilheiros publicados pela RSSSF e pelo qsl.qa (artilheiro).
- Artilheiro (D-324, 02/01/2027): a lista do qsl.qa e a soma dos gols com autor só ficam com a 2ª fonte do jogador (a
  soma conferida, a qattops.html da RSSSF ou a tabela da página da liga na Wikipédia en) escrita na coluna fonte.
- Datas (D-228, 25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Nov 25,26]"; 1996/97, 1998/99 e
  1999/00) fica sem data, com "data entre ... (a página dá só o intervalo)" na observação (d228).
- D-259 (bloco de 30/12/2026): o Al-Rayyan x Al-Wakrah de 2021/22, suspenso em 08/01/2022 e completado em 10/01/2022, é um
  jogo só, com o placar final e a data do início (explicacoes.SUSPENSO).
- Classificação: a tabela final da RSSSF, com o campeão e o vice em cima e a ordem do desempate do rebaixamento.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; RSSSF x ogol nos placares.

Uso: python coleta/qat-1/importar.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_qat import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO_DIFERENTE, ARTILHEIRO_IGUAL, ARTILHEIRO_PUBLICADO, AWD, DATA_INCERTA,  # noqa: E402
                         DATA_QSL, JOGO_CORRIGE, NOMES_JOGADOR, OBS_CLASSIFICACAO, SEM_ARTILHEIRO, SUSPENSO, TABELA_RSSSF)
HORA_QSL = (2011, 2012)   # temporadas com a hora e o estádio do site da liga em cada jogo (QAT1-011)

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "qat-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1, "Desempate do rebaixamento": 2}
TEXTO_TEMPORADA: dict[int, str] = {}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["gm"] is None or j["fase"] != "Liga":
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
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
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto (o par se repete nos três turnos de
    2004/05 a 2008/09); cada jogo de b casa uma vez só."""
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
    fim = of["fim"]
    r = {"of": of, "fim": fim, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "pv": None, "esperados": None, "formato": "", "n": 0, "vice": None}
    if fim in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[fim])
    if fim in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[fim])
    tabs = F.rsssf_tabelas(fim)
    tab = tabs[0] if tabs else []
    r["n"] = len(tab) if len(tab) > 2 else 0   # 1993/94: a RSSSF só dá os dois primeiros
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    rj = F.rsssf_jogos(fim)
    extra = [j for j in rj if j["fase"] != "Liga"]   # desempates
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(fim)
    if tab and all(x["jogos"] for x in tab) and len(tab) > 2:
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    esperados = r["esperados"]
    if fim >= 2009 and og:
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
    elif rj or extra:
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
    else:
        liga = []
    for o in F.ogol_sem_placar(fim):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((fim, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA":
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # correções com prova (explicacoes.py)
    for j in liga:
        if j["fonte"] == "RSSSF" and (fim, j["data"], j["mandante"], j["visitante"]) in DATA_INCERTA:   # D-246
            j["obs"].append(f"data incerta (a página: {j['data'][8:]}/{j['data'][5:7]}?)")
        if j["fonte"] != "ogol":
            continue
        c = JOGO_CORRIGE.get((fim, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data", "hora", "data_ordem")}
            # só a hora (ou a data_ordem) não trava o placar e a data das conferências de baixo
            j.update(muda, corrigido=bool(set(muda) - {"hora", "data_ordem"}))
            # nota da edição com o jogo como ficou (mandante e data depois da correção) e sem o "corrigido:" (RC5-615)
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data'][8:]}/{j['data'][5:7]}/{j['data'][:4]}): "
                            + ("" if muda else "divergência: ") + c["motivo"])
            j["obs"].append(("" if muda else "divergência: ") + c["motivo"])
        d = AWD.get((fim, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    # (o alvo é o jogo do par com a data mais perto, e nenhum quando o próprio jogo da RSSSF está nos jogos: QAT1-002, o
    # Al-Sadd 2-0 Al-Khor de 17/10/2003 tinha virado o 3-0 awd de 05/02/2004)
    for x in (x for x in rj if x["awd"]):
        par = [j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])]
        if any(j is x for j in par):
            continue
        alvo = casar([x], par).get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol e a RSSSF discordam, fica o placar que fecha a tabela da RSSSF
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None}
    idx = casar(liga, rj)
    if r["fonte_jogos"] == "ogol" and rj and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado
            trocou = False
            for j in liga:
                x = idx.get(id(j))
                if x and j["fonte"] == "ogol" and not j.get("awd") and not j.get("corrigido") and (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da RSSSF ({x['gm']}-{x['gv']}; o ogol dá {antes[0]}-{antes[1]}): a tabela da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da RSSSF (o ogol dá {antes[0]}-{antes[1]})")
                    else:
                        j["gm"], j["gv"] = antes
    if fim in DATA_QSL and r["fonte_jogos"] == "ogol":   # 2010/11: data e hora do site da liga (pendência de 25/12/2026)
        datas_qsl(fim, liga, r)
    # data da RSSSF nos jogos do ogol quando difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada; sem transfermarkt no Catar
    if r["fonte_jogos"] == "ogol":
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"]:
                continue
            fora = not (f"{fim - 1}-07-01" <= j["data"] <= f"{fim}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og:
        outro = casar(liga, rj if r["fonte_jogos"] == "ogol" else og)
        nome = "RSSSF" if r["fonte_jogos"] == "ogol" else "ogol"
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({nome} {x['gm']}-{x['gv']})")
        r["conf"][nome] = (ok, dif)
    # a RSSSF às vezes repete o mandante nos dois jogos do par (no Catar muitos clubes dividem estádio): sem outra fonte
    # nesses anos, o mando desses jogos fica como na página, com o aviso
    if r["fonte_jogos"] == "RSSSF" and esperados and r["n"]:
        voltas = round(esperados * 2 / (r["n"] * (r["n"] - 1)))
        por_par = Counter((j["mandante"], j["visitante"]) for j in liga)
        rep = sum(1 for k, v in por_par.items() if v > (voltas + 1) // 2)
        if rep:
            r["obs"].append(f"a RSSSF repete o mandante em {rep} confronto(s) (mais jogos em casa do que os turnos permitem): "
                            "o mando desses jogos não é confiável")
    liga += extra
    if fim in HORA_QSL and r["fonte_jogos"] == "ogol":   # hora e estádio do site da liga (QAT1-011)
        hora_qsl(fim, liga, r)
    # autores (RSSSF)
    for j in liga:
        if j["fonte"] == "RSSSF" and j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j, fim)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # autores do transfermarkt (2011/12 em diante): só quando os gols da rodada somam o placar do pacote, lado a lado
    tmg = F.tm_gols(fim)
    if tmg:
        sem = [j for j in liga if j["fase"] == "Liga" and not j["gols"] and j["gm"] is not None]
        idx_tm = casar(sem, tmg)
        ok = 0
        for j in sem:
            t = idx_tm.get(id(j))
            if t and not j.get("awd"):
                j["gols"] = autores_tm(j, t)
                ok += bool(j["gols"]) or (j["gm"] + j["gv"] == 0 and (t["gm"], t["gv"]) == (0, 0))
        r["obs"].append(f"autores dos gols do transfermarkt (rodadas): {ok} dos {len(sem)} jogos casados com os gols "
                        "somando o placar")
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    d228(liga, r)
    for j in liga:   # D-259: suspenso e completado depois (explicacoes.SUSPENSO); a data do fim fica só por dentro (ids)
        s_ = SUSPENSO.get((fim, j["data"], j["mandante"], j["visitante"]))
        if s_:
            ini, mi = s_
            hora, j["data_saida"], j["hora"] = j.get("hora"), ini, None
            j["obs"].append(f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} (aos {mi}') e completado em "
                            f"{j['data'][8:]}/{j['data'][5:7]}/{j['data'][:4]}"
                            + (f"; a hora do ogol ({hora}) é a do recomeço" if hora else ""))
    for j in liga:   # "[later]" (QAT1-007): sem data no pacote; a data de cima fica só por dentro (ordem dos jogos)
        if j["fonte"] == "RSSSF" and j.get("later"):
            j["data_saida"] = None
            j["obs"].append(f"data desconhecida (a página: later, depois de {j['later'][8:]}/{j['later'][5:7]}/{j['later'][:4]})")
    r["clf"], r["pub"] = classificacao(fim, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(fim, r)
    return r


def d228(liga: list[dict], r: dict) -> None:
    """D-228 (25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Nov 25,26]", "Round 1 [Dec 31, Jan 1]";
    1996/97, 1998/99 e 1999/00) fica sem data no pacote, com "data entre ... (a página dá só o intervalo)" na observação.
    Nenhuma outra fonte tem esses anos (o ogol começa em 2008/09 com os jogos; o qsl.qa e o transfermarkt, depois). O 1º
    dia fica só por dentro (ordem dos jogos: os ids não mudam)."""
    n = 0
    for j in liga:
        if j.get("entre") and j["fonte"] == "RSSSF":
            j["data_saida"] = None
            j["obs"].append(F.ler_rsssf.entre(*j["entre"]))
            n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação "
                        "(a página não dá o dia do jogo; D-228)")


def autores_tm(j: dict, t: dict) -> list[dict]:
    """Os gols do "Course of play" do transfermarkt (baixar_tm_gols.py): o lado de cada gol pelo placar depois dele
    (também no gol contra, que fica com o clube que ganhou o gol, tipo "contra"); minuto "0'" = desconhecido. Vazio se o
    placar do transfermarkt não é o do pacote ou se os gols não chegam a ele, um a um."""
    if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
        return []
    gols, antes = [], (0, 0)
    for l in t["lances"]:
        if not l["placar"]:   # cartão, pênalti perdido
            continue
        p = tuple(l["placar"])
        if p == (antes[0] + 1, antes[1]):
            lado = 0
        elif p == (antes[0], antes[1] + 1):
            lado = 1
        else:
            return []
        antes = p
        tipo = l["tipo"].lower()
        if not l["jogador"] or tipo not in ("goal", "penalty goal", "own goal"):
            return []
        gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": l["jogador"],
                     "minuto": l["minuto"] or None, "acrescimo": l["acrescimo"] if l["minuto"] else None,
                     "tipo": {"goal": "normal", "penalty goal": "penalti", "own goal": "contra"}[tipo], "fonte": "transfermarkt"})
    return gols if antes == (j["gm"], j["gv"]) else []


def datas_qsl(fim: int, liga: list[dict], r: dict) -> None:
    """Data e hora do site da liga (qsl.qa) onde o ogol só dá a da rodada (DATA_QSL): até 3 dias da do ogol e sem o
    qsl.qa pôr o mesmo clube em dois jogos a menos de 2 dias; senão fica a do ogol, com a do qsl.qa na observação."""
    q = F.qsl_jogos(fim)
    dia = date.fromisoformat
    por_clube = defaultdict(list)
    for x in q:
        for c in (x["mandante"], x["visitante"]):
            por_clube[c].append(x)
    ruins = set()
    for xs in por_clube.values():
        xs = sorted(xs, key=lambda x: x["data"])
        for a, b in zip(xs, xs[1:]):
            if (dia(b["data"]) - dia(a["data"])).days < 2:
                ruins |= {id(a), id(b)}
    jogos = [j for j in liga if j["fase"] == "Liga"]
    idx = casar(jogos, q)
    trocadas, ficaram = 0, []
    for j in jogos:
        x = idx.get(id(j))
        if not x or x["data"] == j["data"]:
            continue
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            j["obs"].append(f"o qsl.qa dá {x['gm']}-{x['gv']}")
            continue
        if abs((dia(x["data"]) - dia(j["data"])).days) <= 3 and id(x) not in ruins:
            j["obs"].append(f"data e hora do qsl.qa (o ogol dá {j['data']}, a da rodada)")
            j["data"], j["hora"] = x["data"], x["hora"]
            trocadas += 1
        else:
            por = "o qsl.qa põe o mesmo clube em dois jogos no mesmo dia" if id(x) in ruins else "jogo adiado?"
            j["obs"].append(f"o qsl.qa dá {x['data']} ({por}): fica a do ogol")
            ficaram.append(f"{j['mandante']} x {j['visitante']} (ogol {j['data']}, qsl.qa {x['data']})")
    r["obs"].append(f"{trocadas} datas do site da liga (qsl.qa) no lugar das do ogol; " + DATA_QSL[fim] +
                    (f"; ficam as do ogol: {'; '.join(ficaram)}" if ficaram else ""))


def hora_qsl(fim: int, liga: list[dict], r: dict) -> None:
    """QAT1-011: a hora local e o estádio do site da liga (qsl.qa) em cada jogo com a mesma data e o mesmo placar (o ogol
    só tem a hora de parte dos jogos, e às vezes a de outro jogo do dia); a hora diferente do ogol fica na observação."""
    q = F.qsl_jogos(fim)
    idx = casar(liga, q)
    n = muda = 0
    for j in liga:
        x = idx.get(id(j))
        if not x or x["data"] != j["data"] or (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            continue
        n += 1
        if x["hora"] and j["hora"] and x["hora"] != j["hora"]:
            j["obs"].append(f"hora do qsl.qa (o ogol dá {j['hora']})")
            muda += 1
        j["hora"] = x["hora"] or j["hora"]
        j["estadio"] = x["estadio"] or j["estadio"]
    r["obs"].append(f"hora e estádio do site da liga (qsl.qa) em {n} jogos (com a mesma data e o mesmo placar; em {muda} a "
                    "hora do ogol era outra)")


def _tokens(s: str) -> list[str]:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return [t for t in re.split(r"[^a-z]+", s) if len(t) >= 3]


def mesmo_jogador(a: str, b: str) -> bool:
    """O mesmo jogador em duas grafias (D-324): um nome igual ou quase igual fora do 1º nome dos dois ("Younus Mahmoud
    Khalaf"/"Younis Mahmoud", "Rachid Rouki"/"Rachid Rokki", "Evraldo De Pereira (Cabore)"/"Caboré")."""
    ta, tb = _tokens(a), _tokens(b)
    for i, x in enumerate(ta):
        for k, y in enumerate(tb):
            if i == 0 and k == 0 and len(ta) > 1 and len(tb) > 1:
                continue
            if x == y or (len(x) >= 5 and SequenceMatcher(None, x, y).ratio() >= 0.8):
                return True
    return False


def _celula(c: str) -> str:
    """O conteúdo da célula da tabela da Wikipédia, sem os atributos ('rowspan="2" | x', '| x')."""
    return re.sub(r'^\s*(?:[a-z]+="[^"]*"\s*)*\|(?!\|)', "", c).strip() if not c.lstrip().startswith(("[[", "{{")) else c.strip()


def en_lista_artilheiros() -> dict[str, tuple[list[str], int]]:
    """A tabela "Top goalscorers" da página da liga na Wikipédia en (wikipedia/en_qsl.txt; as células com rowspan valem
    para as linhas de baixo): temporada -> ([jogadores], gols)."""
    t = (DADOS / "wikipedia" / "en_qsl.txt").read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):]
    t = t[:t.index("\n|}")]
    pend, saida = {}, {}
    for bloco in t.split("\n|-")[1:]:
        linhas = [ln for ln in bloco.split("\n")[1:] if ln.startswith("|")]
        if not linhas:
            continue
        pedacos = [p_ for ln in linhas for p_ in ln[1:].lstrip("|").split("||")]
        m = re.search(r"'''(\d{4})[–-](\d{2})'''", pedacos[0])
        if not m:
            continue
        cels, it = [], iter(pedacos[1:])
        for col in range(4):   # bandeira, jogador, clube, gols
            if pend.get(col, (0, ""))[0] > 0:
                pend[col] = (pend[col][0] - 1, pend[col][1])
                cels.append(pend[col][1])
                continue
            c = next(it, "")
            n = re.match(r'\s*rowspan="(\d+)"', c)
            c = _celula(c)
            if n:
                pend[col] = (int(n.group(1)) - 1, c)
            cels.append(c)
        g = re.findall(r"\d+", cels[3])
        nomes = [x.split("|")[-1] for x in re.findall(r"\[\[([^\]]+)\]\]", cels[1])]
        if g and nomes:
            saida[f"{m.group(1)}/{m.group(2)}"] = (nomes, int(g[-1]))
    return saida


def qattops() -> dict[str, list[tuple[str, str, int]]]:
    """A lista de artilheiros da RSSSF (rsssf/qattops.html, até 2003/04): temporada -> [(jogador, clube da página, gols)]."""
    t = re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "qattops.html").read_text(encoding="latin-1"))
    saida = defaultdict(list)
    for ln in t.split("\n"):
        m = re.match(r"^(\d{4}/\d{2})\s+(\S.*?)(?:\s*\([^)]*\))?\s{2,}(\S.*?)\s+(\d+)\s*$", ln.replace("\t", "  "))
        if m:
            saida[m.group(1)].append((m.group(2).strip(), m.group(3).strip(), int(m.group(4))))
    return dict(saida)


EN_LISTA, QATTOPS = en_lista_artilheiros(), qattops()

def artilheiro(r: dict) -> tuple[list[dict], str]:
    """Os artilheiros da edição e a nota para a observação. De 2008/09 em diante, a lista oficial do qsl.qa (com o nome
    do jogador como no transfermarkt quando o artilheiro do clube na soma dos gols com autor tem até 2 gols de diferença;
    a soma diferente fica na nota). Antes: a soma dos gols com autor (ao menos 95% dos gols com autor; o publicado
    diferente em ARTILHEIRO_DIFERENTE) ou, sem ela, o publicado pela RSSSF (ARTILHEIRO_PUBLICADO).
    D-324 (02/01/2027): a lista do qsl.qa e a soma só ficam com uma 2ª fonte que dê o mesmo jogador (a soma conferida, a
    lista da RSSSF, qattops.html, ou a tabela da página da liga na Wikipédia en, EN_LISTA), escrita na coluna fonte; com
    o mesmo número, as duas; com outro número, a D-253 (o da lista oficial, ou o da soma); uma fonte só sai, com a nota."""
    tp, fim = r["of"]["temporada"], r["fim"]
    gols_ed = sum((j["gm"] or 0) + (j["gv"] or 0) for j in r["jogos"])
    com = sum(len(j["gols"]) for j in r["jogos"])
    soma = []
    if gols_ed and com >= 0.95 * gols_ed:
        por = defaultdict(Counter)
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["tipo"] != "contra":
                    por[g["jogador"]][g["clube"]] += 1
        soma = sorted(((p_, c.most_common(1)[0][0], sum(c.values())) for p_, c in por.items()), key=lambda x: -x[2])
    nota = ARTILHEIRO_DIFERENTE.get(tp, "")
    qsl = F.qsl_arquivo(fim)
    conferida = bool(soma) and bool(r["esperados"]) and len(r["jogos"]) >= r["esperados"]   # D-324: todos os jogos
    en = EN_LISTA.get(tp)
    rot_en = "a Wikipédia en (tabela da página da liga)"
    rot_soma = f"a soma dos gols com autor ({com} de {gols_ed})"
    if qsl and qsl["artilheiros"]:
        topo = max(x["gols"] for x in qsl["artilheiros"])
        linhas, fora = [], []
        for x in (x for x in qsl["artilheiros"] if x["gols"] == topo):
            nome = x["jogador"]
            do_clube = [s_ for s_ in soma if s_[1] == x["clube"]]
            if do_clube and abs(do_clube[0][2] - topo) <= 2:
                nome = do_clube[0][0]
            bate, outro = [], []   # D-324: a 2ª fonte do jogador (e o número dela)
            g_soma = next((n for p_, c, n in soma if c == x["clube"] and (mesmo_jogador(p_, nome) or
                                                                           mesmo_jogador(p_, x["jogador"]))), None)
            if conferida and g_soma is not None:
                (bate if g_soma == topo else outro).append((rot_soma, g_soma))
            if en and any(mesmo_jogador(n_, nome) or mesmo_jogador(n_, x["jogador"]) for n_ in en[0]):
                (bate if en[1] == topo else outro).append((rot_en, en[1]))
            if not bate and not outro:
                fora.append(f"{x['jogador']} ({x['clube']}) {topo}")
                continue
            linhas.append({"temporada": tp, "jogador": nome, "clube": x["clube"], "gols": topo,
                           "fonte": f"qsl.qa (arquivo {fim - 1}/{fim}, lista oficial)" + (f"; nome do transfermarkt ({x['jogador']} no qsl.qa)" if nome != x["jogador"] else "")
                           + ("; confere com " + " e ".join(r_ for r_, _ in bate) if bate else "")
                           + "".join(f"; {r_} dá o mesmo jogador com {g_}" for r_, g_ in outro)
                           + ("" if bate else " (D-253: fica o número da lista oficial)")})
        if fora:   # D-324: só a lista oficial dá o jogador
            nota = "; ".join(x for x in (nota, "fora do artilheiros.csv (D-324: só o qsl.qa dá o jogador): " + ", ".join(fora)) if x)
        if soma:
            topo_s = soma[0][2]
            lider = [s_ for s_ in soma if s_[2] == topo_s]
            if sorted((c, n) for _, c, n in lider) != sorted((l["clube"], l["gols"]) for l in linhas):
                nota = "; ".join(x for x in (nota, "a soma dos gols com autor do transfermarkt (" + f"{com} de {gols_ed}" + ") dá "
                                 + ", ".join(f"{p_} ({c}) com {n}" for p_, c, n in lider)) if x)
        return linhas, (f"artilheiro: {nota}" if nota else "")
    if soma:
        topo_s = soma[0][2]
        if tp in SEM_ARTILHEIRO:   # D-75: a soma e a fonte publicada não se conferem (QAT1-004)
            lider = ", ".join(f"o {p_} ({c}) com {n}" for p_, c, n in soma if n == topo_s)
            return [], (f"artilheiro: sem artilheiro (D-75: nenhuma fonte confere com outra): a soma dos gols com autor "
                        f"({com} de {gols_ed}) dá {lider}; {SEM_ARTILHEIRO[tp]}")
        linhas, fora = [], []
        for p_, c, n in (x for x in soma if x[2] == topo_s):   # D-324: a 2ª fonte da soma
            bate, outro = [], []
            for rot, lst in (("a lista da RSSSF (qattops.html)", QATTOPS.get(tp, [])),
                             (rot_en, [(n_, "", en[1]) for n_ in en[0]] if en else [])):
                g_ = next((g_ for n_, _, g_ in lst if mesmo_jogador(n_, p_)), None)
                if g_ is not None:
                    (bate if g_ == n else outro).append((rot, g_))
            if not conferida or not (bate or outro):
                fora.append(f"{p_} ({c}) {n}")
                continue
            igual = f"; {ARTILHEIRO_IGUAL[tp]}" if tp in ARTILHEIRO_IGUAL else \
                ("; igual " + " e ".join("à " + r_[2:] for r_, _ in bate) if bate else "")
            linhas.append({"temporada": tp, "jogador": p_, "clube": c, "gols": n,
                           "fonte": f"soma dos gols com autor ({com} de {gols_ed}){igual}" +
                                    "".join(f"; {r_} dá o mesmo jogador com {g_}" for r_, g_ in outro) +
                                    ("" if bate else " (D-253: fica o número da soma)")})
        if fora:
            nota = "; ".join(x for x in (nota, "fora do artilheiros.csv (D-324: só a soma dos gols com autor"
                                         + ("" if conferida else ", sem todos os jogos") + "): " + ", ".join(fora)) if x)
        return linhas, (f"artilheiro: {nota}" if nota else "")
    if tp in ARTILHEIRO_PUBLICADO:
        fonte, lista, conf = ARTILHEIRO_PUBLICADO[tp]
        return [{"temporada": tp, "jogador": n_, "clube": c, "gols": g, "fonte": f"{fonte}; {conf}"} for n_, c, g in lista], ""
    return [], ""


def nome_jogador(nome: str, clube_: str) -> str:
    """O nome do autor do gol da RSSSF: o apelido entre aspas vai para parênteses (QAT1-006: 'Jose Carlos Pedro "Kalou"'
    -> "Jose Carlos Pedro (Kalou)"; 'Calo" Carlos Pedro Silva Morais', com a 1ª aspa comida pelo leitor -> "Carlos Pedro
    Silva Morais (Calo)") e a grafia do mesmo jogador no clube vira uma só (NOMES_JOGADOR, QAT1-005)."""
    nome = re.sub(r"\s+", " ", nome).strip(" .,'")
    m = re.fullmatch(r'(.*?)\s*"([^"]+)"\s*(.*)', nome) or re.fullmatch(r'()([^"\s]+)"\s+(.+)', nome)
    if m:
        nome = f"{' '.join(x for x in (m.group(1), m.group(3)) if x)} ({m.group(2)})"
    return NOMES_JOGADOR.get((clube_, nome), nome)


AUTORES_SEM_MINUTO = (1997,)   # QAT1-012: 1996/97, autores sem minuto ("M Kubeiyisi (2), Alberto; J Jaber")


def sem_minuto(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"A Sol (2), Y Nazmi; N Ghareeb" -> ([("A Sol", None, "normal") x2, ("Y Nazmi", ...)], [("N Ghareeb", ...)]): os
    autores sem minuto, "(2)" = dois gols; None quando não soma o placar ou quando há minuto."""
    s = texto_.strip().strip("[]")
    if re.search(r"\d+\s*'|\d{2}", s):
        return None
    lados = s.split(";") if ";" in s else ([s, ""] if gm else ["", s])
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for parte in (p_.strip() for p_ in lado.split(",") if p_.strip()):
            m = re.fullmatch(r"([A-Za-z'][A-Za-z' .-]*?)\s*(?:\((\d)\))?\s*(?:\((pen|og)\))?", parte)
            if not m:
                return None
            tipo = {"pen": "penalti", "og": "contra"}.get(m.group(3) or "", "normal")
            gols += [(m.group(1), None, tipo)] * int(m.group(2) or 1)
        saida.append(gols)
    return (saida[0], saida[1]) if (len(saida[0]), len(saida[1])) == (gm, gv) else None


def autores(j: dict, fim: int | None = None) -> tuple[list[dict], str]:
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if fim in AUTORES_SEM_MINUTO and (not a or sum(map(len, a)) != j["gm"] + j["gv"]):
        a = sem_minuto(j["autores"], j["gm"], j["gv"]) or a
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": nome_jogador(nome, lados[i]), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(fim: int, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp = of["campeao"]
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF (qat{fim}: {x['secao'][:40]})"} for x in tab]
    obs_linha = {}
    ordem = list(tab)
    titulo = next((j for j in liga if j["fase"] == "Desempate do título"), None)
    rebaixa = next((j for j in liga if j["fase"] == "Desempate do rebaixamento"), None)
    if titulo:   # 1979/80: sem tabela, só o jogo de desempate
        v = vencedor(titulo)
        perdeu = titulo["visitante"] if v == titulo["mandante"] else titulo["mandante"]
        if not ordem:
            ordem = [{"clube": c, "pos": i, "jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                      "pontos": None, "obs": ""} for i, c in enumerate((v, perdeu), 1)]
        obs_linha[v] = obs_linha[perdeu] = "empatados em pontos; título decidido no jogo de desempate"
        r["obs"].append("os dois primeiros empataram em pontos e o título foi decidido num jogo de desempate; a RSSSF não "
                        "tem a tabela")
    if rebaixa:   # 2010/11: os dois últimos empatados; o perdedor cai
        v = vencedor(rebaixa)
        perdeu = rebaixa["visitante"] if v == rebaixa["mandante"] else rebaixa["mandante"]
        pos = {x["clube"]: i for i, x in enumerate(ordem)}
        a, b = sorted((pos[v], pos[perdeu]))
        ordem[a], ordem[b] = next(x for x in ordem if x["clube"] == v), next(x for x in ordem if x["clube"] == perdeu)
        r["obs"].append(f"{v} e {perdeu} empataram em pontos no fim da tabela e jogaram o desempate do rebaixamento "
                        f"({rebaixa['mandante']} {rebaixa['gm']}-{rebaixa['gv']} {rebaixa['visitante']}); o {perdeu} caiu")
        obs_linha[v] = "empatado em pontos com o " + perdeu + "; venceu o jogo de desempate do rebaixamento"
        obs_linha[perdeu] = "empatado em pontos com o " + v + "; perdeu o jogo de desempate do rebaixamento e caiu"
    playoff = {p_["caiu"]: p_ for p_ in F.rsssf_playoff(fim)}   # QAT1-001: caiu na repescagem contra a 2ª divisão
    for c, p_ in playoff.items():
        d = p_["data"]
        obs_linha[c] = (f"perdeu o playoff contra o {p_['subiu']} (2ª divisão), "
                        f"{p_['gm'] if p_['mandante'] == c else p_['gv']}-{p_['gv'] if p_['mandante'] == c else p_['gm']}"
                        + (f" em {d[8:]}/{d[5:7]}/{d[:4]}" if d else "") + " (RSSSF)")
        r["obs"].append(f"o {c} perdeu a repescagem contra o {p_['subiu']} (2ª divisão; {p_['mandante']} {p_['gm']}-{p_['gv']} "
                        f"{p_['visitante']}) e caiu")
    if not ordem and camp:   # sem a página da temporada: só o campeão
        ordem = [{"clube": camp, "pos": 1, "jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                  "pontos": None, "obs": ""}]
        obs_linha[camp] = "só o campeão (a RSSSF não tem a tabela da temporada)"
    if camp and ordem and ordem[0]["clube"] != camp:
        ordem = sorted(ordem, key=lambda x: x["clube"] != camp)
    r["vice"] = ordem[1]["clube"] if len(ordem) > 1 else None
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = (re.search(r"(?i)relegat", x.get("obs") or "") and not re.search(r"(?i)playoff", x.get("obs") or "")) or \
            (rebaixa is not None and "caiu" in obs_linha.get(x["clube"], "")) or x["clube"] in playoff
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": "RSSSF" if tab or titulo else "lista de campeões (RSSSF)",
                    "observacao": "; ".join(o for o in (obs_linha.get(x["clube"], ""), OBS_CLASSIFICACAO.get((fim, x["clube"]), ""))
                                            if o)})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))
    return saida


def formato(fim: int, r: dict) -> str:
    if not r["pub"] and not r["jogos"]:
        return "sem tabela nem jogos: só o campeão"
    if not r["pub"]:
        return "pontos corridos (sem a tabela: só o jogo de desempate do título)"
    if not r["n"]:
        return "pontos corridos (sem jogos; a RSSSF só dá os dois primeiros da tabela)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    if r["esperados"] and r["n"] and r["esperados"] > r["n"] * (r["n"] - 1):
        s += f", {r['esperados'] * 2 // r['n']} rodadas (três turnos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(fim: int) -> str:
    return "Qatar Stars League" if fim >= 2010 else "Qatar League"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    res = [edicao(o) for o in lista() if not so or o["fim"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, fim, tp = r["of"], r["fim"], r["of"]["temporada"]
        obs = ([] if of["oficial"] else ["campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)"]) + r["obs"]
        arts, nota_art = artilheiro(r)
        if nota_art:
            obs.append(nota_art)
        ed_l.append({"temporada": tp, "ano_inicio": fim - 1, "ano_fim": fim, "nome_oficial": f"{nome_oficial(fim)} {tp}",
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": r["vice"] or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               ("; tabela: RSSSF" if r["pub"] else ""),
                     "observacao": "; ".join(obs), "oficial": "sim" if of["oficial"] else "não"})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        # data_ordem: a data de antes de uma correção, só para a ordem (o partida_id não muda; JOGO_CORRIGE)
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j.get("data_ordem") or j["data"] or "",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{fim}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j.get("data_saida", j["data"]),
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
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], fim))
        ar_l += arts
        n_liga = sum(1 for j in jogos if j["fase"] == "Liga")
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for arq in sorted((DADOS / "ogol").glob("[0-9]*.json")):
        fim = int(arq.stem)
        for o in json.loads(arq.read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm, fim):
                    nomes_fonte[clube(nm, fim)]["ogol"].add((nm, fim))
    cl_l = []
    for c in sorted(usados):
        cidade, municipio = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos in sorted(por.items(), key=lambda x: min(x[1])):
                partes.append(f"{fonte}:{nm}:{min(anos) if min(anos) == max(anos) else f'{min(anos)}-{max(anos)}'}")
        cl_l.append({"clube": c, "regiao": municipio, "cidade": cidade, "pais": "QAT", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "qat-1", "nome": "Campeonato Catariano", "nome_curto": "Catariano", "tipo": "liga", "nivel": 1,
        "pais": "QAT", "pais_nome": "Catar", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Catariano",
        "menu_painel": "Catar · 1ª divisão", "do_painel": "do Campeonato Catariano", "o_painel": "o Campeonato Catariano",
        "observacao": "Qatar League (1963/64 em diante; não oficial até 1971/72) e Qatar Stars League (2009/10 em diante)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "QAT", "nome": "Catar", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao", "oficial"], ed_l)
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
        print(r["of"]["temporada"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["of"]["temporada"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
