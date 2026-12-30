"""Pendências de fonte de 26/12/2026: o que entra no pacote das fontes novas, sempre conferido com o placar do pacote
ou com a tabela da RSSSF.

- giffa_tabela(tp): a tabela final do fórum GIFFA (giffas.proboards.com, que reconstrói as tabelas com o Straits Times
  e o New Nation), transcrita em data/coleta/sgp-1/giffa/tabelas.json, nas temporadas sem a tabela da RSSSF. Só as que
  fecham ("usa": V = D, GP = GC, pontos = 2 ou 3 por vitória + empates, o campeão e o vice do pacote em cima): 1976,
  1987 (a primeira fase), 1988 (D-286, 30/12/2026), 1993 e 1995. As outras ficam no arquivo com o motivo.
- autores(tp, liga, r): autores dos gols e público pelas páginas de rodada do transfermarkt (tm_rodadas.py; o "Course
  of play" existe da temporada 2006 em diante), só nos jogos sem autores no pacote, com o mesmo placar e com os gols
  somando o placar, lado a lado, todos com o nome do jogador. Confere os placares do pacote.
- datas_tm(tp, liga, r): 2011 (os jogos do ogol, que às vezes grava o dia seguinte nos jogos da noite): a data do
  transfermarkt, no jogo com o mesmo par e o mesmo placar a até 1 dia (a regra das ligas da Ásia: a data vem do
  transfermarkt quando houver). A data do ogol fica só por dentro (data_ordem), para a ordem e os ids dos jogos.

Os nomes do transfermarkt são ligados aos do pacote por votos (o jogo com o mesmo placar a até 1 dia dá um voto a cada
par de nomes; vale o mais votado, com 3 votos ou mais), como na Malásia (coleta/mas-1/extras.py).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
import tm_rodadas  # noqa: E402
from clubes_sgp import clube  # noqa: E402

GIFFA = AQUI.parent.parent / "data" / "coleta" / "sgp-1" / "giffa" / "tabelas.json"
# grafias do GIFFA que só valem lá ("Singapore" é a seleção de 1995, as Singapore Lions)
GIFFA_NOME = {"Singapore": "Singapore Lions"}


def giffa_tabela(tp: str) -> list[dict]:
    if not GIFFA.exists():
        return []
    x = json.loads(GIFFA.read_text(encoding="utf-8")).get(tp)
    if not x or not x.get("usa"):
        return []
    saida = []
    for pos, nome, jg, v, e, d, gp, gc, pts in x["linhas"]:
        c = clube(GIFFA_NOME.get(nome, nome), tp)
        if c is None:
            raise SystemExit(f"clube sem regra: {nome!r} ({tp}; GIFFA)")
        saida.append({"pos": pos, "nome": nome, "clube": c, "jogos": jg, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                      "pontos": pts, "obs": "", "obs_bruta": "", "secao": x["titulo"],
                      "fonte_pub": f"GIFFA (giffas.proboards.com/post/{x['post']}: {x['titulo'][:60]})"})
    assert len({y["clube"] for y in saida}) == len(saida), tp
    return saida


def _dias(a: str | None, b: str | None) -> int:
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days) if a and b else 999


def por_votos(liga: list[dict], outros: list[dict]) -> dict[str, str]:
    """Nome da outra fonte -> clube do pacote (votos: mesmo placar, a até 1 dia)."""
    votos = defaultdict(Counter)
    for o in outros:
        for j in liga:
            if (o["gm"], o["gv"]) == (j["gm"], j["gv"]) and _dias(o["data"], j["data"]) <= 1:
                votos[o["m"]][j["mandante"]] += 1
                votos[o["v"]][j["visitante"]] += 1
    return {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}


def casar_fonte(liga: list[dict], outros: list[dict]) -> dict[int, dict]:
    """id(jogo do pacote) -> o jogo da outra fonte com o mesmo par (nomes por votos) e a data mais perto."""
    from importar import casar
    mapa = por_votos(liga, outros)
    trad = [dict(o, mandante=mapa[o["m"]], visitante=mapa[o["v"]], original=o) for o in outros
            if o["m"] in mapa and o["v"] in mapa]
    return {k: v["original"] for k, v in casar(liga, trad).items()}


def _tm(tp: str) -> list[dict]:
    arq = tm_rodadas.SAIDA / f"rodadas_{tm_rodadas.saison_tm(tp)}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def _gols(j: dict, gs: list[list]) -> list[dict] | None:
    if len(gs) == j["gm"] + j["gv"] and sum(1 for g in gs if g[0] == "m") == j["gm"] and all(g[1] for g in gs):
        return [{"clube": j["mandante"] if g[0] == "m" else j["visitante"], "jogador": g[1], "minuto": g[2],
                 "acrescimo": g[3], "tipo": g[4], "fonte": "transfermarkt"} for g in gs]
    return None


def datas_tm(tp: str, liga: list[dict], r: dict) -> None:
    if tp != "2011":
        return
    jogos = [j for j in liga if j["fase"] == "Liga" and j["fonte"] == "ogol" and j["gm"] is not None]
    idx = casar_fonte(jogos, _tm(tp))
    mudou = iguais = 0
    for j in jogos:
        o = idx.get(id(j))
        if not o or (o["gm"], o["gv"]) != (j["gm"], j["gv"]) or not o["data"]:
            continue
        if o["data"] == j["data"]:
            iguais += 1
        elif _dias(o["data"], j["data"]) <= 1:
            j["data_ordem"] = j["data"]
            j["obs"].append(f"data do transfermarkt (o ogol dá {j['data']}, o dia seguinte nos jogos da noite)")
            j["data"] = o["data"]
            mudou += 1
    r["conf"]["datas do transfermarkt"] = (iguais, mudou)
    r["obs"].append(f"datas conferidas com o transfermarkt (pendência de fonte de 26/12/2026): {iguais} dos {len(jogos)} jogos "
                    f"com a mesma data nas duas fontes" +
                    (f"; {mudou} com a data do transfermarkt, 1 dia antes da do ogol (o dia seguinte nos jogos da noite)"
                     if mudou else ""))


def autores(tp: str, liga: list[dict], r: dict) -> None:
    jogos = [j for j in liga if j["gm"] is not None]   # todas as fases (2013 e 2014 em duas)
    tm = _tm(tp) if int(tp[:4]) >= 2003 else []
    if not tm:
        return
    idx = casar_fonte(jogos, tm)
    ok = dif = com = sem = pub = 0
    for j in jogos:
        o = idx.get(id(j))
        if not o:
            continue
        if (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt "
                             f"{o['gm']}-{o['gv']})")
            continue
        ok += 1
        if o["publico"] and not j.get("publico"):
            j["publico"], pub = o["publico"], pub + 1
        if j["gols"] or j.get("awd") or not o["gols"]:
            continue
        gs = _gols(j, o["gols"])
        if gs:
            j["gols"], com = gs, com + 1
            j.pop("gols_texto", None)
        elif j["gm"] + j["gv"]:
            sem += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    r["obs"].append(f"autores dos gols de {com} jogos e público de {pub} pelo transfermarkt (páginas de rodada, saison_id "
                    f"{tm_rodadas.saison_tm(tp)}; {ok} placares iguais, {dif} diferentes" +
                    (f"; em {sem} os gols da página não somam o placar" if sem else "") +
                    "; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)")
