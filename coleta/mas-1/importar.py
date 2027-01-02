"""Monta o pacote do Campeonato Malaio (mas-1) em data/coleta/mas-1/pacote/.

- Edições: as 44 temporadas da liga de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026; 1979 a 1981, a
  fase de classificação da Malaysia Cup sem campeão, ficam de fora), com o campeão, o vice e o 3º da lista da RSSSF
  (campeoes.py). A temporada é a escrita ("1982", "2005/06").
- Jogos: da RSSSF até 2008 e de 2011 em diante onde o ogol não tem (muitas temporadas antigas em parte ou sem jogos) e do
  ogol em 2009, 2010 e de 2013 a 2024/25 (a RSSSF completa os jogos que faltam no ogol e confere os placares; a data da
  RSSSF entra quando a do ogol é a do dia seguinte). A liga nunca teve mata-mata (o da página é da Malaysia Cup).
  Em 1987 e 1989, os jogos do arquivo malaysiafootball-dimos (ler_dimos.py), que refazem a tabela de todos os clubes
  (decisão D-98; nas outras temporadas de 1986 a 1992 eles não fecham e ficam de fora, com a nota).
- Classificação: a tabela da RSSSF; quando ela só tem os pontos, as vitórias, empates, derrotas e gols da Wikipédia
  (1989, 1990, 1993) ou do arquivo dimos (1987), com os pontos, a ordem e as notas da RSSSF; o campeão e o vice da lista
  em cima. Correções da revisão de 16/12/2026 (MAS1-001 a MAS1-022) em explicacoes.py, com a prova de cada uma.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol
  nos placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Pendências de fonte de 25/12/2026 (extras.py): 2011 e 2012 com os jogos das matrizes da Wikipédia en e ms (com o
  Soccerway, o transfermarkt e as caixas de jogo da ms), que refazem a tabela da RSSSF nos 14 clubes; autores dos gols
  e público do transfermarkt por rodada (2016 a 2025/26) e das caixas da Wikipédia ms (2009, 2012, 2016); 2005 conferido
  com o calendário do transfermarkt. D-228: jogo de rodada com vários dias na RSSSF (1997, 1998, 1999) vai sem data, com
  "data entre ..." na observação; o 1º dia só ordena os jogos (os ids não mudam). D-259 (30/12/2026): os 3 jogos
  suspensos e completados depois do minuto em que pararam (2023 e 2024/25; explicacoes.SUSPENSO) ficam com a data do
  início e a nota; a data do fim só ordena os jogos.

Uso: python coleta/mas-1/importar.py [temporada ...]   (ex.: 1982 2005/06)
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
import extras as E  # noqa: E402
import fontes as F  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_mas import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIROS, AWD, EDICAO_OBS, GRAFIA_AUTOR, JOGO_CORRIGE, LINHA, ORDEM,  # noqa: E402
                         SUSPENSO, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mas-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
TEXTO_TEMPORADA = {
    "1982": "a liga era a fase de classificação da Malaysia Cup; a RSSSF só dá os 3 primeiros e os classificados (4º a 8º) "
            "e não tem os jogos",
    "1994": "a tabela da RSSSF é a de 13/08/1994, com 27 ou 28 jogos de 30 (a temporada não tinha acabado); o campeão é o "
            "da lista (Singapore FA)",
    "1999": "o empate era decidido nos pênaltis, com um ponto a mais para quem ganhava (2 por empate com vitória nos "
            "pênaltis, 1 por empate com derrota); a tabela da RSSSF separa os dois empates (\"2/ 3\")",
    "2020": "temporada interrompida pela covid: 11 rodadas de 22, com a tabela do dia como final (Johor Darul Ta'zim "
            "campeão)",
}
# pontos por vitória das temporadas em que a tabela não tem vitórias e empates (ou tem o ponto da disputa de pênaltis,
# 1999), pela época (revisão de 16/12/2026, MAS1-015): 1986 "NB: 3 points/win" (RSSSF malay86); 1987, a tabela do arquivo
# malaysiafootball-dimos (V/E/D que dão 3 por vitória com os pontos da RSSSF); 1991, 2 por vitória (Wikipédia ms e dimos:
# Johor 18 9 4 5 37-21 22); 1999, 3 e mais 1 ponto para quem ganhava os pênaltis do empate (RSSSF malay99)
PV_EPOCA = {"1986": 3, "1987": 3, "1991": 2, "1999": 3}
# número de clubes quando a tabela não tem todos (1982: a RSSSF dá os 16 participantes, só 3 com a posição; MAS1-015)
NUM_CLUBES = {"1982": 16}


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
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997, quando a RSSSF não tem a página)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"], "obs": "",
             "secao": "tabela da Wikipédia", "conserto": x["conserto"]} for x in F.wiki_tabela(tp)]


def _calc_igual(calc: dict, x: dict) -> bool:
    """A linha da tabela `x` (jogos, v, e, d, gp, gc, pontos; None = a fonte não tem) é a calculada dos jogos?"""
    return bool(calc) and all(x.get(q) is None or calc[k] == x[q] for k, q in (
        ("jogos", "jogos"), ("vitorias", "v"), ("empates", "e"), ("derrotas", "d"), ("gols_pro", "gp"),
        ("gols_contra", "gc"), ("pontos", "pontos")))


def tabela_do_dimos(tp: str, tab: list[dict], r: dict) -> list[dict]:
    """A RSSSF só tem os pontos (1986: os jogos e os pontos; 1987 e 1991: só os pontos) e não há tabela na Wikipédia: as
    vitórias, empates, derrotas e gols vêm da tabela do arquivo malaysiafootball-dimos, quando ela tem os mesmos clubes,
    os mesmos pontos (e jogos) da RSSSF e fecha por dentro (gols pró = gols contra e vitórias = derrotas no total). Decisão
    D-98 (MAS1-D3, MAS1-022): o blog só onde fecha com a RSSSF, com a fonte e um aviso."""
    dt = {clube(x["nome"], tp): x for x in F.ler_dimos.tabela(int(tp))}
    if not dt:
        return tab
    url = F.ler_dimos.URL[int(tp)]
    soma = lambda k: sum(x[k] for x in dt.values())
    mesmos = set(dt) == {x["clube"] for x in tab} and all(
        dt[x["clube"]]["pontos"] == x["pontos"] and x.get("jogos") in (None, dt[x["clube"]]["jogos"]) for x in tab)
    fecha = soma("gp") == soma("gc") and soma("v") == soma("d")
    if not (mesmos and fecha):
        motivo = ("os pontos ou os clubes diferem dos da RSSSF" if not mesmos else
                  f"ela não fecha por dentro (gols pró {soma('gp')} e contra {soma('gc')}, vitórias {soma('v')} e derrotas "
                  f"{soma('d')})")
        r["obs"].append(f"a tabela do arquivo malaysiafootball-dimos ({url}) fica de fora: {motivo} (decisão D-98)")
        return tab
    r["fonte_tabela"] = "RSSSF e arquivo dimos"
    r["obs"].append(f"tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols do arquivo "
                    f"malaysiafootball-dimos ({url}; blog, conferido com os pontos da RSSSF: decisão D-98)")
    return [dict(x, **{k: dt[x["clube"]][k] for k in ("jogos", "v", "e", "d", "gp", "gc")}) for x in tab]


def jogos_do_dimos(tp: str, tab: list[dict], pv: int | None, esperados: int | None, r: dict) -> list[dict]:
    """Os jogos da fase de liga do arquivo malaysiafootball-dimos (1986 a 1992), quando eles são todos os da temporada e
    refazem a tabela de todos os clubes (pontos, e vitórias, empates, derrotas e gols onde a tabela tem). Decisão D-98
    (MAS1-D3, MAS1-022). O que não fecha fica de fora, com a nota."""
    dj = F.dimos_jogos(tp)
    if not dj or not tab or not pv:
        return []
    calc = tabela(dj, pv)
    fecham = sum(_calc_igual(calc.get(x["clube"]), x) for x in tab)
    url = F.ler_dimos.URL[int(tp)]
    if esperados and len(dj) == esperados and fecham == len(tab):
        r["obs"].append(f"jogos do arquivo malaysiafootball-dimos ({url}; blog, decisão D-98): os {len(dj)} jogos refazem a "
                        f"tabela de todos os {len(tab)} clubes")
        return dj
    r["obs"].append(f"o arquivo malaysiafootball-dimos ({url}) tem {len(dj)} jogos da fase de liga" +
                    (f" (de {esperados})" if esperados else "") + f", que refazem a tabela de {fecham} dos {len(tab)} "
                    "clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)")
    return []


def conferir_dimos(liga: list[dict], rj: list[dict], r: dict) -> None:
    """Os jogos conhecidos da RSSSF (1989, "Known Results") contra os do arquivo dimos: placar e mando."""
    if not rj:
        return
    ok = dif = 0
    por_par = defaultdict(list)
    for j in liga:
        por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
    for x in rj:
        cands = por_par.get(frozenset((x["mandante"], x["visitante"])), [])
        j = next((c for c in cands if c["data"] == x["data"]), None)
        if j and (j["mandante"], j["gm"], j["gv"]) == (x["mandante"], x["gm"], x["gv"]):
            ok += 1
            continue
        dif += 1
        alvo = j or (cands[0] if len(cands) == 1 else None)
        txt = f"{x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']} na RSSSF"
        if alvo is not None:
            alvo["obs"].append(f"a RSSSF dá {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']} ({x['data']}); fica o do "
                               "arquivo dimos, com o qual a tabela fecha")
            txt += f" ({alvo['data']} {alvo['mandante']} {alvo['gm']}-{alvo['gv']} {alvo['visitante']} no arquivo dimos)"
        r["difs"].append(txt)
    r["conf"]["RSSSF"] = (ok, dif)
    r["obs"].append(f"{ok} dos {ok + dif} jogos conhecidos da RSSSF iguais no arquivo dimos (data, mando e placar)" +
                    (f"; {dif} diferente(s): fica o do dimos, com o qual a tabela fecha" if dif else ""))


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in EDICAO_OBS:
        r["obs"].append(EDICAO_OBS[tp])
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if not tab or all(x.get("v") is None for x in tab):
        w = tabela_da_wiki(tp)
        wd = {x["clube"]: x for x in w}
        if tab and all(x.get("pontos") is not None for x in tab) and set(wd) == {x["clube"] for x in tab}:
            # a RSSSF tem só os pontos e a Wikipédia tem a tabela dos mesmos clubes (1989, 1990, 1993): ficam os pontos, a
            # ordem e as notas ("Relegated") da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia. O módulo
            # "sports table" da Wikipédia soma 3 por vitória, e em 1990 eram 2 (revisão de 16/12/2026, MAS1-002; antes a
            # tabela inteira era a da Wikipédia, com o campeão Selangor abaixo do Singapore em pontos, e as marcas de queda
            # de 1989 e 1990 ficavam para trás, MAS1-003)
            tab = [dict(x, **{k: wd[x["clube"]][k] for k in ("jogos", "v", "e", "d", "gp", "gc")},
                        conserto=wd[x["clube"]]["conserto"]) for x in tab]
            r["fonte_tabela"] = "RSSSF e Wikipédia"
            r["obs"].append("tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en "
                            "(a RSSSF só tem os pontos)")
        elif w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
        for x in tab:
            if x.get("conserto"):
                r["obs"].append(f"{x['clube']}: {x['conserto']}")
    if tab and all(x.get("v") is None for x in tab) and tp.isdigit() and int(tp) in F.ler_dimos.URL:
        tab = tabela_do_dimos(tp, tab, r)
    r["n"] = NUM_CLUBES.get(tp, len(tab))
    pv = pontos_vitoria(tab) or PV_EPOCA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria); valem para
    # os jogos do ogol e, sem ogol na temporada, para os da RSSSF (2001, MAS1-006)
    for j in (og or rj):
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            if muda.get("mandante") == j["visitante"] and j.get("autores", "").count(";") == 1:   # o mando invertido (MAS1-018):
                a, b = j["autores"].strip().strip("[]").split(";")                               # os autores trocam de lado
                j["autores"] = f"{b.strip()}; {a.strip()}"
            j.update(muda, corrigido=bool(muda), data_fixa="data" in muda)
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    if tab and all(x["jogos"] for x in tab):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    esperados = r["esperados"]
    dimos = [] if og else jogos_do_dimos(tp, tab, pv, esperados, r)
    if dimos:
        liga, r["fonte_jogos"] = dimos, "arquivo dimos"
        conferir_dimos(liga, rj, r)
    elif og:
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
    else:   # 2011 e 2012: as matrizes da Wikipédia en e ms, com as outras fontes (extras.jogos_matriz; só se fecham)
        liga = E.jogos_matriz(tp, tab, pv, r)
        if liga:
            r["fonte_jogos"] = "Wikipédia"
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
    # (2011 e 2012 não têm os jogos na RSSSF: a Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None}
    idx = casar(liga, rj)
    wr = F.wiki_resultados(tp)
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv)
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
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"] or j.get("data_fixa"):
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
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"] or j.get("data_fixa"):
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
    wr = F.wiki_resultados(tp)
    if wr and liga:
        ok = dif = outro = 0
        do_par = defaultdict(list)
        for j in liga:
            do_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
                continue
            # 3 turnos (2005): a matriz tem uma célula por mando, e a célula pode ser a de outro jogo do par (o 2º jogo
            # com o mesmo mando ou, trocado de lado, o do mando inverso). Pendência de fonte de 25/12/2026: o
            # transfermarkt dá os 84 jogos de 2005 iguais aos da RSSSF (data, mando e placar; extras.conferir_tm)
            par = do_par[frozenset((j["mandante"], j["visitante"]))]
            if len(par) > 2 and any(x is not j and ((x["gm"], x["gv"]) if x["mandante"] == j["mandante"] else (x["gv"], x["gm"])) == w
                                    for x in par):
                outro += 1
                continue
            dif += 1
            r["difs"].append(f"{j['data'] or 'sem data'} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
        if outro:
            r["obs"].append(f"a matriz de resultados da Wikipédia en tem uma célula por mando, e a temporada teve 3 turnos: em "
                            f"{outro} jogos a célula é o placar de outro jogo do mesmo par (antes listados como diferenças)")
    liga += extra
    # autores (RSSSF)
    for j in liga:
        if j["fonte"] == "RSSSF" and j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # pendências de fonte de 25/12/2026: autores e público do transfermarkt e da Wikipédia ms (extras.py); 2005 com o
    # calendário do transfermarkt
    E.autores(tp, liga, r)
    E.grafias(tp, liga, r)   # parecer da revisão de 26/12/2026 (RC5-325): um nome só por jogador no clube e temporada
    E.conferir_tm(tp, [j for j in liga if j["fase"] == "Liga"], r)
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv)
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
    n_entre = sum(1 for j in liga if j.get("entre"))
    if n_entre:   # D-228 (25/12/2026)
        r["obs"].append(f"{n_entre} jogos de rodada com vários dias na RSSSF (\"[Apr 5,6]\", \"[23/24.03]\") ficam sem data, com "
                        "\"data entre ...\" na observação (D-228); nenhuma outra fonte dá o dia")
    for j in liga:   # D-259: suspenso e completado depois (explicacoes.SUSPENSO); a data do fim só ordena (o id não muda)
        s_ = SUSPENSO.get((tp, j["data"], j["mandante"], j["visitante"]))
        if s_:
            j.update(data_ordem=j["data"], data=s_[0], hora=None)
            j["obs"].append(s_[1])
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    for g in gols:   # a mesma pessoa com duas grafias na RSSSF (explicacoes.GRAFIA_AUTOR; MAS1-011)
        if g["jogador"] in GRAFIA_AUTOR:
            g["jogador"] = GRAFIA_AUTOR[g["jogador"]][0]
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
    if r["fonte_tabela"] == "RSSSF e Wikipédia":   # MAS1-002
        fonte_pub = lambda x: (f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: pontos e ordem) e Wikipédia (artigo da temporada: "
                               "vitórias, empates, derrotas e gols)")
    elif r["fonte_tabela"] == "RSSSF e arquivo dimos":   # MAS1-022, D-98
        fonte_pub = lambda x: (f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: pontos e ordem) e arquivo malaysiafootball-dimos "
                               f"({F.ler_dimos.URL[int(tp)].rsplit('/', 1)[-1][:-5]}: vitórias, empates, derrotas e gols)")
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for x in tab]
    obs_linha = {c: o["observacao"] for (t, c), o in LINHA.items() if t == tp and o.get("observacao")}
    ordem = list(tab)
    if tp in ORDEM:   # clubes fora de ordem na tabela da RSSSF (explicacoes.ORDEM; MAS1-014)
        pos = {x["clube"]: ORDEM[tp]["pos"].get(x["clube"], x["pos"]) for x in ordem}
        ordem = sorted(ordem, key=lambda x: pos[x["clube"]])
        r["obs"].append(ORDEM[tp]["motivo"])
    topo = [c for c in (camp, vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        linha = LINHA.get((tp, x["clube"]), {})
        if pv and tp != "1999" and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"] \
                and not linha.get("sem_ajuste"):
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        caiu = re.search(r"(?i)relegat", x.get("obs") or "") and not re.search(r"(?i)playoff", x.get("obs") or "")
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        if "situacao" in linha and sit != "campeao":   # queda fora do padrão, com a prova (explicacoes.LINHA; D-18)
            sit = linha["situacao"]
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão e o vice da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp == "2020":
        s += " (interrompida; jogos até a parada)"
    elif r["fonte_jogos"] == "arquivo dimos":   # o aviso da decisão D-98
        s += " (jogos do arquivo malaysiafootball-dimos, um blog, conferidos com a tabela da RSSSF)"
    elif r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def _mesmos_nomes(nossos: list[str], da_lista: list[str]) -> bool:
    """Os mesmos jogadores pelo nome sem acento, pontuação e espaço: iguais, um no fim do outro ("Khalid Jamlus" =
    "Muhamad Khalid Jamlus") ou quase iguais (uma letra trocada: "Chipeta" = "Chepita"; difflib 0,85 ou mais)."""
    import difflib
    import unicodedata

    def ch(n: str) -> str:
        n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
        return re.sub(r"[^a-z]", "", n)

    def igual(x: str, y: str) -> bool:
        return x == y or x.endswith(y) or y.endswith(x) or difflib.SequenceMatcher(None, x, y).ratio() >= 0.85
    a, b = [ch(n) for n in nossos], [ch(n) for n in da_lista]
    return len(a) == len(b) and all(any(igual(x, y) for y in b) for x in a) and all(any(igual(x, y) for x in a) for y in b)


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    a = int(tp[:4])
    nome = ("Liga Malaysia" if a <= 1988 else "Liga Semi-Pro Divisyen 1" if a <= 1993 else "Liga Perdana" if a <= 1997 else
            "Liga Perdana 1" if a <= 2003 else "Malaysia Super League")
    return f"{nome} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    res = [edicao(o) for o in lista() if not so or o["temporada"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j.get("data_ordem") or j["data"] or "",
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
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            if j.get("entre"):   # D-228 (25/12/2026): o 1º dia só ordena os jogos (o id não muda); o pacote fica sem data
                obs.append(F.ler_rsssf.entre(*j["entre"]))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": "" if j.get("entre") else j["data"],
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
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"].startswith("RSSSF") else "wikipedia"].add((p["nome_fonte"], ini))
        # a soma dos autores; onde duas fontes já dão o artilheiro (explicacoes.ARTILHEIROS, D-75), fica o delas: com os
        # autores do transfermarkt (25/12/2026) a soma de 2024/25 dá 31 (3 gols sem autor) e as duas fontes, 32. Sem a
        # soma onde há autores das caixas da Wikipédia ms (2009, 2012, 2016): o mesmo jogador vem com dois nomes ("Francis
        # Doe" e "Francis Doe Forkey", 2012) e a soma não fecha com a lista da própria ms (15 e 15 em 2012)
        da_ms = any(g["fonte"] == "Wikipédia ms" for j in jogos for g in j["gols"])
        if gols_ed and autores_ed >= 0.95 * gols_ed and not da_ms and not any(a["temporada"] == tp for a in ARTILHEIROS):
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                lideres = [(p_, c) for p_, c in por.items() if sum(c.values()) == topo]
                # D-324 (02/01/2027): a soma (conferida) só fica com uma lista que dá o mesmo jogador e o mesmo número:
                # o infobox da temporada na Wikipédia en (outra fonte que a RSSSF, de onde vêm os autores). O nome pode
                # vir escrito de outro jeito ("Phillimon Chepita" na en, "Phillimon Chipeta" na RSSSF, 2003)
                nomes_w, gols_w = F.wiki.artilheiros(tp)
                if gols_w == topo and _mesmos_nomes([p_ for p_, _ in lideres], nomes_w):
                    for p_, c in lideres:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}) e Wikipédia en (infobox "
                                              f"da temporada: {', '.join(nomes_w)}, {gols_w}) (D-324)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(filter(None, [ed_l[-1]["observacao"], (
                        f"artilheiro fora: a soma dos gols com autor ({autores_ed} de {gols_ed}) dá "
                        f"{', '.join(p_ for p_, _ in lideres)} ({topo}) e a Wikipédia en, {', '.join(nomes_w) or 'nada'} "
                        f"({gols_w or '-'}): sem duas fontes iguais, uma fonte só (D-324)")]))
        if not any(a["temporada"] == tp for a in ar_l):   # sem a soma dos autores: o artilheiro de duas fontes (D-75)
            ar_l += [dict(a) for a in ARTILHEIROS if a["temporada"] == tp]
        n_liga = sum(1 for j in jogos if j["fase"] == "Liga")
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = next((x["temporada"] for x in lista() if int(x["temporada"][:4]) == int(e["primeira"][:4])), None)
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
        "slug": "mas-1", "nome": "Campeonato Malaio", "nome_curto": "Malaio", "tipo": "liga", "nivel": 1,
        "pais": "MAS", "pais_nome": "Malásia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Malaio",
        "menu_painel": "Malásia · 1ª divisão", "do_painel": "do Campeonato Malaio", "o_painel": "o Campeonato Malaio",
        "observacao": "Liga Malaysia (1982-1988), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga "
                      "Perdana 1 (1998-2003) e Malaysia Super League (2004 em diante)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "MAS", "nome": "Malásia", "confederacao": "AFC"},
                                                           {"codigo": "SGP", "nome": "Singapura", "confederacao": "AFC"},
                                                           {"codigo": "BRU", "nome": "Brunei", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao"], ed_l)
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
