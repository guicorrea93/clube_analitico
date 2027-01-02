"""Monta o pacote do Campeonato Norte-Coreano (prk-1) em data/coleta/prk-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1985 a 2025/26, 41 edições: a lista de campeões
  da RSSSF de 1985 a 2023/24, mais 2017, 2024/25 e 2025/26 pela Wikipédia e pelo ogol; 2020/21 sem edição; 1984 fora;
  fora também a era antiga, 1947-1960, as copas e os "Prizes"). Campeão: campeoes.py. A temporada é o ano civil até
  2017 e "2017/18" em diante (dezembro a outubro).
  - só o campeão (sem tabela nem jogos em fonte nenhuma): 1985 a 1994, 1997 a 2001, 2003 a 2006, 2008, 2009 e 2025/26;
  - só o pódio (às vezes com os números do campeão): 2002, 2010, 2014, 2015, 2016, 2017, 2021/22 a 2024/25;
  - só a tabela: 1995 (completa) e 1996 (os três primeiros, só jogos e pontos);
  - em fases (parte2.py): 2007 (o mata-mata), 2011 (o quadrangular final, só a tabela) e 2012 (grupos e mata-mata, pela
    Wikipédia);
  - com os jogos (LIGA): 2013 (38 de 45), 2017/18 (completa), 2018/19 (152, todos os jogados) e 2019/20 (abandonada,
    35 jogos).
- Jogos: da RSSSF (as rodadas, com a data quando a página dá um dia só); em 2017/18 o mando e os jogos que faltam pela
  matriz de resultados da Wikipédia; em 2012, da Wikipédia; os autores dos gols das caixas de jogo da Wikipédia (2012 e
  2013), só quando estão todos.
- Classificação: a tabela da RSSSF, com o pódio da lista em cima (2013: a tabela dos jogos conhecidos e o pódio da "Top
  Final Table").
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
  contra a matriz da Wikipédia (2017/18) e as caixas de jogo (2013); o campeão da lista contra o da Wikipédia e o do
  ogol (o ogol não tem jogos desta liga: todas as edições são "só o campeão").
- Bloco de regras comuns (30/12/2026): D-228 no formato comum ("data entre ... (a página dá só o intervalo)", 2017/18
  e 2018/19); D-246 (o dia com "?" fica, 2018/19); a ordem de 2012 pelos pontos por jogo (D-263, D-247; parte2.py).
- Pendências de fonte e rebaixamento (30/12/2026): os dois jogos de 2014 que a KCNA prova serem da liga (JOGOS_KCNA),
  os números do campeão de 2015 pela KCNA (NUMEROS_CAMPEAO) e o rebaixado de 2018/19 (REBAIXADO; a RSSSF não marca
  rebaixados nas tabelas com os clubes todos); artilheiros só com duas fontes (D-75: fica o de 2021/22; ARTILHEIRO_FORA).
- Revisão de 02/01/2027: o Myohyangsan de 2013 rebaixado pela Wikipédia, como o Kalmaegi (PRK1-001); os rebaixados das
  edições só com o campeão ou o pódio (2009, 2014, 2015, 2021/22 a 2024/25) numa linha sem posição e sem números, com
  a nota (REBAIXADO_FORA, regra comum (e); PRK1-002).

Uso: python coleta/prk-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista, wiki_lista  # noqa: E402
from clubes_prk import CLUBES  # noqa: E402
from explicacoes import (ARTILHEIRO, ARTILHEIRO_FORA, JOGO_FORA, JOGOS_KCNA, NOTAS, NUMEROS_CAMPEAO, PODIO_PAGINA,  # noqa: E402
                         REBAIXADO, REBAIXADO_FORA, TABELA_RSSSF)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "prk-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Primeira fase": 1, "Quadrangular final": 2, "Semifinais": 3, "Disputa do 3º lugar": 4, "Final": 5}
# as temporadas com os jogos: temporada -> título da tabela da página da RSSSF
LIGA = {"2013": "Table (based on known results)", "2017/18": "Reported Final Table", "2018/19": "Final Table",
        "2019/20": "Table at abandonment"}
# só a tabela (sem os jogos): temporada -> título
SO_TABELA = {"1995": "Final Table", "1996": "Top Final Table"}
# a ordem dos primeiros que a RSSSF dá sem números (2002) ou com o título da tabela da página
PODIO_TABELA = {"2002": "Top Final Table", "2014": "Top Final Table (finished Oct 29)", "2021/22": "Top Final Table",
                "2022/23": "Top Final Table", "2023/24": "Top Final Table"}
FORMATO = {
    "1996": "3 primeiros conhecidos, 22 jogos cada (só os jogos e os pontos)",
    "2002": "turno único (\"Autumn Soccer Round-Robin Competition\"; só a ordem dos três primeiros)",
    "2005": "duas fases (só o campeão)",
    "2006": "três torneios (\"Technical Innovation Contests\"; só o campeão)",
    "2010": "seis torneios ao longo do ano (\"rounds\"; só o pódio)",
    "2014": "turno único, 12 clubes (só os três primeiros; os números só do campeão)",
    "2015": "turno único, 12 clubes (só o campeão e o vice)",
    "2016": "mata-mata com 8 clubes nas quartas de final (só o pódio)",
    "2017": "Highest Class Football League (só o campeão e o vice)",
    "2021/22": "pontos corridos em ida e volta, 12 clubes (só os três primeiros; os números só do campeão)",
    "2022/23": "três fases, 12 clubes (só os três primeiros)",
    "2023/24": "três fases, 12 clubes (só os quatro primeiros)",
    "2024/25": "três fases (só os três primeiros)",
    "2025/26": "três fases (só o campeão)",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga" or j["gm"] is None:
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


def _r(of: dict) -> dict:
    return {"of": of, "tp": of["temporada"], "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [],
            "conf": {}, "fonte_jogos": "nenhuma", "fonte_tabela": "", "pv": None, "esperados": None, "formato": "", "n": 0}


def _linha_clf(pos: int, clube: str, x: dict | None, camp: str | None, fonte: str, obs: str = "") -> dict:
    x = x or {}
    return {"posicao": pos, "clube": clube, "jogos": x.get("jogos"), "vitorias": x.get("v"), "empates": x.get("e"),
            "derrotas": x.get("d"), "gols_pro": x.get("gp"), "gols_contra": x.get("gc"), "pontos": x.get("pontos"),
            "ajuste_pontos": "", "situacao": "campeao" if camp and clube == camp else "", "fonte": fonte, "observacao": obs}


def _pub(tab: list[dict], fonte: str, fase: str = "Liga") -> list[dict]:
    return [{"fase": fase, "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"], "jogos": x["jogos"],
             "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
             "pontos": x["pontos"], "fonte": fonte} for x in tab]


def _gols_caixa(j: dict, cx: list[dict], r: dict) -> None:
    """Autores das caixas de jogo da Wikipédia (mesmo par e mesmo placar); só quando estão todos."""
    for c in cx:
        if (c["mandante"], c["visitante"], c["gm"], c["gv"]) != (j["mandante"], j["visitante"], j["gm"], j["gv"]):
            continue
        g1, g2 = F.gols_wiki(c["gols1"]), F.gols_wiki(c["gols2"])
        if g1 is not None and g2 is not None and (len(g1), len(g2)) == (j["gm"], j["gv"]):
            j["gols"] = [{"clube": cl, "jogador": n, "minuto": mi, "acrescimo": None, "tipo": ti, "fonte": "Wikipédia"}
                         for cl, gs in ((j["mandante"], g1), (j["visitante"], g2)) for n, mi, ti in gs]
        elif (c["gols1"] or c["gols2"]) and (j["gm"] or j["gv"]):
            lados = [re.sub(r"\s+", " ", F.wiki._limpa(re.sub(r"\{\{goal\|([^}]*)\}\}", r"(\1)", s)).replace("*", ", ")).strip(" ,")
                     for s in (c["gols1"], c["gols2"])]
            if re.search(r"[A-Za-z]", "".join(lados)):
                j["gols_texto"] = ("Wikipédia, autores incompletos (entre parênteses o minuto ou o placar parcial): "
                                   f"{j['mandante']}: {lados[0] or '—'}; {j['visitante']}: {lados[1] or '—'}")
        return


def edicao_liga(of: dict) -> dict:
    tp = of["temporada"]
    r = _r(of)
    fid = F.ler_rsssf.ARQUIVO[tp][:-5]
    tab = F.rsssf_tabela(tp, LIGA[tp])
    r["fonte_tabela"], r["n"] = "RSSSF", len(tab)
    r["pv"] = pontos_vitoria(tab)
    rj = []
    for j in F.rsssf_jogos(tp):
        motivo = JOGO_FORA.get((tp, j["mandante"], j["visitante"], j["gm"], j["gv"]))
        if motivo:
            r["obs"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}: {motivo}")
            continue
        if j.get("nota") == "inferred":
            j["obs"] = [o for o in j["obs"] if "inferred" not in o] + ["placar inferido pela RSSSF (\"[inferred]\") a "
                                                                        "partir da tabela; a matriz da Wikipédia dá o mesmo"]
        rj.append(j)
    wr = F.wiki_resultados(tp)
    r["fonte_jogos"] = "RSSSF"
    if wr:   # 2017/18: o mando pela matriz, e os jogos que a RSSSF não tem
        direto = {(j["mandante"], j["visitante"]) for j in rj if wr.get((j["mandante"], j["visitante"])) == (j["gm"], j["gv"])}
        viradas = 0
        for j in rj:
            m, v = j["mandante"], j["visitante"]
            if wr.get((m, v)) != (j["gm"], j["gv"]) and wr.get((v, m)) == (j["gv"], j["gm"]) and (v, m) not in direto:
                j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"])
                j["obs"].append(f"mando pela matriz de resultados da Wikipédia (a RSSSF dá \"{j['nomes'][0]} {j['gv']}-{j['gm']} "
                                f"{j['nomes'][1]}\", com o mesmo clube em casa nos dois jogos do par)")
                j["nomes"] = j["nomes"][::-1]
                direto.add((v, m))
                viradas += 1
        # o par com o mesmo mando e o mesmo placar duas vezes (Sobaeksu 1-2 Rimyongsu na 10ª rodada e outra vez em
        # setembro/outubro), quando a matriz dá o placar virado no outro mando: vira o segundo (as rodadas da página,
        # de 1 a 19, têm o mando certo; os blocos sem rodada do fim, "[Sep 1-16]" e seguintes, não)
        vistos = set()
        for j in rj:
            m, v = j["mandante"], j["visitante"]
            if (m, v) in vistos and wr.get((v, m)) == (j["gv"], j["gm"]) and \
                    not any((x["mandante"], x["visitante"]) == (v, m) for x in rj):
                j.update(mandante=v, visitante=m, gm=j["gv"], gv=j["gm"])
                j["obs"].append(f"mando pela matriz de resultados da Wikipédia (a RSSSF dá \"{j['nomes'][0]} {j['gv']}-{j['gm']} "
                                f"{j['nomes'][1]}\", o mesmo mando e o mesmo placar do jogo do 1º turno)")
                j["nomes"] = j["nomes"][::-1]
                viradas += 1
            vistos.add((j["mandante"], j["visitante"]))
        tem = Counter((j["mandante"], j["visitante"]) for j in rj)
        faltam = [F._novo(m, v, a, b, None, "Wikipédia", f"wikipedia:{tp}",
                          obs=["a RSSSF não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"])
                  for (m, v), (a, b) in wr.items() if (m, v) not in tem]
        r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz de resultados da Wikipédia; {len(faltam)} jogo(s) "
                        "que a RSSSF não tem, pela matriz (sem a data)")
        rj += faltam
        r["fonte_jogos"] = "RSSSF e Wikipédia (matriz de resultados)"
        ok = dif = 0
        for j in rj:
            w = wr.get((j["mandante"], j["visitante"]))
            if j["fonte"] != "RSSSF" or w is None:
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                j["obs"].append(f"divergência: a matriz da Wikipédia dá {w[0]}-{w[1]} (fica o placar da RSSSF)")
                r["difs"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["matriz da Wikipédia"] = (ok, dif)
        rep = [k for k, n in Counter((j["mandante"], j["visitante"]) for j in rj).items() if n > 1]
        if rep:
            raise SystemExit(f"{tp}: par com o mesmo mando repetido depois da matriz: {rep}")
    cx = F.wiki_caixas(tp)
    if cx:   # 2013: autores e conferência dos placares com as caixas de jogo da Wikipédia
        ok = dif = 0
        for j in rj:
            c = next((c for c in cx if (c["mandante"], c["visitante"]) == (j["mandante"], j["visitante"])), None)
            if c is None or c["gm"] is None:
                continue
            if (c["gm"], c["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {c['gm']}-{c['gv']})")
            _gols_caixa(j, cx, r)
        r["conf"]["caixas de jogo da Wikipédia"] = (ok, dif)
    sp = F.rsssf_sem_placar(tp)
    if sp and tp != "2013":
        r["obs"].append(f"{len(sp)} jogo(s) da página sem placar (\"-\": adiados, não jogados ou jogados depois com a "
                        "data nova) não entram")
    r["jogos"] = rj
    r["esperados"] = sum(x["jogos"] for x in tab) // 2 if tab and all(x["jogos"] is not None for x in tab) else None
    # conferência: tabela calculada x a da RSSSF
    tab0 = {x["clube"]: x for x in tab}
    calc = tabela(rj, r["pv"] or 3)
    iguais = 0
    for c, x in tab0.items():
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        cc = calc.get(c)
        if not cc or any(cc[k] != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
        else:
            iguais += 1
    r["conf"]["tabela da RSSSF"] = (iguais, len(tab0) - iguais)
    # tabela da RSSSF x a da Wikipédia (a de 2013 conta os vencedores prováveis e não confere)
    if tp != "2013":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        iguais = 0
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) == (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                iguais += 1
            elif w:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
        if wt:
            r["conf"]["tabela da Wikipédia"] = (iguais, len(tab0) - iguais)
    # classificação: a tabela, com o pódio da lista em cima
    topo = [c for c in (of["campeao"], of["vice"], of["terceiro"]) if c]
    ordem = sorted(tab, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    fonte = f"RSSSF ({fid}: {LIGA[tp]})" + (" com o pódio da lista em cima" if [x["clube"] for x in ordem] != [x["clube"] for x in tab] else "")
    r["clf"] = [_linha_clf(k, x["clube"], x, of["campeao"], fonte) for k, x in enumerate(ordem, 1)]
    r["pub"] = _pub(tab, f"RSSSF ({fid}: {LIGA[tp]})")
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    n_liga = len(rj)
    r["formato"] = f"pontos corridos, {len(tab)} clubes" + (
        " (abandonada)" if of.get("sem_campeao") else
        f" (jogos incompletos: {n_liga} de {r['esperados']})" if tp == "2013" else "")
    if tp == "2013":
        r["formato"] = f"turno único, {len(tab)} clubes (jogos incompletos: {n_liga} de 45; a tabela é a dos jogos conhecidos)"
        r["esperados"] = 45
    if tp == "2018/19":
        r["formato"] = f"pontos corridos em ida e volta, {len(tab)} clubes ({n_liga} dos 156 jogos: os outros não foram jogados)"
    return r


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    if tp in parte2.TEMPORADAS:
        r = parte2.edicao(of, sys.modules[__name__])
    elif tp in LIGA:
        r = edicao_liga(of)
        if tp in NOTAS:
            r["obs"].insert(0, NOTAS[tp])
    else:
        r = _r(of)
        if tp in NOTAS:
            r["obs"].append(NOTAS[tp])
        if tp in SO_TABELA:
            fid = F.ler_rsssf.ARQUIVO[tp][:-5]
            tab = F.rsssf_tabela(tp, SO_TABELA[tp])
            r["pv"] = pontos_vitoria(tab)
            r["clf"] = [_linha_clf(x["pos"], x["clube"], x, of["campeao"], f"RSSSF ({fid}: {SO_TABELA[tp]})") for x in tab]
            r["pub"] = _pub(tab, f"RSSSF ({fid}: {SO_TABELA[tp]})")
            r["fonte_tabela"], r["n"] = "RSSSF", len(tab)
            r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
            if tp == "1995":
                wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
                iguais = sum(1 for x in tab if (w := wt.get(x["clube"])) and
                             (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) == (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]))
                r["conf"]["tabela da Wikipédia"] = (iguais, len(tab) - iguais)
                r["formato"] = f"pontos corridos, {len(tab)} clubes, 28 jogos cada (sem jogos: só a tabela final)"
            else:
                r["formato"] = FORMATO[tp]
                r["n"] = 0   # a tabela não tem todos os clubes
        elif tp in PODIO_TABELA and (tp in PODIO_PAGINA or tp in ("2002", "2014")):
            fid = F.ler_rsssf.ARQUIVO[tp][:-5]
            tab = F.rsssf_tabela(tp, PODIO_TABELA[tp])
            r["clf"] = [_linha_clf(x["pos"], x["clube"], x if x.get("v") is not None else None, of["campeao"],
                                   f"RSSSF ({fid}: {PODIO_TABELA[tp]})") for x in tab]
            if any(x.get("jogos") for x in tab):
                r["pub"] = _pub(tab, f"RSSSF ({fid}: {PODIO_TABELA[tp]})")
            r["pv"] = pontos_vitoria(tab)
            r["fonte_tabela"] = "RSSSF"
            r["formato"] = FORMATO[tp]
            lista_rsssf = [of.get("vice"), of.get("terceiro")]
            pagina = [x["clube"] for x in tab[1:3]]
            if tp in PODIO_PAGINA and lista_rsssf != pagina and of.get("vice"):
                r["obs"].append(f"pódio pela página da temporada ({fid}): a lista de campeões da RSSSF dá "
                                f"{of['vice']} 2º e {of['terceiro']} 3º")
                of["vice"], of["terceiro"] = (pagina + [None, None])[:2]
        elif of.get("vice"):   # o pódio da lista (2010, 2015, 2016, 2017, 2024/25)
            fonte = of.get("fonte") or "lista de campeões (RSSSF)"
            fonte = "lista de campeões (RSSSF)" if fonte.startswith("lista") else "Wikipédia e ogol"
            r["clf"] = [_linha_clf(k, c, None, of["campeao"], fonte) for k, c in
                        enumerate([c for c in (of["campeao"], of["vice"], of.get("terceiro")) if c], 1)]
            r["fonte_tabela"] = fonte
            r["formato"] = FORMATO[tp]
        else:
            r["formato"] = FORMATO.get(tp, "formato não conhecido (só o campeão)")
            if tp not in FORMATO:
                r["formato"] = "formato não conhecido (só o campeão)"
    if tp in JOGOS_KCNA:   # jogos soltos da RSSSF que a KCNA prova serem da liga
        txt = F.ler_rsssf.texto(F.ler_rsssf.ARQUIVO[tp])
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        for m, v, gm, gv, data, linha, nota in JOGOS_KCNA[tp]:
            if linha not in txt:
                raise SystemExit(f"{tp}: a página da RSSSF mudou (não achei {linha!r})")
            r["jogos"].append(F._novo(m, v, gm, gv, data, "RSSSF", fid, obs=[nota], nomes=(m, v)))
        if not r["fases"]:
            r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
        r["fonte_jogos"] = "RSSSF e KCNA"
        r["esperados"] = 66
    if tp in NUMEROS_CAMPEAO and r["clf"] and r["clf"][0]["clube"] == of["campeao"]:
        jg, v, e, d, nota = NUMEROS_CAMPEAO[tp]
        r["clf"][0].update(jogos=jg, vitorias=v, empates=e, derrotas=d, observacao=nota)
    for c in r["clf"]:
        if (tp, c["clube"]) in REBAIXADO:
            c["situacao"] = "rebaixado"
            c["observacao"] = "; ".join(x for x in (c["observacao"], REBAIXADO[(tp, c["clube"])]) if x)
    for c, nome, fonte_n, nota in REBAIXADO_FORA.get(tp, []):   # regra comum (e): sem posição e sem números
        assert c not in {x["clube"] for x in r["clf"]}, (tp, c)
        r["clf"].append(dict(_linha_clf(None, c, None, None, ("RSSSF" if fonte_n == "rsssf" else "Wikipédia")
                                        + " (rebaixado fora da classificação parcial)", "posição desconhecida; " + nota),
                             situacao="rebaixado", nome_fonte=(fonte_n, nome)))
    if tp in ARTILHEIRO_FORA:
        r["obs"].append(ARTILHEIRO_FORA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    if of.get("fonte") and not of["fonte"].startswith("lista"):
        r["obs"].append("campeão: " + of["fonte"])
    return r


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # os nomes dos artigos da Wikipédia em inglês: "1985 DPR Korea League", "Highest Class Football League" de 2010 a
    # 2017, "DPR Korea Premier Football League" de 2017/18 em diante
    if "/" in tp:
        return f"DPR Korea Premier Football League {tp}"
    if tp >= "2010":
        return f"Highest Class Football League {tp}"
    return f"DPR Korea League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    oficiais = lista()
    wl, og = wiki_lista(), F.ogol_campeoes()
    res = [edicao(o) for o in oficiais]
    for r in res:   # campeão: a lista x a Wikipédia x o ogol
        tp, camp = r["tp"], r["of"]["campeao"]
        w, o = (wl.get(tp) or (None, None))[0], og.get(tp)
        if camp:
            r["conf"]["campeão (Wikipédia, ogol)"] = (sum(x == camp for x in (w, o)), sum(x != camp for x in (w, o)))
        if camp and w and w != camp:
            r["obs"].append(f"a Wikipédia dá o título ao {w}")
        if camp and o and o != camp:
            r["obs"].append(f"o ogol dá o título ao {o}")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        if of["campeao"]:
            usados.add(of["campeao"])
        com_pos = [c for c in r["clf"] if c["posicao"] is not None]
        vice = "" if of.get("sem_campeao") else of.get("vice") or (com_pos[1]["clube"] if len(com_pos) > 1 else "")
        if vice:
            usados.add(vice)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": vice, "co_campeao": "",
                     "fontes": ("lista de campeões (RSSSF)" if (of.get("fonte") or "").startswith("lista") else
                                "Wikipédia e ogol") +
                               (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["clf"] and r["fonte_tabela"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(enumerate(r["jogos"]), key=lambda kj: (ORDEM_FASE[kj[1]["fase"]], kj[1]["grupo"], kj[0]))
        for k, (_, j) in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": None, "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": "", "estadio": None, "cidade": "", "publico": None,
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(j["obs"])})
            usados |= {j["mandante"], j["visitante"]}
            for lado, nome in zip((j["mandante"], j["visitante"]), j.get("nomes") or ()):
                nomes_fonte[lado]["rsssf" if j["fonte"] == "RSSSF" else "wikipedia"].add((nome, ini))
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
            if c.get("nome_fonte"):
                nomes_fonte[c["clube"]][c["nome_fonte"][0]].add((c["nome_fonte"][1], ini))
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if p["fonte"].startswith("RSSSF") else "wikipedia"].add((p["nome_fonte"], ini))
        if tp in ARTILHEIRO:
            jog, cl, n, fonte_art = ARTILHEIRO[tp]
            ar_l.append({"temporada": tp, "jogador": jog, "clube": cl, "gols": n, "fonte": fonte_art})
            usados.add(cl)
        n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if conferida or "tabela da Wikipédia" in r["conf"] or "tabelas dos grupos x jogos" in r["conf"] else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # nomes do ogol e da lista de campeões (o campeão das edições só com o campeão)
    no_pacote = {r["tp"] for r in res}
    for tp, nome in F.ogol_campeoes(bruto=True).items():
        if nome and tp in no_pacote:   # (o 2020/21 do ogol, sem edição aqui, fica de fora)
            nomes_fonte[og[tp]]["ogol"].add((nome, anos(tp)[0]))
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
        "slug": "prk-1", "nome": "Campeonato Norte-Coreano", "nome_curto": "Norte-Coreano", "tipo": "liga", "nivel": 1,
        "pais": "PRK", "pais_nome": "Coreia do Norte", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Norte-Coreano",
        "menu_painel": "Coreia do Norte · 1ª divisão", "do_painel": "do Campeonato Norte-Coreano",
        "o_painel": "o Campeonato Norte-Coreano",
        "observacao": "liga nacional desde 1985 (Technical Innovation Contest até 2009, Highest Class Football League de "
                      "2010 a 2017, DPR Korea Premier Football League desde 2017/18); a maioria das edições só com o "
                      "campeão; 2019/20 abandonada; 2020/21 não disputada; 1984 (só na Wikipédia) e a era 1947-1960 "
                      "fora"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "PRK", "nome": "Coreia do Norte", "confederacao": "AFC"}])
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
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
