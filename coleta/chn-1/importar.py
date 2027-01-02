"""Monta o pacote do Campeonato Chinês (chn-1) em data/coleta/chn-1/pacote/.

- Edições: as 67 temporadas de 1951 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026, opção C, em duas partes): a
  parte 1, as 33 temporadas profissionais de 1994 a 2026 (Jia-A até 2003, Super League de 2004 em diante), montadas aqui
  (edicao), e a parte 2, as 34 de 1951 a 1993 (amadora e semiprofissional), montadas pelo historico.py; com o campeão da
  lista da RSSSF (campeoes.py) e o vice da Wikipédia (1951 a 1986) ou da classificação. Sem campeão: 1966 e 1976 (não
  terminados), 1983 (Jogos Nacionais) e 2003 (título do Shanghai Shenhua cassado em 2013).
- Jogos: do ogol (a RSSSF completa os que faltam, confere os placares, dá a data quando a do ogol é a do dia seguinte
  ou falta, 1998 e 1999, e os autores dos gols); 2002 e 2003 (o ogol não tem) e 2020 e 2021 (covid, com fases que o
  ogol não separa) pela RSSSF.
- 2020: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título, 1º a 8º, e rebaixamento,
  9º a 16º), com as disputas de colocação; a classificação sai delas. 2021: primeira fase em dois grupos de 8 e segunda
  fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase.
- Classificação: a tabela final da RSSSF (a da Wikipédia em 2026, sem página na RSSSF), com o campeão em cima; as notas
  de cada linha (punições, quedas, readmissões, saídas, cidade da época) e as correções da revisão de 16/12/2026 vêm do
  explicacoes.py.
- Conferência: a tabela calculada dos jogos contra a da RSSSF (em 2020 e 2021, as da primeira fase); a tabela da RSSSF
  contra a da Wikipédia; RSSSF x ogol nos placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Pendências de fonte de 25/12/2026: os autores dos gols que a RSSSF não tem (1994 a 2000, 2011 em diante e os jogos sem
  autor de 2001 a 2010) vêm das rodadas do transfermarkt (autores_tm; baixar_tm_gols.py, nomes_tm.py), só quando somam o
  placar lado a lado; o placar do transfermarkt também confere os do pacote. De 1951 a 1988, os jogos dos quadros do
  zuqiuziliao.cn (historico.py, ler_zuqiuziliao.py). D-228: nenhum jogo de 1990 em diante tem intervalo de datas na
  página (o ogol e o transfermarkt dão o dia); os de 1951 a 1988 sem data levam a nota "data entre X e Y".

Uso: python coleta/chn-1/importar.py [temporada ...]   (ex.: 1994 2020)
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
import historico  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_chn import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIROS, AWD, AWD_CLUBE, AWD_SEM_GOLS, CASSADO, CIDADE_EPOCA, JOGO_CORRIGE,  # noqa: E402
                         NOME_JOGADOR, NOTA_RSSSF, ORDEM_CORRIGE, PUNICAO, READMITIDO, REBAIXADO, SAIDA, TABELA_CORRIGE,
                         TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402
from nomes_tm import ordem_chinesa  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "chn-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Primeira fase": 0, "Segunda fase": 1, "Quartas de final": 1, "Quartas de final do rebaixamento": 1,
              "Semifinais do 5º ao 8º lugar": 2, "Semifinais do 9º ao 12º lugar": 2, "Semifinais do 13º ao 16º lugar": 2,
              "Semifinais": 2, "Disputa do 15º lugar": 3, "Disputa do 13º lugar": 3, "Disputa do 11º lugar": 3,
              "Disputa do 9º lugar": 3, "Disputa do 7º lugar": 3, "Disputa do 5º lugar": 3, "Disputa do 3º lugar": 3,
              "Final": 3}
# a fase que confere os jogos com a tabela: em 2020 e 2021, a primeira (os dois grupos)
FASE_CONF = {"2020": "Primeira fase", "2021": "Primeira fase"}
BASE_RSSSF = {"2020", "2021"}   # os jogos pela RSSSF (o ogol não separa as fases)
TEXTO_TEMPORADA = {
    "1994": "primeira temporada profissional (Jia-A); vitória valia 2 pontos",
    "2020": "temporada da covid, em sede única: primeira fase em dois grupos de 8 (turno e returno) e segunda fase em "
            "mata-mata de ida e volta, o do título (1º a 8º) e o do rebaixamento (9º a 16º), com as disputas de "
            "colocação; a classificação sai das disputas; o Jiangsu Suning, campeão, foi desfeito em fevereiro de 2021",
    "2021": "temporada da covid, terminada em janeiro de 2022 (RSSSF: \"2021/22\"): primeira fase em dois grupos de 8 e "
            "segunda fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False, fase: str = "Liga") -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols (como a tabela da
    RSSSF de 1992, 1994 e 1995; explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != fase:
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols (2017, o Obod): só o resultado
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
    for pv in (2, 3):   # sem o ajuste da Wikipédia (2026: 9 de 16 clubes punidos)
        if linhas and sum(x["pontos"] - x.get("ajuste", 0) == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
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
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"], "ajuste": x["ajuste"], "obs": "",
             "secao": "tabela da Wikipédia", "obs_bruta": "Relegated" if x["rebaixado"] else ""} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if not tab or all(x.get("v") is None for x in tab):
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    fl = FASE_CONF.get(tp, "Liga")
    rj = F.rsssf_jogos(tp)
    for j in rj:   # observação com prova em jogos da RSSSF (explicacoes.NOTA_RSSSF)
        if (tp, j["data"], j["mandante"], j["visitante"]) in NOTA_RSSSF:
            j["obs"].append(NOTA_RSSSF[(tp, j["data"], j["mandante"], j["visitante"])])
    extra = [j for j in rj if j["fase"] != fl]
    rj = [j for j in rj if j["fase"] == fl]
    og = [] if tp in BASE_RSSSF else F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data'] or 'sem data'}): "
                            + ("corrigido: " if muda else "divergência: ") + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
            if "data" in muda:   # a data corrigida não muda mais (regras do dia seguinte abaixo); a hora do ogol era a
                j["data_fixa"] = True   # do jogo na data errada
                j["hora"] = None
    # a tabela que confere os jogos: em 2020 e 2021, as dos dois grupos da primeira fase
    tab_liga = [x for t in F.rsssf_tabelas_grupos(tp, "Group Stage") for x in t] if tp in FASE_CONF else tab
    if tab_liga and all(x["jogos"] for x in tab_liga):
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    if tp in FASE_CONF and r["esperados"]:   # + os jogos da segunda fase (a RSSSF tem todos)
        r["esperados_total"] += len(extra)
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
        if tp in BASE_RSSSF:
            r["obs"].append("jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases)")
        elif tp in ("2002", "2003"):
            r["obs"].append("jogos pela RSSSF (o ogol não tem os jogos da temporada)")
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
            # o placar de campo: o da RSSSF, o de explicacoes.AWD ou o do ogol quando ele não é o placar dado (revisão de
            # 16/12/2026, CHN1-015: o ogol já trazia o placar dado em 2004 e 2022, que saía como "3-0 em campo")
            campo = x["campo"] or alvo.get("campo") or ((alvo["gm"], alvo["gv"]) if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"])
                                                        else None)
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=campo, obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    # clube excluído com todos os jogos dados contra ele (2008, o Wuhan; explicacoes.AWD_CLUBE): os jogos que faltavam
    # o ogol põe com o 0-3, sem jogo na RSSSF
    if tp in AWD_CLUBE:
        excl, dado, motivo = AWD_CLUBE[tp]
        casado = casar(liga, rj)
        for j in liga:
            if excl not in (j["mandante"], j["visitante"]) or j["awd"]:
                continue
            x = casado.get(id(j))
            gm, gv = (0, dado) if j["mandante"] == excl else (dado, 0)
            j.update(campo=(j["gm"], j["gv"]) if x else None, gm=gm, gv=gv, awd=True, corrigido=True,
                     data=j["data"] if x else None)   # o não jogado fica sem data (a do ogol é a do calendário)
            j["obs"].append(motivo if x else "não jogado (o clube já tinha sido excluído); " + motivo)
        r["obs"].append(f"{excl}: " + motivo)
    # a tabela que confere os jogos, com os gols de explicacoes.TABELA_CORRIGE (o placar da RSSSF que não fica)
    tab0 = {x["clube"]: dict(x, **{k: TABELA_CORRIGE[(tp, x["clube"])][k] for k in ("gp", "gc")})
            if (tp, x["clube"]) in TABELA_CORRIGE else x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None}
    idx = casar(liga, rj)
    wr = F.wiki_resultados(tp)
    # onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas (2008, 2023: o ogol troca
    # os placares da ida e da volta)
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
            if x["data"] and x["data"] != j["data"]:   # o ogol troca a ida e a volta: a data também é a da RSSSF
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): placar da RSSSF e da Wikipédia "
                            f"(o ogol dá {antes[0]}-{antes[1]})")
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS, fl)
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
        sem_data = 0
        for j in liga:   # 1998 e 1999: o ogol vem sem as datas ("0000-00-00")
            x = idx.get(id(j))
            # só com o mesmo placar (1999: a RSSSF põe o Chongqing 0-1 Shandong na rodada 13, e o ogol tem 0-0)
            if j["fonte"] == "ogol" and not j["data"] and x and x["data"] and (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                j["data"] = x["data"]
                sem_data += 1
        if sem_data:
            r["obs"].append(f"{sem_data} data(s) da RSSSF (o ogol não tem as datas da temporada)")
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"] or j.get("data_fixa"):
                continue
            fora =not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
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
            dobra =any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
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
            j["gols"], txt = autores(j, tp)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # autores do transfermarkt (rodadas) nos jogos sem autor (pendência de fonte de 25/12/2026)
    autores_tm(tp, liga, r)
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == fl)
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS, fl)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: {r['fonte_tabela']} {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF" and tp not in FASE_CONF:
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in ((x["clube"], x) for x in tab_liga if x["clube"] in tab0):   # a tabela da RSSSF como ela é
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"])
    r["fl"] = fl
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict, tp: str = "") -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    for g in gols:   # duas grafias do mesmo jogador (explicacoes.NOME_JOGADOR)
        g["jogador"] = NOME_JOGADOR.get((tp, g["clube"], g["jogador"]), g["jogador"])
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Penalty": "penalti", "Own-goal": "contra", "Own goal": "contra"}


def autores_tm(tp: str, liga: list[dict], r: dict) -> None:
    """Autores dos gols das rodadas do transfermarkt (baixar_tm_gols.py; pendência de fonte de 25/12/2026, como na
    ksa-1) nos jogos sem autor. Os nomes dos clubes do transfermarkt vão para os do pacote por votos (mesmo placar com
    até 1 dia de diferença; vale com 3 votos ou mais). Cada jogo do pacote casa com o jogo do transfermarkt do mesmo par
    na data mais perto (até 3 dias). O jogo só recebe os autores quando o placar do transfermarkt é o do pacote e os
    gols com autor contam o placar passo a passo ("1:0", "1:1"...: o lado do gol vem do placar, também no gol contra)
    até o placar final. O nome do jogador chinês vai para a ordem chinesa (nomes_tm.py)."""
    tm = F.tm_gols(tp)
    if not tm:
        return
    dias = lambda a, b: abs((date.fromisoformat(a) - date.fromisoformat(b)).days)
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if j["gm"] is not None and (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and t["data"] and j["data"] \
                    and dias(t["data"], j["data"]) <= 1:
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{tp}: dois nomes do transfermarkt para o mesmo clube: {mapa}")
    por_par = defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    pares = sorted((dias(j["data"], t["data"]), k, i, j, t) for k, j in enumerate(liga) if j["data"] and j["gm"] is not None
                   for i, t in enumerate(por_par.get((j["mandante"], j["visitante"]), [])) if t["data"]
                   and dias(j["data"], t["data"]) <= 3)
    casado, usados = {}, set()
    for _, _, _, j, t in pares:
        if id(j) not in casado and id(t) not in usados:
            casado[id(j)] = t
            usados.add(id(t))
    ok = dif = com = 0
    for j in liga:
        t = casado.get(id(j))
        if t is None or j.get("awd"):
            continue
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok += 1
        if j["gols"]:
            continue
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = l["minuto"] or None, l["acrescimo"]   # "0'" = minuto desconhecido
            if mi and mi > 90 and ac is None:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": ordem_chinesa(l["jogador"]),
                         "minuto": mi, "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt",
                         "id_tm": l["tm_jogador"]})
            antes = agora
        if gols is not None and antes == (j["gm"], j["gv"]) and (j["gm"] or j["gv"]):
            j["gols"] = gols
            j["gols_texto"] = ""   # o texto da RSSSF que o leitor não separava (2002) fica no lugar dos autores
            com += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    r["tm"] = com
    if com:
        r["obs"].append(f"autores dos gols de {com} jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um "
                        "gol por vez e termina no placar do pacote)")


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    if tp == "2020":
        return classificacao_2020(liga, r)
    publicadas = [(("Segunda fase", F.GRUPO_2A[x["etapa"]]) if x.get("etapa") in F.GRUPO_2A else ("Liga", ""), x) for x in tab]
    if tp in FASE_CONF:   # as da primeira fase também (são as que conferem os jogos)
        publicadas = [(("Primeira fase", x["bloco"].replace("Group ", "")), x)
                      for t in F.rsssf_tabelas_grupos(tp, "Group Stage") for x in t] + publicadas
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for (f, g), x in publicadas]
    obs_linha = defaultdict(list)
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]].append("co-campeão (título dividido; D-07)")
    ordem = list(tab)
    if of.get("sem_campeao") and ordem:   # 2003: o 1º da tabela teve o título cassado
        obs_linha[ordem[0]["clube"]].append("1º da tabela; o título foi cassado em 2013 (manipulação de resultados)")
    # empatados fora da ordem do confronto direto (explicacoes.ORDEM_CORRIGE; revisão de 16/12/2026, CHN1-006)
    for sobe, desce, motivo in ORDEM_CORRIGE.get(tp, []):
        nomes = [x["clube"] for x in ordem]
        a, b = nomes.index(sobe), nomes.index(desce)
        if a > b:
            ordem.insert(b, ordem.pop(a))
            obs_linha[sobe].append(f"na frente do {desce}: " + motivo)
            r["obs"].append(f"{sobe} na frente do {desce} ({motivo})")
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste, notas = "", list(obs_linha[x["clube"]])
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]))   # o motivo de cada ajuste (revisão de 16/12/2026, CHN1-005)
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; "
                            + (motivo or "punição ou bônus") + ")")
            notas.append(f"{ajuste:+d} pontos: " + (motivo or "punição ou bônus, sem o motivo na fonte"))
        nota = x.get("obs_bruta") or x.get("obs") or ""   # "[Relegated]" (1994 a 2005) vem entre colchetes
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff|not relegated|spared", nota)
        caiu = caiu or (tp, x["clube"]) in REBAIXADO or (tp, x["clube"]) in READMITIDO   # D-319: o readmitido fica com a marca
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        gp, gc = x["gp"], x["gc"]
        if (tp, x["clube"]) in TABELA_CORRIGE:   # gols com o placar corrigido (o tabelas_publicadas fica com os da RSSSF)
            c = TABELA_CORRIGE[(tp, x["clube"])]
            gp, gc = c["gp"], c["gc"]
            notas.append(f"gols {gp}-{gc}, não {x['gp']}-{x['gc']} como na RSSSF: " + c["motivo"])
        notas += notas_da_linha(tp, x["clube"])
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": gp, "gols_contra": gc, "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(notas)})
    return clf, pub


def notas_da_linha(tp: str, c: str) -> list[str]:
    """As notas da linha da classificação (revisão de 16/12/2026; provas no explicacoes.py): rebaixado sem a marca na
    tabela (CHN1-002), caiu em campo e ficou (CHN1-003, D-319), saiu da liga (CHN1-004, CHN1-016), resultados cassados
    (CHN1-007, D-157 A) e a cidade da época (CHN1-017, D-29 a 1)."""
    notas = [d[(tp, c)] for d in (REBAIXADO, READMITIDO, SAIDA, CASSADO) if (tp, c) in d]
    for de, ate, cidade, prova in CIDADE_EPOCA.get(c, []):
        if de <= int(tp[:4]) <= ate:
            notas.append(f"cidade do clube nesta temporada: {cidade} ({prova})")
    return notas


def classificacao_2020(liga: list, r: dict) -> tuple[list, list]:
    """2020: a ordem sai das disputas de colocação da segunda fase (quem vence a disputa do Xº lugar fica em X, quem
    perde em X+1), pelo agregado e, no empate, pelos pênaltis do jogo de volta; os números são os da temporada toda."""
    ordem: dict[int, str] = {}
    for col in sorted({j["colocacao"] for j in liga if j.get("colocacao")}):
        jj = sorted((j for j in liga if j.get("colocacao") == col), key=lambda j: j["data"] or "")
        a, b = jj[0]["mandante"], jj[0]["visitante"]
        ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in jj)
        gb = sum(j["gm"] if j["mandante"] == b else j["gv"] for j in jj)
        volta = jj[-1]
        if ga == gb and volta["pm"] is not None:
            ga, gb = ((volta["pm"], volta["pv"]) if volta["mandante"] == a else (volta["pv"], volta["pm"]))
        assert ga != gb, (col, a, b)
        ordem[col], ordem[col + 1] = (a, b) if ga > gb else (b, a)
    total = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0})
    for j in liga:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = total[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1   # no tempo normal e na prorrogação
    clf = []
    for pos in sorted(ordem):
        c = ordem[pos]
        # o 16º caiu em campo e ficou pela dissolução do Jiangsu (explicacoes.READMITIDO): com a marca e a nota (D-319)
        clf.append(dict(total[c], posicao=pos, clube=c, pontos=None, ajuste_pontos="",
                        situacao="campeao" if pos == 1 else "rebaixado" if pos == 16 else "",
                        fonte="calculada: disputas de colocação da segunda fase (RSSSF); números da temporada toda",
                        observacao="; ".join(notas_da_linha("2020", c))))
    r["obs"].append("classificação pelas disputas de colocação da segunda fase (é a classificação oficial: a RSSSF não dá a "
                    "tabela final, e a ordem é igual à da \"Final ranking\" da Wikipédia en, 2020 Chinese Super League); o "
                    "Shijiazhuang Ever Bright (16º) caiu, mas ficou na 1ª divisão de 2021 (já como Cangzhou Mighty Lions) "
                    "porque o Jiangsu Suning foi desfeito")
    fonte_pub = lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO['2020'][:-5]}: {x['secao'][:40]})"
    pub = [{"fase": "Primeira fase", "grupo": x["bloco"].replace("Group ", ""), "posicao": x["pos"], "nome_fonte": x["nome"],
            "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)}
           for t in F.rsssf_tabelas_grupos("2020", "Group Stage") for x in t]
    r["n"] = len(clf)
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    """As fases na ordem das datas: a liga (ou os grupos da primeira fase), a segunda fase em grupos (2021) e o
    mata-mata de 2020 (ida e volta)."""
    if not tem:
        return []
    primeira, na_pagina = {}, {}
    for k, j in enumerate(jogos):
        na_pagina.setdefault(j["fase"], k)
        if j["data"]:
            primeira[j["fase"]] = min(primeira.get(j["fase"], "9"), j["data"])
    saida = []
    # desempate pela ordem da página (antes a ordem do set, que muda a cada execução: 2020 saía cada vez de um jeito)
    for f in sorted({j["fase"] for j in jogos} or {"Liga"}, key=lambda f: (primeira.get(f, "9"), ORDEM_FASE[f], na_pagina.get(f, 0))):
        if f == "Liga":
            saida.append((f, "liga", "pontos_corridos", ""))
        elif f in ("Primeira fase", "Segunda fase"):
            saida.append((f, "grupos", "pontos_corridos", 2))
        else:
            saida.append((f, "mata_mata", "ida_volta", ""))
    return saida


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == r["fl"])
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp == "2020":
        s = ("16 clubes: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título e "
             "rebaixamento, com as disputas de colocação)")
    elif tp == "2021":
        s = "16 clubes: primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento)"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def _chave_grafia(nome: str) -> str:
    """Sem acento, maiúscula, apóstrofo, hífen, ponto e espaço: "Zhang Xiao'ou" = "Zhang Xiaoou", "Lei Bi" = "Leibi",
    "Martínez" = "Martinez", "Abu Bakr" = "Abubakr"."""
    s = unicodedata.normalize("NFKD", nome)
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in s if not unicodedata.combining(ch)).lower())


def _mesmos_nomes(nossos: list[str], da_lista: list[str]) -> bool:
    """Os mesmos jogadores, pelo nome sem acento e espaço; o nosso pode ser só o fim do da lista ("Ayew" = "Kwame
    Ayew", "Martinez" = "Saúl Martínez")."""
    a, b = [_chave_grafia(n) for n in nossos], [_chave_grafia(n) for n in da_lista]
    return len(a) == len(b) and all(any(y == x or y.endswith(x) or x.endswith(y) for y in b) for x in a) and \
        all(any(y == x or y.endswith(x) or x.endswith(y) for x in a) for y in b)


def juntar_grafias(itens: list[tuple[str, dict]], ordem: list[str]) -> tuple[dict, Counter]:
    """Parecer da revisão de 02/01/2027 (RC5-660, D-313): o mesmo jogador com 2 ou mais grafias no mesmo clube (gols e
    cartões juntos), na mesma temporada ou em temporadas seguidas, fica com um nome só, o mais usado no trecho (no
    empate, o com acento, depois o mais longo). itens: [(temporada, gol ou cartão)], mudados no lugar. Devolve
    {(temporada, clube, chave): nome que fica} e {temporada: jogadores juntados}. Os gols e cartões não mudam."""
    idx = {t: i for i, t in enumerate(ordem)}
    grupos: dict = defaultdict(lambda: defaultdict(Counter))
    for tp, d in itens:
        k = _chave_grafia(d.get("jogador") or "")
        if k:
            grupos[(d["clube"], k)][tp][d["jogador"]] += 1
    troca, juntados = {}, Counter()
    for (cl, _), por in grupos.items():
        tps = sorted(por, key=lambda t: idx[t])
        trechos = [[tps[0]]]
        for t in tps[1:]:
            (trechos[-1].append(t) if idx[t] == idx[trechos[-1][-1]] + 1 else trechos.append([t]))
        for tr in trechos:
            tot = Counter()
            for t in tr:
                tot.update(por[t])
            if len(tot) < 2:
                continue
            fica = max(tot, key=lambda n: (tot[n], sum(1 for ch in n if ord(ch) > 127), len(n), n))
            for t in tr:
                if set(por[t]) != {fica}:
                    juntados[t] += 1
                for n in por[t]:
                    if n != fica:
                        troca[(t, cl, n)] = fica
    for tp, d in itens:
        if d.get("jogador"):
            d["jogador"] = troca.get((tp, d["clube"], d["jogador"]), d["jogador"])
    final = {(tp, d["clube"], _chave_grafia(d["jogador"])): d["jogador"] for tp, d in itens if d.get("jogador")}
    return final, juntados


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    nome = "Jia-A League" if int(tp) <= 2003 else "Chinese Super League"
    return f"{nome} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    # 1951 a 1993 (parte 2): historico.py; 1994 em diante: edicao()
    res = [historico.edicao_hist(o) if int(o["temporada"]) <= 1993 else edicao(o) for o in lista()
           if not so or o["temporada"] in so]
    # RC5-660 (D-313): um nome por jogador no clube, antes da soma dos artilheiros
    nome_final, juntados = juntar_grafias([(r["tp"], g) for r in res for j in r["jogos"] for g in j.get("gols") or []],
                                          [r["tp"] for r in res])
    for r in res:
        if juntados[r["tp"]]:
            r["obs"].append(f"autores: {juntados[r['tp']]} jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou "
                            "espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube "
                            "(D-313, os gols não mudam)")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        if tp == "2021":   # terminou em janeiro de 2022
            fim = 2022
        if r.get("ano_inicio"):   # 1993: começou em 31/12/1992 (historico.ANO_INICIO; RC5-311)
            ini = r["ano_inicio"]
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_f = {f[0]: k for k, f in enumerate(r["fases"])}
        jogos = sorted(r["jogos"], key=lambda j: (ordem_f.get(j["fase"], 99), j["data"] or "", j.get("rodada") or 0))
        # ids estáveis (revisão de 26/12/2026): o jogo que entrou depois ("fim") fica no fim da temporada, e o número de um
        # jogo que saiu fica vago (historico.IDS_VAGOS), sem empurrar os ids dos outros
        jogos = [j for j in jogos if not j.get("fim")] + [j for j in jogos if j.get("fim")]
        vagos = set(r.get("ids_vagos") or [])
        numeros = [k for k in range(1, len(jogos) + len(vagos) + 1) if k not in vagos][:len(jogos)]
        for k, j in zip(numeros, jogos):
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
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"],
                                                                                                    anos(tp)[0]))
        if tp in ARTILHEIROS:   # a lista publicada, com duas fontes que se conferem (D-75 A; revisão de 16/12/2026, CHN1-012)
            lista_, fonte_ = ARTILHEIROS[tp]
            for p_, c_, n_ in lista_:
                p_ = nome_final.get((tp, c_, _chave_grafia(p_)), p_)   # o nome dos gols (D-313)
                ar_l.append({"temporada": tp, "jogador": p_, "clube": c_, "gols": n_, "fonte": fonte_})
        elif gols_ed and autores_ed >= 0.95 * gols_ed:
            # o jogador pelo nome; dois jogadores do transfermarkt com o mesmo nome na temporada ficam à parte pelo id
            ids = defaultdict(set)
            for j in jogos:
                for g in j["gols"]:
                    if g.get("id_tm"):
                        ids[g["jogador"]].add(g["id_tm"])
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[(g["jogador"], g.get("id_tm") if len(ids[g["jogador"]]) > 1 else None)][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                lideres = [(p_, c) for (p_, _), c in por.items() if sum(c.values()) == topo]
                # D-324 (02/01/2027): a soma (conferida: 95% ou mais dos gols com autor) só fica com uma lista que dá o
                # mesmo jogador e o mesmo número: o infobox do artigo da temporada na Wikipédia en (outra fonte que a
                # RSSSF e o transfermarkt, de onde vêm os autores)
                nomes_w, gols_w = F.wiki.artilheiros(tp)
                artigo = f"{tp} Chinese {'Jia-A League' if int(tp) <= 2003 else 'Super League'}"
                if gols_w == topo and _mesmos_nomes([p_ for p_, _ in lideres], nomes_w):
                    for p_, c in lideres:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}) e Wikipédia en "
                                              f"{artigo} (top_goalscorer: {', '.join(nomes_w)}, {gols_w}) (D-324)"})
                else:
                    ed_l[-1]["observacao"] = "; ".join(filter(None, [ed_l[-1]["observacao"], (
                        f"artilheiro fora: a soma dos gols com autor ({autores_ed} de {gols_ed}) dá "
                        f"{', '.join(p_ for p_, _ in lideres)} ({topo}) e a Wikipédia en ({artigo}), "
                        f"{', '.join(nomes_w) or 'nada'} ({gols_w or '-'}): sem duas fontes iguais, uma fonte só (D-324)")]))
        n_liga = sum(1 for j in jogos if j["fase"] == r["fl"])
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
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
        "slug": "chn-1", "nome": "Campeonato Chinês", "nome_curto": "Chinês", "tipo": "liga", "nivel": 1,
        "pais": "CHN", "pais_nome": "China", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Chinês",
        "menu_painel": "China · 1ª divisão", "do_painel": "do Campeonato Chinês", "o_painel": "o Campeonato Chinês",
        "observacao": "Jia-A League (1994-2003) e Chinese Super League (2004 em diante); de 1951 a 1993 (amador e "
                      "semiprofissional) na parte 2"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "CHN", "nome": "China", "confederacao": "AFC"}])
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
