"""Monta o pacote do Campeonato Tailandês (tha-1) em data/coleta/tha-1/pacote/.

- Edições: as 29 temporadas da liga de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026; a Kor Royal
  Cup de antes fica de fora), com o campeão, o vice e o 3º da lista da Wikipédia (campeoes.py). A temporada é a escrita
  ("1996/97", "1997", "2020/21"): 1996/97 e 1997 terminam no mesmo ano.
- Jogos: da RSSSF até 2008 e em 2016 (1996/97 e 1999 em parte; 1997 e 1998 sem jogos) e do ogol de 2009 em diante (a
  RSSSF completa os jogos que faltam no ogol, vale no "awd" e confere os placares; a data da RSSSF entra quando a do
  ogol é a do dia seguinte). 1996/97: a fase final dos 4 primeiros (semifinais e final).
- Classificação: a tabela da RSSSF (a da Wikipédia em 1997), com o campeão e o vice da lista em cima; em 1996/97, os
  semifinalistas em 3º e 4º. Rebaixado: o marcado na RSSSF e os de explicacoes.REBAIXADOS.
- Artilheiro: o da lista de campeões da Wikipédia en, nas temporadas em que uma 2ª fonte confere (explicacoes.ARTILHEIROS);
  2025/26, que a en não tem, por duas outras fontes (explicacoes.ARTILHEIROS_SEM_EN).
- Revisão de 16/12/2026 (docs/revisao/tha-1.md, THA1-001 a THA1-021): correções com prova no explicacoes.py e no
  clubes_tha.py; hora do ogol na hora da Tailândia (fontes.hora_local).
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol
  nos placares; os placares que ficam contra a matriz de resultados da Wikipédia (2007 a 2016 e 2025/26).
- Pendências de fonte (25/12/2026): autores dos gols e público de 2013 em diante pelas páginas de rodada do transfermarkt
  (tm_rodadas.py; só os jogos com o mesmo placar e com os gols somando o placar), estádio e público de 2019 em diante pelo
  site oficial da Thai League (site_oficial.py; o público dele vale sobre o do transfermarkt); o jogo que faltava em
  2001/02 pelo Soccerway (explicacoes.JOGO_NOVO).
- D-228 (25/12/2026): jogo com intervalo de datas na página da RSSSF fica sem data, com "data entre ... (a página dá
  só o intervalo)" na observação (o 1º dia fica só por dentro, para a ordem e os ids); 1996/97, o bloco "23/25- 1-97".
  Com o dia exato de outra fonte, fica o dia: o replay de 2003/04 ("[Mar 7-11?]") pelo Soccerway (JOGO_CORRIGE).
- D-259 (d259(), 30/12/2026): o jogo suspenso e completado depois ("abd" e "[remaining 51']" na RSSSF; 2022/23, Police
  Tero x Port) é um jogo só, com o placar final, a data do início e a nota (o dia do fim fica por dentro: ids).

Uso: python coleta/tha-1/importar.py [temporada ...]   (ex.: 1996/97 2016)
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
import site_oficial  # noqa: E402
import tm_rodadas  # noqa: E402
from baixar_wikipedia import temporadas as titulos_wiki  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_tha import CLUBES, cidade_da_epoca, clube  # noqa: E402
from explicacoes import (ARTILHEIROS, ARTILHEIROS_SEM_EN, AWD, JOGO_CORRIGE, JOGO_NOVO, PUBLICO_CORRIGE,  # noqa: E402
                         PUNICOES, REBAIXADOS, SAIDAS, SALVOS, TABELA_CORRIGE, TABELA_RSSSF, TABELA_WIKI)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "tha-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Semifinais": 1, "Final": 2}
USADAS: set = set()   # chaves do JOGO_CORRIGE que acharam o jogo (as outras são avisadas no fim)
USADAS_PUB: set = set()   # chaves do PUBLICO_CORRIGE que acharam o jogo
TEXTO_TEMPORADA = {
    "1996/97": "primeira edição da liga, 18 clubes em turno e returno; os 4 primeiros jogaram a fase final (semifinais e "
               "final em jogo único) e o Bangkok Bank foi campeão; a RSSSF só tem 43 jogos da fase de liga (\"known "
               "results\") e a tabela (os do bloco \"23/25- 1-97\" ficam sem data, D-228; 2 abandonados, sem resultado, "
               "ficam de fora)",
    "1997": "temporada de 12 clubes, de abril a outubro de 1997; sem os jogos (a RSSSF não tem página e o ogol não tem os "
            "jogos): só a tabela da Wikipédia",
    "1998": "sem os jogos (a RSSSF só tem a tabela)",
    "1999": "a RSSSF só tem os jogos das primeiras rodadas",
    "2013": "o Esan United (o Sisaket de 2014 em diante) foi excluído no meio da temporada e os resultados dele foram "
            "anulados (RSSSF): ficam de fora da tabela e dos jogos",
    "2016": "temporada interrompida pela morte do rei Bhumibol (13/10/2016): a federação deu como final a tabela daquele "
            "dia, com o Muangthong United campeão (RSSSF); os jogos que faltavam não foram jogados",
    "2020/21": "temporada começada em fevereiro de 2020, parada pela covid de março a setembro e terminada em março de 2021",
}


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
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in TABELA_WIKI:
        r["obs"].append(TABELA_WIKI[tp])
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if not tab:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    r["n"] = len(tab)
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria); as de
    # "fonte": "RSSSF" valem para os jogos da RSSSF (revisão de 16/12/2026, THA1-006 e THA1-013), as outras para os do ogol
    for fonte, js in (("RSSSF", rj), ("ogol", og)):
        for j in js:
            k = (tp, j["data"], j["mandante"], j["visitante"])
            c = JOGO_CORRIGE.get(k)
            if not c or c.get("fonte", "ogol") != fonte:
                continue
            USADAS.add(k)
            muda = {x: v for x, v in c.items() if x in ("mandante", "visitante", "gm", "gv", "data", "rodada")}
            if "mandante" in muda:
                j["lados_fonte"] = (j["mandante"], j["visitante"], j["gm"], j["gv"])
            quando = F.ler_rsssf.entre(*j["entre"]).split(" (")[0] if j.get("entre") else j["data"]
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({quando}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            if "data" in muda:   # o dia exato de outra fonte no lugar do intervalo (D-228)
                j["entre"] = None
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    extra = [j for j in rj if j["fase"] != "Liga"]   # fase final de 1996/97
    rj = [j for j in rj if j["fase"] == "Liga"]
    # THA1-011 (revisão de 16/12/2026): o ogol troca a rodada da ida com a da volta em alguns pares (2012, 2020/21,
    # 2021/22, 2023/24, 2024/25: o jogo de setembro na rodada 30 e o de maio na rodada 1); quando o jogo mais cedo do par
    # tem a rodada maior, as duas trocam (o transfermarkt e a RSSSF dão a rodada trocada em 26 dos 28 jogos; os 2 de 2012,
    # sem as duas fontes, ficam com a rodada dos outros jogos do dia)
    por_par = defaultdict(list)
    for j in og:
        if j.get("rodada"):
            por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
    trocadas = 0
    for js in por_par.values():
        if len(js) != 2 or js[0]["mandante"] == js[1]["mandante"] or not all(j["data"] for j in js):
            continue
        a, b = sorted(js, key=lambda j: j["data"])
        if a["rodada"] > b["rodada"]:
            for j, nova in ((a, b["rodada"]), (b, a["rodada"])):
                j["obs"].append(f"rodada {nova} (o ogol dá {j['rodada']}, a do outro jogo do par; ida e volta com as rodadas "
                                "trocadas)")
                j["rodada"] = nova
                trocadas += 1
    if trocadas:
        r["obs"].append(f"{trocadas} jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo")
    if tab and all(x["jogos"] for x in tab):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    esperados = r["esperados"]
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
    elif rj or extra:
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
    else:
        liga = []
    for x in JOGO_NOVO.get(tp, []):   # o jogo que falta na fonte da temporada, de outra fonte (pendências de fonte, 25/12)
        liga.append(F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], x["data"], x["fonte"], x["fonte_id"],
                            obs=[x["motivo"]]))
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
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"] or x.get("entre"):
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
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"] or x.get("entre"):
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
    # autores (RSSSF)
    for j in liga:
        if j["fonte"] == "RSSSF" and j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    extras(tp, liga, r)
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
    d259(rj, liga, r)
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def d259(rj: list[dict], liga: list[dict], r: dict) -> None:
    """D-259 (29/12/2026): o jogo suspenso e completado depois (a RSSSF: "Police Tero abd Port [abandoned at 1-0 in
    39' ...]" e, noutro dia, "Police Tero 2-2 Port [remaining 51']"; 2022/23) é um jogo só, com o placar final, a data do
    início e a nota; o dia do fim fica por dentro (ordem e ids). A hora da fonte é a do fim: fica sem hora."""
    br = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
    for x in rj:
        if not x.get("suspenso"):
            continue
        ini, nota = x["suspenso"]
        alvo = [j for j in liga if (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (x["mandante"], x["visitante"], x["gm"], x["gv"])
                and j["data"] and _dias(j["data"], x["data"]) <= 1]
        if len(alvo) != 1:
            r["difs"].append(f"D-259: {x['mandante']} x {x['visitante']} ({x['data']}) sem o jogo da lista")
            continue
        j = alvo[0]
        j["data_pacote"] = ini
        j["obs"].append(f"suspenso em {br(ini)} e completado em {br(j['data'])} (RSSSF: \"{nota}\", \"{x['obs_fonte'].strip(' []')}\"); "
                        "o placar é o final" + (f"; a hora da fonte ({j['hora']}) é a do fim: fica sem hora" if j.get("hora") else ""))
        j["hora"] = None
        r["obs"].append(f"{j['mandante']} x {j['visitante']}: suspenso em {br(ini)} e completado em {br(j['data'])} (D-259)")


def saison_tm(tp: str) -> int:
    """saison_id do transfermarkt: o ano em que a temporada começa ("2013" -> 2012, "2020/21" -> 2020)."""
    return int(tp[:4]) if "/" in tp else int(tp) - 1


def _dias(a: str | None, b: str | None) -> int:
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days) if a and b else 999


def _por_votos(liga: list[dict], outros: list[dict]) -> dict[str, str]:
    """Nome da outra fonte -> clube do pacote: cada jogo da outra fonte com o mesmo placar de um jogo do pacote, a até 1 dia,
    dá um voto a cada par de nomes; vale o mais votado, com 3 votos ou mais."""
    votos = defaultdict(Counter)
    for o in outros:
        for j in liga:
            if (o["gm"], o["gv"]) == (j["gm"], j["gv"]) and _dias(o["data"], j["data"]) <= 1:
                votos[o["m"]][j["mandante"]] += 1
                votos[o["v"]][j["visitante"]] += 1
    return {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}


def _casar_fonte(liga: list[dict], outros: list[dict]) -> dict[int, dict]:
    """id(jogo do pacote) -> o jogo da outra fonte com o mesmo par de clubes (pelos nomes ligados por votos) e a data mais
    perto; cada jogo da outra fonte casa uma vez só."""
    mapa = _por_votos(liga, outros)
    trad = [dict(o, mandante=mapa[o["m"]], visitante=mapa[o["v"]], original=o) for o in outros
            if o["m"] in mapa and o["v"] in mapa]
    return {k: v["original"] for k, v in casar(liga, trad).items()}


def extras(tp: str, liga: list[dict], r: dict) -> None:
    """Pendências de fonte (25/12/2026): autores dos gols e público pelas páginas de rodada do transfermarkt (2013 em
    diante; tm_rodadas.py) e estádio e público pelo site oficial da Thai League (2019 em diante; site_oficial.py). Só nos
    jogos com o mesmo placar; os gols só quando somam o placar, lado a lado, e todos têm o nome do jogador."""
    arq = tm_rodadas.SAIDA / f"rodadas_{saison_tm(tp)}.json"
    tm = json.loads(arq.read_text(encoding="utf-8")) if int(tp[:4]) >= 2013 and arq.exists() else []
    if tm:
        idx = _casar_fonte(liga, tm)
        ok = dif = com = sem = pub = 0
        for j in liga:
            o = idx.get(id(j))
            if not o:
                continue
            if (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt "
                                 f"{o['gm']}-{o['gv']})")
                continue
            ok += 1
            if o["publico"]:
                j["publico"], pub = o["publico"], pub + 1
            if j["gols"]:
                continue
            gs = o["gols"]
            if (len(gs) == j["gm"] + j["gv"] and sum(1 for g in gs if g[0] == "m") == j["gm"]
                    and all(g[1] for g in gs)):
                j["gols"] = [{"clube": j["mandante"] if g[0] == "m" else j["visitante"], "jogador": g[1], "minuto": g[2],
                              "acrescimo": g[3], "tipo": g[4], "fonte": "transfermarkt"} for g in gs]
                com += 1
            else:
                sem += 1
                j["obs"].append(f"sem os autores dos gols: a página de rodada do transfermarkt (spielbericht {o['id']}) "
                                f"dá {len(gs)} gol(s) com autor para o placar {j['gm']}-{j['gv']}")
        r["conf"]["transfermarkt"] = (ok, dif)
        r["obs"].append(f"autores dos gols de {com} jogos e público de {pub} pelo transfermarkt (páginas de rodada, saison_id "
                        f"{saison_tm(tp)})" + (f"; {sem} jogo(s) sem os autores (os gols da página não somam o placar)"
                                               if sem else ""))
    site = site_oficial.jogos(tp)
    if site:
        idx = _casar_fonte(liga, site)
        ok = dif = est = pub = pub_dif = hora_ok = hora_n = 0
        for j in liga:
            o = idx.get(id(j))
            if not o:
                continue
            if (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (site oficial "
                                 f"{o['gm']}-{o['gv']})")
                continue
            ok += 1
            if o["estadio"]:
                j["estadio"], est = o["estadio"], est + 1
            if o["publico"]:
                if j.get("publico") and j["publico"] != o["publico"]:
                    pub_dif += 1
                j["publico"], pub = o["publico"], pub + 1
            if j.get("hora") and o.get("hora"):
                hora_n += 1
                hora_ok += j["hora"] == o["hora"][:5]
        r["conf"]["site oficial"] = (ok, dif)
        r["obs"].append(f"estádio de {est} jogos e público de {pub} pelo site oficial da Thai League (vale sobre o do "
                        f"transfermarkt, diferente em {pub_dif}); a hora do pacote é a do site em {hora_ok} de {hora_n}")
    for j in liga:   # RC5-322: público com erro de digitação na fonte (explicacoes.PUBLICO_CORRIGE)
        c = PUBLICO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            USADAS_PUB.add((tp, j["data"], j["mandante"], j["visitante"]))
            j["publico"] = c[0]
            j["obs"].append(c[1])


def autores(j: dict) -> tuple[list[dict], str]:
    # no jogo com o mando corrigido (THA1-006), os autores estão na ordem da RSSSF: o mandante dela primeiro
    m0, v0, gm0, gv0 = j.get("lados_fonte") or (j["mandante"], j["visitante"], j["gm"], j["gv"])
    a = F.ler_rsssf.autores(j["autores"], gm0, gv0)
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (m0, v0)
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
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for x in tab]
    obs_linha = {}
    ordem = list(tab)
    topo = [c for c in (camp, vice) if c]
    semis = [j for j in liga if j["fase"] == "Semifinais"]
    if semis:   # 1996/97: campeão e vice pela final, os perdedores das semifinais em 3º e 4º (pela posição na tabela)
        perdedores = [j["visitante"] if vencedor(j) == j["mandante"] else j["mandante"] for j in semis]
        pos = {x["clube"]: x["pos"] for x in tab}
        topo += sorted((c for c in perdedores if c not in topo), key=lambda c: pos.get(c, 99))
        for i, c in enumerate(topo):
            obs_linha[c] = ("campeão (venceu a final)" if i == 0 else "vice (perdeu a final)" if i == 1 else
                            "semifinalista")
        r["obs"].append("classificação: campeão, vice e semifinalistas pela fase final, os demais pela tabela da fase de "
                        "liga; os números são os da fase de liga")
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    corrige = TABELA_CORRIGE.get(tp, {})
    rebaixados = REBAIXADOS.get(tp, {})
    assert set(corrige) <= {x["clube"] for x in tab} and set(rebaixados) <= {x["clube"] for x in tab}, (tp, corrige, rebaixados)
    for i, x in enumerate(ordem, 1):
        notas = [obs_linha.get(x["clube"], "")]
        ajuste = ""
        pontos = corrige.get(x["clube"], {}).get("pontos", x["pontos"])   # 2008, Customs (THA1-017)
        if pv and x.get("v") is not None and pontos is not None and pontos != pv * x["v"] + x["e"]:
            ajuste = pontos - (pv * x["v"] + x["e"])
            motivo = PUNICOES.get((tp, x["clube"]), "punição ou bônus")   # THA1-017
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; {motivo})")
            if (tp, x["clube"]) in PUNICOES:
                notas.append(PUNICOES[(tp, x["clube"])])
        caiu = re.search(r"(?i)relegat", x.get("obs") or "") and not re.search(r"(?i)playoff", x.get("obs") or "")
        if x["clube"] in rebaixados:   # THA1-015: rebaixado que a tabela da RSSSF não marca
            caiu = True
            notas.append(rebaixados[x["clube"]])
        gp, gc = x["gp"], x["gc"]
        if x["clube"] in corrige:   # THA1-018: gols (ou pontos) de outra fonte (o tabelas_publicadas fica com os da RSSSF)
            gp, gc = corrige[x["clube"]].get("gp", gp), corrige[x["clube"]].get("gc", gc)
            notas.append(corrige[x["clube"]]["motivo"])
        if (tp, x["clube"]) in SAIDAS:   # THA1-016
            notas.append(SAIDAS[(tp, x["clube"])])
        if (tp, x["clube"]) in SALVOS:   # D-319: salvo pela ampliação da liga, sem a marca
            notas.append(SALVOS[(tp, x["clube"])])
        notas.append(cidade_da_epoca(x["clube"], tp))
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": gp, "gols_contra": gc, "pontos": pontos, "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão e o vice da lista em cima)" if camp else "")
                    + ((" e gols da Wikipédia" if "gp" in corrige[x["clube"]] else " e pontos da Wikipédia")
                       if x["clube"] in corrige else ""),
                    "observacao": "; ".join(o for o in notas if o)})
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
    if tp == "1996/97":
        s += ", e fase final dos 4 primeiros (semifinais e final)"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp == "2016":
        s += " (interrompida; jogos até a parada)"
    elif r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    """"Thailand Soccer League 1996/97", pelo título do artigo da Wikipédia ("1996–97 Thailand Soccer League")."""
    t = re.sub(r"^\d{4}(?:[–-]\d{2})?\s+", "", titulos.get(tp, "Thai League"))
    return f"{t} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos = titulos_wiki()
    res = [edicao(o) for o in lista() if not so or o["temporada"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        n_entre = sum(1 for j in r["jogos"] if j.get("entre"))
        if n_entre:   # D-228
            r["obs"].append(f"D-228: {n_entre} jogo(s) sem data, com \"data entre ...\" na observação (a página da RSSSF dá "
                            "só o intervalo)")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": of["vice"] or "",
                     "fontes": "lista de campeões (Wikipédia)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["data"] or "", j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = ([F.ler_rsssf.entre(*j["entre"])] if j.get("entre") else []) + list(j["obs"])   # D-228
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
                         "data": j.get("data_pacote") or (None if j.get("entre") else j["data"]),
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
        por = defaultdict(Counter)
        for j in jogos:
            for g in j["gols"]:
                if g["tipo"] != "contra":
                    por[g["jogador"]][g["clube"]] += 1
        topo = max((sum(c.values()) for c in por.values()), default=0)
        # THA1-021 (D-75): o da lista da Wikipédia en, onde uma 2ª fonte confere; antes da soma dos gols com autor, que tem
        # o nome do transfermarkt ("Tardeli", "Hamilton"); a soma, com quase todos os gols, confere os gols do artilheiro
        if tp in ARTILHEIROS or tp in ARTILHEIROS_SEM_EN:
            if tp in ARTILHEIROS:
                assert of["artilheiros"], tp
                lista_art = of["artilheiros"]
                fonte_art = "Wikipédia en (lista de campeões), conferido com: " + (
                    "transfermarkt" if ARTILHEIROS[tp].startswith("transfermarkt") else
                    "federação (FAT)" if ARTILHEIROS[tp].startswith("federação") else "Wikipédia th")
            else:
                lista_art, fonte_art = ARTILHEIROS_SEM_EN[tp][0], "transfermarkt (soma dos gols) e Wikipédia th"
            for x in lista_art:
                ar_l.append(dict(x, temporada=tp, fonte=fonte_art))
            if gols_ed and autores_ed >= 0.95 * gols_ed and topo != lista_art[0]["gols"]:
                r["difs"].append(f"artilheiro: {lista_art[0]['gols']} gols na lista, {topo} na soma dos gols com autor")
        elif gols_ed and autores_ed >= 0.95 * gols_ed and por:
            for p_, c in por.items():
                if sum(c.values()) == topo:
                    ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                 "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})"})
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
        cidade, provincia = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": "THA", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "tha-1", "nome": "Campeonato Tailandês", "nome_curto": "Tailandês", "tipo": "liga", "nivel": 1,
        "pais": "THA", "pais_nome": "Tailândia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Tailandês",
        "menu_painel": "Tailândia · 1ª divisão", "do_painel": "do Campeonato Tailandês", "o_painel": "o Campeonato Tailandês",
        "observacao": "Thailand Soccer League (1996/97-1997), Thai Premier League (1998-2000, 2009-2016), Thai League "
                      "(2001/02-2004/05), Thailand Premier League (2006-2008) e Thai League 1 (2017 em diante)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "THA", "nome": "Tailândia", "confederacao": "AFC"}])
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
    if not so:
        for k in sorted(set(JOGO_CORRIGE) - USADAS):
            print("AVISO: correção do explicacoes.JOGO_CORRIGE sem jogo:", k)
        for k in sorted(set(PUBLICO_CORRIGE) - USADAS_PUB):
            print("AVISO: correção do explicacoes.PUBLICO_CORRIGE sem jogo:", k)
        assert all(k[0] in {e["temporada"] for e in ed_l} for k in SAIDAS)
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
