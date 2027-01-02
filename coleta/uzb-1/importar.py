"""Monta o pacote do Campeonato Uzbeque (uzb-1) em data/coleta/uzb-1/pacote/.

- Edições: as 35 temporadas de 1992 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026; o campeonato da república
  soviética, de 1926 a 1991, fica de fora), com o campeão da lista da RSSSF (campeoes.py) e o vice da tabela. 1992:
  título dividido entre Pakhtakor e Neftchi (D-07: campeao, co_campeao e vice vazio).
- Jogos: da RSSSF até 2007 e do ogol de 2008 em diante (a RSSSF completa os jogos que faltam no ogol e confere os
  placares); 2011 e 2012 só pelo ogol (a RSSSF só tem a tabela). Em 2018, a segunda fase (grupos do título e do
  rebaixamento) vem da RSSSF. A liga nunca teve mata-mata (o da página é da copa); a repescagem contra a 2ª divisão fica
  de fora. Data do ogol x RSSSF: vale a que o transfermarkt confirma (1ª revisão de 16/12/2026, UZB1-006 e UZB1-007);
  sem o transfermarkt, a da RSSSF quando a do ogol é a do dia seguinte. Em 1996, 1997, 1999, 2000 e 2001 os jogos que
  a RSSSF não tem vêm da matriz de resultados da Wikipédia ru, sem data (D-136, UZB1-014). Rodada com cabeçalho de
  vários dias na RSSSF (1997 e 1998; também "[Sep 30, Oct 1]", com dois meses, na rodada 27 de 1997): o jogo fica sem
  data, com "data entre ..." na observação (D-228, 25/12/2026); o 1º dia fica só por dentro, para a ordem (os ids não
  mudam). Jogo suspenso e completado depois (2019, 2 jogos): um jogo só, com a data do início e a nota (D-259;
  explicacoes.SUSPENSOS; o id segue a data do complemento).
- Fontes novas (pendências de fonte de 25/12/2026; fontes_novas): o site da liga (pfl.uz, 2016 e 2018 a 2026: estádio,
  público, cartões, hora local e autores) e as rodadas do transfermarkt (2007 a 2026: autores), só nos jogos com o
  mesmo placar e quando os gols somam o placar lado a lado. Os autores da RSSSF ficam. A hora do site só onde o
  calendário do transfermarkt dá a mesma (D-251, 26/12/2026; hora_do_site, extrair_tm_hora.py); nos outros, sem hora,
  com a nota. Cartão repetido no site (mesmo jogador, cor e minuto) entra uma vez só (RC5-317); gols corrigidos com
  prova em explicacoes.GOL_CORRIGE (RC5-315, RC5-317); estádio "Markaziy. Qarshi" do site vira "Markaziy (Qarshi)"
  (RC5-318).
- Classificação: a tabela final da RSSSF, com o campeão em cima; em 2018, a do grupo do título (1º a 6º) e a do grupo
  do rebaixamento (7º a 12º). Rebaixado: "Relegated" na tabela; "Relegation Playoff" só quando o clube não está na
  edição seguinte; os casos fora da regra (readmitidos, licença negada, desistências) em explicacoes.SITUACAO.
- Conferência: a tabela calculada dos jogos contra a da RSSSF (em 2018, a da primeira fase); a tabela da RSSSF contra
  a da Wikipédia; RSSSF x ogol nos placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- 3º recado de 02/01/2027: o jogo dado sem gols com vencedor é W.O. (wo_m/wo_v): os 7 do Obod de 2017 ("awarded 0-0
  loss") e o "+:-" de 2001 (antes 3-0; RC5-658). Artilheiros (D-324): todos com duas fontes; os que eram só pela soma
  ganham a 2ª (explicacoes.SEGUNDA_FONTE: oeztops da RSSSF, Wikipédias ru e en).

Uso: python coleta/uzb-1/importar.py [temporada ...]   (ex.: 1992 2018)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import wiki_ru  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_uzb import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, GOL_CORRIGE, JOGO_CORRIGE, MATRIZ_RU,  # noqa: E402
                         NOME_GOL, NOME_UNICO, NOTA_CLUBE, NOTA_EDICAO, OBS_LINHA, PUNICAO, RSSSF_JOGO, SEGUNDA_FONTE, SEM_ARTILHEIRO,
                         SITUACAO, SUSPENSOS, TABELA_CORRIGE, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "uzb-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Segunda fase": 1}
TEXTO_TEMPORADA = {
    "1992": "título dividido entre Pakhtakor e Neftchi Farg'ona, os dois com 51 pontos (RSSSF: \"Champions\" nos dois; "
            "sem jogo extra); o Pakhtakor fica em campeão por ser o 1º da tabela da RSSSF (saldo de gols) e o Neftchi em "
            "co-campeão (D-07)",
    "1997": "a RSSSF não tem as rodadas 1 a 7 (a página começa na rodada 8) e o ogol não tem os jogos: os 64 jogos que "
            "faltam vêm da matriz de resultados da Wikipédia ru, sem data (D-136)",
    "2018": "primeira fase em turno e returno (12 clubes, 22 rodadas) e segunda fase em dois grupos de 6 (título e "
            "rebaixamento), em turno e returno, com os jogos da primeira fase entre os 6 contando na tabela do grupo; a "
            "classificação é a das tabelas finais dos grupos (RSSSF)",
}


def intervalo(dias: str) -> str:
    """Os dias do cabeçalho em texto ("16 e 17/07", "4 a 6/09", "18, 19 e 20/03") -> o 1º e o último ("16 e 17/07",
    "4 e 6/09", "18 e 20/03"), para a nota "data entre ..." da D-228. Com o mês nos dois ("30/09 e 01/10", 1997), fica
    como está."""
    if re.fullmatch(r"\d{2}/\d{2} e \d{2}/\d{2}", dias):
        return dias
    m = re.fullmatch(r"(\d{1,2})\D.*?(\d{1,2}/\d{2})", dias)
    return f"{m.group(1)} e {m.group(2)}" if m else dias


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols (como a tabela da
    RSSSF de 1992, 1994 e 1995; explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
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
    if tp in NOTA_EDICAO:
        r["obs"].append(NOTA_EDICAO[tp])
    for (ano, _), (antes, depois, motivo) in CONSERTA_TEXTO.items():   # os consertos da página da RSSSF, um a um
        if ano == tp:
            limpa = lambda s: re.sub(r"\s+", " ", s.replace("\n", " / ")).strip()
            r["obs"].append(f"página da RSSSF corrigida: \"{limpa(antes)}\" vira \"{limpa(depois)}\" ({motivo})")
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if not tab or all(x.get("v") is None for x in tab):
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    # números errados na tabela da RSSSF (explicacoes.TABELA_CORRIGE): corrigidos na classificação e na conferência; a
    # tabela publicada fica como a RSSSF escreve
    tab_pub = tab
    fix = {c: v for (t_, c), v in TABELA_CORRIGE.items() if t_ == tp}
    if fix:
        tab = [dict(x, **{k: v for k, v in fix[x["clube"]].items() if k != "motivo"}) if x["clube"] in fix else x for x in tab]
        for c, v in fix.items():
            r["obs"].append(f"{c}: " + ", ".join(f"{k} = {n}" for k, n in v.items() if k != "motivo")
                            + " na classificação (" + v["motivo"] + ")")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    # correções com prova nos jogos da RSSSF (explicacoes.RSSSF_JOGO)
    for j in rj:
        c = RSSSF_JOGO.get((tp, j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data'] or 'sem data'}): "
                            + ("corrigido: " if muda else "divergência: ") + c["motivo"])
            if c.get("manter_ordem"):   # a data antiga só para a ordem dos jogos (os ids não mudam; RC5-319)
                j["data_ordem"] = j["data"]
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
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
            if "data" in muda:   # a data antiga só para a ordem dos jogos (os ids não mudam)
                j["data_ordem"] = j["data"]
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga": em 2018, a da primeira fase (as dos grupos contam os jogos da primeira
    # fase entre os 6)
    tab_liga = F.rsssf_tabela_2018_fase1() if tp == "2018" else tab
    if tab_liga and all(x["jogos"] for x in tab_liga):
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    if tp == "2018" and r["esperados"]:   # + os jogos da segunda fase: 10 por clube em cada grupo de 6
        r["esperados_total"] += sum(x["jogos"] - 10 for x in tab) // 2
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
    # os jogos que a RSSSF não tem, pela matriz de resultados da Wikipédia ru, sem data (D-136, UZB1-014)
    if tp in MATRIZ_RU and r["fonte_jogos"] == "RSSSF":
        tem = {(j["mandante"], j["visitante"]) for j in liga}
        novos = [F._novo(m, v, gm, gv, None, "Wikipédia ru", f"wikipedia-ru:{tp}",
                         obs=["jogo da matriz de resultados da Wikipédia ru (artigo da temporada), sem data: a RSSSF não "
                              "tem o jogo (D-136)"])
                 for (m, v), (gm, gv) in sorted(wiki_ru.placares(int(tp)).items()) if (m, v) not in tem]
        assert esperados and len(liga) + len(novos) == esperados, (tp, len(liga), len(novos), esperados)
        liga += novos
        r["fonte_jogos"] = "RSSSF e Wikipédia ru"
        r["obs"].append(f"{len(novos)} jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; "
                        f"D-136): {MATRIZ_RU[tp]}")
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
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None}
    idx = casar(liga, rj)
    wr = F.wiki_resultados(tp)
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
    # data do ogol x data da RSSSF. 1) Vale a que o transfermarkt confirma, qualquer que seja a diferença (1ª revisão de
    # 16/12/2026: UZB1-006, 74 jogos em que o ogol dá outra data, em 2020 o 1º dia da rodada em todos os jogos; UZB1-007,
    # 2015, em que a RSSSF é que trocou os dois dias da rodada). 2) Sem o transfermarkt (ou se ele dá uma terceira data),
    # a da RSSSF quando a do ogol difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão de 03/12/2026,
    # IRN1-002 e UAE1-006) ou cai fora da temporada
    tmd = F.tm_datas(tp)
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = pelo_tm = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"] or x["data"] == j["data"]:
                continue
            t = tmd.get((j["mandante"], j["visitante"]), [])
            if x["data"] in t:
                j["obs"].append(f"data da RSSSF e do transfermarkt (o ogol dá {j['data']})")
                j["data"] = x["data"]
                # RC5-613: o suspenso e completado depois fica com a data do início (D-259, no main): não conta aqui
                pelo_tm += (tp, j["data"], j["mandante"], j["visitante"]) not in SUSPENSOS
                continue
            if j["data"] in t:   # o transfermarkt confirma a do ogol
                continue
            fora = not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += (tp, j["data"], j["mandante"], j["visitante"]) not in SUSPENSOS   # RC5-613
        if pelo_tm:
            r["obs"].append(f"{pelo_tm} data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma)")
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
            if j["data"] in tmd.get((j["mandante"], j["visitante"]), []):   # o transfermarkt confirma a do ogol
                continue
            dobra = any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
            livre = all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"]))
            if dobra and livre:
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']}, quando um dos clubes tem outro jogo)")
                j["data"] = x["data"]
                trocadas += (tp, j["data"], j["mandante"], j["visitante"]) not in SUSPENSOS   # RC5-613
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
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
            for g in j["gols"]:   # grafias do mesmo jogador (explicacoes.NOME_GOL, UZB1-013)
                g["jogador"] = NOME_GOL.get((tp, g["clube"], g["jogador"]), g["jogador"])
    # site da liga e transfermarkt: estádio, público, hora, cartões e os autores que faltam (pendências de 25/12/2026)
    fontes_novas(tp, liga, r)
    # gols das fontes novas corrigidos com prova (explicacoes.GOL_CORRIGE; RC5-315 e RC5-317)
    usados_gc = set()
    for j in liga:
        vistos = Counter()
        for g in j["gols"]:
            vistos[(g["jogador"], g["minuto"])] += 1
            k = (tp, j["mandante"], j["visitante"], g["jogador"], g["minuto"], vistos[(g["jogador"], g["minuto"])])
            c = GOL_CORRIGE.get(k)
            if c:
                g.update({x: v for x, v in c.items() if x in ("jogador", "tipo", "minuto")})
                j["obs"].append("gol corrigido: " + c["motivo"])
                usados_gc.add(k)
    for k in GOL_CORRIGE:
        if k[0] == tp and k not in usados_gc:
            raise SystemExit(f"GOL_CORRIGE sem o gol no pacote: {k}")
    # RC5-348: uma grafia só por jogador nos gols e nos cartões, a dos artilheiros (explicacoes.NOME_UNICO)
    for chave, rotulo in (("gols", "gols"), ("cartoes", "cartões")):
        unico = Counter()
        for j in liga:
            for g in j.get(chave) or []:
                if g["jogador"] in NOME_UNICO:
                    unico[(g["jogador"], NOME_UNICO[g["jogador"]])] += 1
                    g["jogador"] = NOME_UNICO[g["jogador"]]
        if unico:
            r["obs"].append(f"{rotulo} com a grafia da Wikipédia en (RC5-318, RC5-348): "
                            + ", ".join(f"{a} -> {b} ({n})" for (a, b), n in sorted(unico.items())))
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
    # tabela da RSSSF (como ela publica, sem TABELA_CORRIGE) x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        pub0 = {x["clube"]: x for x in (tab_liga if tp == "2018" else tab_pub) if x.get("v") is not None and x.get("gp") is not None}
        for c, x in pub0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    r["clf"], r["pub"] = classificacao(tp, of, tab, tab_pub, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    r["difs"] += r.pop("difs_fontes", [])
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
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


TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Own goal": "contra", "Own-goal": "contra"}
PFL_GOL = {1: "normal", 2: "penalti", 8: "contra"}   # tipos do site da liga (baixar_pfl.py)
PFL_CARTAO = {4: "amarelo", 5: "vermelho", 7: "vermelho"}   # 7 = segundo amarelo (expulsão), como na K League: o
# amarelo de antes fica e o 7 vira o vermelho; quando o site dá também o 5 no mesmo minuto, fica um vermelho só (RC5-317)
FUSO = 5   # Uzbequistão: UTC+5 o ano todo desde 1992 (sem horário de verão)


def _minuto(mi, ac):
    mi = mi or None   # "0" = minuto desconhecido
    if mi and mi > 90 and ac is None:
        return 90, mi - 90
    return mi, ac


def _perto(j: dict, x: dict, dias: int = 7) -> bool:
    return bool(j["data"] and x["data"]) and abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) <= dias


def _votos(ext: list[dict], liga: list[dict]) -> dict[str, str]:
    """Nome da fonte -> clube do pacote, pelos jogos de mesmo placar com até 1 dia de diferença (vale com 3 votos)."""
    votos = defaultdict(Counter)
    for t in ext:
        for j in liga:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and _perto(j, t, 1):
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"dois nomes da fonte para o mesmo clube: {mapa}")
    return mapa


def hora_do_site(tp: str, jogos: list[dict], r: dict) -> None:
    """D-251 (26/12/2026): a hora de início do site da liga (pfl.uz, em UTC; 2018 a 2026) só onde o calendário do
    transfermarkt (extrair_tm_hora.py) dá a mesma, ao minuto; nos outros jogos com hora no site, sem hora, com a nota;
    fora de 12:00-23:00 em Tashkent (a hora de lançamento do resultado no site, 2020 e 2018), sempre sem hora e sem nota.
    Aqui entram também os jogos do site ainda sem resultado lançado (0-0 sem nenhum lance, 2018 e 2020), que têm a hora
    marcada: os nomes do site são ligados aos do pacote por votos do mesmo dia (sem o placar), e o jogo tem de ser o único
    do par no dia, no site (sem contar a linha fora de 12:00-23:00; RC5-347) e no pacote. Como na conferência da revisão (revisao/RC6/AS7/hora_pfl_tm.py), o jogo do
    transfermarkt tem o mesmo dia e o mesmo placar do pacote."""
    tmh = F.tm_hora(tp)
    pf = []
    for p in F.pfl(tp):
        if p["inicio_utc"]:
            h = datetime.fromisoformat(p["inicio_utc"].replace("Z", "+00:00")) + timedelta(hours=FUSO)
            pf.append(dict(p, data=h.date().isoformat(), hora=h.strftime("%H:%M"), utc=p["inicio_utc"][:16]))
    if not pf or not tmh:
        return
    votos = defaultdict(Counter)
    for p in pf:
        for j in jogos:
            if p["data"] == j["data"]:
                votos[p["m"]][j["mandante"]] += 1
                votos[p["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{tp}: dois nomes do site da liga para o mesmo clube: {mapa}")
    por_dia = defaultdict(list)
    for p in pf:
        if p["m"] in mapa and p["v"] in mapa:
            por_dia[(mapa[p["m"]], mapa[p["v"]], p["data"])].append(p)
    no_pacote = Counter((j["mandante"], j["visitante"], j["data"]) for j in jogos)
    n = Counter()
    for j in jogos:
        chave = (j["mandante"], j["visitante"], j["data"])
        ps = por_dia.get(chave, [])
        # RC5-347: o site tem às vezes 2 linhas do jogo no dia (2020, rodada 20: o 0-0 sem lance lançado às ~19:35 UTC,
        # 00:35 em Tashkent, e o jogo de verdade); a linha fora de 12:00-23:00 sai antes do teste de unicidade
        dentro = [p for p in ps if 12 <= int(p["hora"][:2]) <= 23]
        if no_pacote[chave] != 1 or len(dentro) > 1 or (not dentro and len(ps) != 1):
            continue
        if not dentro:
            n["fora"] += 1
            continue
        p = dentro[0]
        ts = [t for t in tmh.get((j["mandante"], j["visitante"]), []) if (t["gm"], t["gv"]) == (j["gm"], j["gv"])
              and _perto(j, t, 1)]
        if any(t["utc"] == p["utc"] and t["data"] == j["data"] for t in ts):
            j["hora"] = p["hora"]
            n["igual"] += 1
        elif ts:
            t = min(ts, key=lambda t: t["data"] != j["data"])
            th = datetime.fromisoformat(t["utc"]) + timedelta(hours=FUSO)
            quando = f"{th:%H:%M}" if th.date().isoformat() == j["data"] else f"{th:%d/%m} às {th:%H:%M}"
            j["obs"].append(f"hora: o site da liga e o transfermarkt discordam (site {p['hora']}, transfermarkt {quando}, hora "
                            "de Tashkent; D-251)")
            n["dif"] += 1
        else:
            j["obs"].append(f"hora: o transfermarkt não tem a hora do jogo para conferir a do site da liga ({p['hora']}, hora de "
                            "Tashkent; D-251)")
            n["sem"] += 1
    r["obs"].append(f"hora de início pelo site da liga (pfl.uz) em {n['igual']} jogos, onde o transfermarkt dá a mesma (D-251); "
                    f"sem hora em {n['dif']} em que os dois discordam, em {n['sem']} sem a hora do transfermarkt para conferir"
                    + (f" e em {n['fora']} com a hora do site fora de 12:00-23:00 (hora de lançamento do resultado)" if n["fora"] else ""))


def fontes_novas(tp: str, liga: list[dict], r: dict) -> None:
    """Pendências de fonte de 25/12/2026. 1) Site da liga (pfl.uz, baixar_pfl.py; 2016 e 2018 a 2026): no jogo casado
    (mesmo par, data até 7 dias) e com o mesmo placar, entram o estádio, o público (quando o pacote não tem), os cartões
    e os autores (a hora do site vai em hora_do_site, D-251), quando o jogo ainda não tem e os gols do site
    somam o placar lado a lado (gol contra: o site põe o clube do jogador; no pacote vai o clube que ganhou o gol).
    2) Transfermarkt (baixar_tm_gols.py; 2007 a 2026): os autores dos jogos que ainda ficam sem, só quando o placar é o
    do pacote e os gols contam o placar passo a passo até o placar final (como no ksa-1). Os autores da RSSSF ficam."""
    jogos = [j for j in liga if j["gm"] is not None and not j.get("awd")]
    r["difs_fontes"] = []   # vão para o fim de r["difs"] (depois das da tabela), no fim de edicao()
    pf = []
    for p in F.pfl(tp):
        if not p["inicio_utc"] or p["gm"] is None:
            continue
        if not (p["gm"] or p["gv"]) and not p["lances"]:   # 0-0 sem nenhum lance: jogo ainda não lançado no site (2018, 2020)
            continue
        h = datetime.fromisoformat(p["inicio_utc"].replace("Z", "+00:00")) + timedelta(hours=FUSO)
        pf.append(dict(p, data=h.date().isoformat(), hora=h.strftime("%H:%M")))
    mapa = _votos(pf, jogos) if pf else {}
    ext = [dict(p, mandante=mapa[p["m"]], visitante=mapa[p["v"]]) for p in pf if p["m"] in mapa and p["v"] in mapa]
    idx = casar(jogos, ext)
    ok = dif = outra_data = mesmo_dia = est = pub = cart = repetidos = 0
    cand = defaultdict(dict)   # id(jogo) -> {"pfl": gols, "tm": gols}: os autores de cada fonte que fecham com o placar
    for j in jogos:
        p = idx.get(id(j))
        if not p or not _perto(j, p):
            continue
        if (p["gm"], p["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs_fontes"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (site da liga {p['gm']}-{p['gv']})")
            continue
        ok += 1
        if p["data"] == j["data"]:
            mesmo_dia += 1
        else:
            outra_data += 1
        if p["estadio"]:   # "Markaziy. Qarshi" (estádio. cidade, grafia do site) -> "Markaziy (Qarshi)" (RC5-318)
            j["estadio"], est = re.sub(r"^(.+?)\. +(.+)$", r"\1 (\2)", p["estadio"].strip()), est + 1
        if p["publico"] and not j["publico"]:
            j["publico"], pub = p["publico"], pub + 1
        lados = (j["mandante"], j["visitante"])
        for l in p["lances"]:
            if l["tipo"] in PFL_CARTAO and l["lado"] and l["jogador"]:
                mi, ac = _minuto(l["minuto"], l["acrescimo"])
                # RC5-317: o mesmo cartão duas vezes no site (o lance repetido, ou o 2º amarelo, tipo 7, e o vermelho,
                # tipo 5, no mesmo minuto): fica um (jogo, jogador, cor, minuto)
                if any((x["jogador"], x["cor"], x["minuto"], x["acrescimo"]) == (l["jogador"], PFL_CARTAO[l["tipo"]], mi, ac)
                       for x in j["cartoes"]):
                    repetidos += 1
                    continue
                j["cartoes"].append({"clube": lados["mv".index(l["lado"])], "jogador": l["jogador"], "minuto": mi, "acrescimo": ac,
                                     "cor": PFL_CARTAO[l["tipo"]], "fonte": "site da liga (pfl.uz)"})
                cart += 1
        gols = []
        for l in p["lances"]:
            if l["tipo"] not in PFL_GOL:
                continue
            if not l["lado"] or not l["jogador"]:
                gols = None
                break
            lado = "mv".index(l["lado"])
            if l["tipo"] == 8:   # gol contra: o site dá o clube do jogador
                lado = 1 - lado
            mi, ac = _minuto(l["minuto"], l["acrescimo"])
            gols.append({"clube": lados[lado], "jogador": l["jogador"], "minuto": mi, "acrescimo": ac, "tipo": PFL_GOL[l["tipo"]],
                         "fonte": "site da liga (pfl.uz)"})
        if gols and sum(g["clube"] == j["mandante"] for g in gols) == j["gm"] and sum(g["clube"] == j["visitante"] for g in gols) == j["gv"]:
            cand[id(j)]["pfl"] = sorted(gols, key=lambda g: (g["minuto"] or 0, g["acrescimo"] or 0))
    tm = F.tm_gols(tp)
    idx = casar(jogos, tm)
    ok_tm = dif_tm = 0
    for j in jogos:
        t = idx.get(id(j))
        if not t or not _perto(j, t):
            continue
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif_tm += 1
            r["difs_fontes"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok_tm += 1
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = _minuto(l["minuto"], l["acrescimo"])
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": re.sub(r"\s+", " ", l["jogador"]).strip(" .,'"),
                         "minuto": mi, "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt"})
            antes = agora
        if gols and antes == (j["gm"], j["gv"]):
            cand[id(j)]["tm"] = gols
    # os autores: os da RSSSF ficam; nos jogos sem eles, os do site da liga e depois os do transfermarkt
    com = Counter()
    for j in jogos:
        if j["gols"]:
            continue
        for fonte in ("pfl", "tm"):
            if fonte in cand[id(j)]:
                j["gols"] = [dict(g) for g in cand[id(j)][fonte]]
                com[fonte] += 1
                break
    # o mesmo jogador com a grafia de cada fonte ("Dragan Cheran" no site, "Dragan Ceran" no transfermarkt, "Dragan
    # Ćeran" na RSSSF): na temporada, a grafia é a da RSSSF (ou, sem ela, a da fonte com mais gols no pacote); as outras
    # vão para ela pelos jogos
    # em que as duas fontes têm os gols (mesmo clube e mesmo minuto, um a um)
    grafia = Counter(g["fonte"] for j in jogos for g in j["gols"])
    if len(grafia) > 1:
        principal = "RSSSF" if grafia["RSSSF"] else grafia.most_common(1)[0][0]   # a grafia da RSSSF não muda
        votos = defaultdict(Counter)
        for j in jogos:
            fontes = {"RSSSF": j["gols"] if j["gols"] and j["gols"][0]["fonte"] == "RSSSF" else None,
                      "site da liga (pfl.uz)": cand[id(j)].get("pfl"), "transfermarkt": cand[id(j)].get("tm")}
            base = fontes.get(principal)
            if not base:
                continue
            for f_, outra in fontes.items():
                if f_ == principal or not outra or len(outra) != len(base):
                    continue
                a = sorted(base, key=lambda g: (g["clube"], g["minuto"] or 0, g["acrescimo"] or 0))
                b = sorted(outra, key=lambda g: (g["clube"], g["minuto"] or 0, g["acrescimo"] or 0))
                if all(x["clube"] == y["clube"] and x["minuto"] and x["minuto"] == y["minuto"] for x, y in zip(a, b)):
                    for x, y in zip(a, b):
                        votos[(f_, y["clube"], y["jogador"])][x["jogador"]] += 1
        alias = {k: c.most_common(1)[0][0] for k, c in votos.items()}
        trocas = 0
        for j in jogos:
            for g in j["gols"]:
                novo_ = alias.get((g["fonte"], g["clube"], g["jogador"]))
                if g["fonte"] != principal and novo_ and novo_ != g["jogador"]:
                    g["jogador"], trocas = novo_, trocas + 1
        if trocas:
            r["obs"].append(f"{trocas} gol(s) com o nome do jogador na grafia da fonte principal da temporada ({principal}), "
                            "pelos jogos em que as duas fontes têm os gols")
    if pf:
        r["conf"]["site da liga"] = (ok, dif)
        r["obs"].append(f"site da liga (pfl.uz): {ok} jogos com o mesmo placar ({dif} com outro); mesmo dia em "
                        f"{mesmo_dia} (em {outra_data} o site dá outro dia), estádio em {est}, "
                        f"público em {pub}, {cart} cartões"
                        + (f" ({repetidos} repetido(s) no site fora: o mesmo jogador, cor e minuto)" if repetidos else "")
                        + f" e os autores de {com['pfl']} jogos")
        hora_do_site(tp, jogos, r)
    if tm:
        r["conf"]["transfermarkt"] = (ok_tm, dif_tm)
        if com["tm"]:
            r["obs"].append(f"autores dos gols de {com['tm']} jogos pelo transfermarkt (só onde o placar dele é o do pacote e os "
                            "gols contam o placar passo a passo)")


@lru_cache(maxsize=None)
def clubes_da_edicao(tp: str) -> frozenset:
    """Os clubes da tabela final da temporada (vazio quando ela não está no pacote): quem jogou a repescagem e não está
    na edição seguinte caiu."""
    tabs = F.rsssf_tabelas(tp)
    tab = tabs[0] if tabs else []
    if not tab or all(x.get("v") is None for x in tab):
        tab = tabela_da_wiki(tp) or tab
    return frozenset(x["clube"] for x in tab)


def situacao(tp: str, x: dict) -> tuple[bool, str]:
    """(rebaixado?, nota) da linha da tabela da RSSSF. "Relegated" = rebaixado; "Relegation Playoff" (ou "play-off", com
    hífen, como em 2005: UZB1-001) = rebaixado só quando o clube não está na edição seguinte (UZB1-012); os casos fora da
    regra vêm de explicacoes.SITUACAO (UZB1-011, UZB1-012, UZB1-018). Trava: um rebaixado que está na edição seguinte, ou
    um clube que sai da liga sem nota, para a montagem."""
    obs = x.get("obs") or ""
    prox = clubes_da_edicao(str(int(tp) + 1))
    nota = ""
    caiu = bool(re.search(r"(?i)relegat", obs))
    if caiu and re.search(r"(?i)play-?off", obs):
        caiu = bool(prox) and x["clube"] not in prox
        nota = ("na zona da repescagem (RSSSF); caiu: não está na edição seguinte" if caiu else
                "na zona da repescagem (RSSSF); ficou na 1ª divisão: está na edição seguinte") if prox else \
            "na zona da repescagem (RSSSF; a edição seguinte não está no pacote)"
    s = SITUACAO.get((tp, x["clube"]))
    if s:
        if s[0] is not None:
            caiu = s[0] == "rebaixado"
        nota = s[1]
    if caiu and x["clube"] in prox and not (s and s[0] == "rebaixado"):   # D-319: caiu em campo e ficou, com a nota
        raise SystemExit(f"{tp} {x['clube']}: rebaixado na tabela e na edição seguinte (explique em explicacoes.SITUACAO)")
    if prox and not caiu and x["clube"] not in prox and not nota:
        raise SystemExit(f"{tp} {x['clube']}: saiu da liga sem rebaixamento e sem nota (explique em explicacoes.SITUACAO)")
    return caiu, nota


def classificacao(tp: str, of: dict, tab: list, tab_pub: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    publicadas = [(("Segunda fase", F.FASE_2018[x["bloco"]]) if x["bloco"] in F.FASE_2018 else ("Liga", ""), x)
                  for x in tab_pub]
    if tp == "2018":   # a da primeira fase também (é a que confere os jogos da fase "Liga")
        publicadas = [(("Liga", ""), x) for x in F.rsssf_tabela_2018_fase1()] + publicadas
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
        notas = [obs_linha[x["clube"]]] if x["clube"] in obs_linha else []
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            motivo = PUNICAO.get((tp, x["clube"]))   # UZB1-019
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; "
                            + (motivo or "punição ou bônus") + ")")
            if motivo:
                notas.append(motivo)
        caiu, nota = situacao(tp, x)
        notas += [n for n in (nota, OBS_LINHA.get((tp, x["clube"])), NOTA_CLUBE.get(x["clube"])) if n]
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(notas)})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "grupos", "pontos_corridos", 2))   # 2018: os grupos do título e do rebaixamento
    return saida


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif tp == "2018":
        s = "primeira fase em pontos corridos (12 clubes) e segunda fase em dois grupos de 6 (título e rebaixamento)"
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
    nome = "Oliy Liga" if int(tp) <= 2017 else "Super Liga"
    return f"{nome} {tp}"


def _chave_nome(n: str) -> str:
    """O nome sem acento, apóstrofo, hífen, ponto, espaço e maiúscula, para achar as grafias do mesmo jogador."""
    n = "".join(c for c in unicodedata.normalize("NFKD", n) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", n.lower().replace("ı", "i"))


def juntar_grafias(res: list[dict]) -> None:
    """RC5-611 e D-313 (02/01/2027): um nome só por jogador nos gols e nos cartões. As grafias que só diferem por acento,
    apóstrofo, hífen, ponto, espaço ou maiúscula ("Kel'dyyev" e "Keldyyev", "Witaliý" e "Witaliy Alekperow") se juntam
    no mesmo clube e temporada e, entre temporadas, só no mesmo clube em temporadas seguidas do pacote; fica a grafia
    mais usada no trecho (gols e cartões juntos; no empate, a com os sinais, a mais fiel ao original). Na dúvida (outro
    clube, temporada pulada, iniciais, transliteração diferente), ficam separados."""
    ordem = {r["tp"]: k for k, r in enumerate(res)}
    uso: dict[tuple, dict[str, Counter]] = defaultdict(lambda: defaultdict(Counter))
    for r in res:
        for j in r["jogos"]:
            for x in (j.get("gols") or []) + (j.get("cartoes") or []):
                if x.get("jogador"):
                    uso[(x["clube"], _chave_nome(x["jogador"]))][r["tp"]][x["jogador"]] += 1
    troca: dict[tuple, str] = {}   # (temporada, clube, grafia) -> grafia única
    for (cl, _), por_t in uso.items():
        ts = sorted(por_t, key=ordem.get)
        trechos, atual = [], [ts[0]]
        for a, b in zip(ts, ts[1:]):
            if ordem[b] == ordem[a] + 1:
                atual.append(b)
            else:
                trechos.append(atual)
                atual = [b]
        trechos.append(atual)
        for tr in trechos:
            soma = sum((por_t[t] for t in tr), Counter())
            if len(soma) < 2:
                continue
            certo = max(soma, key=lambda n: (soma[n], sum(not (c.isascii() and c.isalnum()) and c != " " for c in n), n))
            for t in tr:
                for n in por_t[t]:
                    if n != certo:
                        troca[(t, cl, n)] = certo
    for r in res:
        feito = Counter()
        for j in r["jogos"]:
            for x in (j.get("gols") or []) + (j.get("cartoes") or []):
                novo = troca.get((r["tp"], x["clube"], x.get("jogador")))
                if novo:
                    feito[(x["jogador"], novo)] += 1
                    x["jogador"] = novo
        if feito:
            r["obs"].append("grafias do mesmo jogador juntadas (RC5-611, D-313): "
                            + ", ".join(f"{a} -> {b} ({n})" for (a, b), n in sorted(feito.items())))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    res = [edicao(o) for o in lista() if not so or o["temporada"] in so]
    if not so:   # entre temporadas precisa de todas
        juntar_grafias(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l, ca_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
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
            data = j["data"]
            if j.get("varios_dias"):   # UZB1-009 e D-228 (25/12/2026): sem data, com o intervalo na observação
                data = ""
                obs.append(f"data entre {intervalo(j['varios_dias'])} (a página dá só o intervalo)")
            gols_texto = j.get("gols_texto", "")
            d_susp = SUSPENSOS.get((tp, j["data"], j["mandante"], j["visitante"]))
            if d_susp:   # D-259: a data do início (o id fica o da ordem pela data do complemento)
                obs = [o for o in obs if not o.startswith("data da ")]
                obs.append(f"suspenso em {d_susp[8:]}/{d_susp[5:7]}/{d_susp[:4]} e completado em "
                           f"{data[8:]}/{data[5:7]}/{data[:4]}")
                data = d_susp
                if gols_texto in ("second half", "remaining 38'"):
                    gols_texto = ""
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor") and j.get("sem_placar"):   # "+:-" (2001): W.O. sem gols (D-15, D-229)
                    obs.append(f"W.O. para o {j['vencedor']} (RSSSF: \"{j['obs_fonte']}\", só o vencedor); fica sem placar: a "
                               "tabela da RSSSF conta a vitória e não conta gols")
                elif j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
                # código comum (a), D-229 (RC5-658): o jogo dado sem gols COM vencedor ("awarded 0-0 loss to Obod", 2017) é
                # W.O. (wo_m/wo_v), não "awd" ("awd" sem gols é só a derrota dada aos dois)
                if j.get("vencedor") and j["gm"] is None:
                    if j["vencedor"] not in (j["mandante"], j["visitante"]):
                        raise SystemExit(f"{tp}: vencedor {j['vencedor']!r} fora do jogo {j['mandante']} x {j['visitante']}")
                    esp = "wo_m" if j["vencedor"] == j["mandante"] else "wo_v"
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": data,
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": j.get("estadio"), "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": gols_texto,
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for c_ in j["cartoes"]:
                ca_l.append(dict(c_, partida_id=pid))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        if tp in ARTILHEIRO:   # a lista da RSSSF conferida com a Wikipédia ru (D-75; UZB1-013 e UZB1-021)
            ar_l += [{"temporada": tp, "jogador": n, "clube": c, "gols": g, "fonte": f} for n, c, g, f in ARTILHEIRO[tp]]
        elif tp in SEM_ARTILHEIRO:
            r["obs"].append("sem artilheiro: " + SEM_ARTILHEIRO[tp])
        elif gols_ed and autores_ed >= 0.95 * gols_ed:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                achados = [(p_, c.most_common(1)[0][0]) for p_, c in por.items() if sum(c.values()) == topo]
                # a 2ª fonte (D-75, RC5-316) e a grafia do pacote (RC5-318): a soma tem de dar o jogador e o número dela
                seg = {n: (exib, g, f) for n, exib, g, f in SEGUNDA_FONTE.get(tp, [])}
                if seg and (set(seg) != {p_ for p_, _ in achados} or any(g != topo for _, g, _ in seg.values())):
                    raise SystemExit(f"{tp}: a soma dá {achados} com {topo} gols; SEGUNDA_FONTE dá {seg}")
                for p_, c_ in achados:
                    exib, _, f = seg.get(p_, (p_, None, ""))
                    ar_l.append({"temporada": tp, "jogador": exib, "clube": c_, "gols": topo,
                                 "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})" + (f" e {f}" if f else "")})
        n_liga = sum(1 for j in jogos if j["fase"] == "Liga")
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
        "slug": "uzb-1", "nome": "Campeonato Uzbeque", "nome_curto": "Uzbeque", "tipo": "liga", "nivel": 1,
        "pais": "UZB", "pais_nome": "Uzbequistão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Uzbeque",
        "menu_painel": "Uzbequistão · 1ª divisão", "do_painel": "do Campeonato Uzbeque", "o_painel": "o Campeonato Uzbeque",
        "observacao": "Oliy Liga (1992-2017) e Super Liga (2018 em diante); desde a independência (o campeonato da "
                      "república soviética, de 1926 a 1991, não entra)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "UZB", "nome": "Uzbequistão", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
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
