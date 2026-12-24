"""Jogos e tabelas de cada fonte da liga do Sri Lanka, já com o nome de exibição dos clubes (clubes_sri.py).

- rsssf_jogos(tp, p): os jogos com placar de um trecho da página da RSSSF (ler_rsssf.py), com a data, a rodada, o grupo,
  os autores e os pênaltis; os jogos dados ("awd") com o placar dado (o de campo na observação); fora os de
  explicacoes.JOGO_FORA, os anulados (ANULADOS: os jogos de quem foi excluído) e os repetidos (REPETIDOS);
- rsssf_tabela(tp, p): a tabela final da liga (a última do trecho);
- ogol(tp, clubes, datas): os jogos do calendário do ogol da temporada (OGOL_EDICAO: os rótulos do seletor estão
  deslocados, "2011" é a 2010/11), só os dos clubes da liga e dentro das datas da RSSSF;
- wiki: as tabelas, a matriz de resultados e as caixas de jogo dos artigos da Wikipédia (wiki.py).
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_sri import clube  # noqa: E402
from explicacoes import JOGO_FORA, REPETIDOS  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "sri-1"
# temporada -> edição do ogol (pelas datas dos jogos; o rótulo do seletor entre parênteses). As edições de 1985 a 2010,
# 2013 a 2017 e 2026/27 (a Super League de 2026, fora do escopo) não têm jogos da liga (baixadas em 23/12/2026)
OGOL_EDICAO = {
    "2010/11": 34866,   # "2011"
    "2011/12": 34868,   # "2012" (132 jogos da liga e os 3 do Champions of Champions, de março de 2012)
    "2017/18": 125177,  # "2018" (o ogol grava 2017 nos 9 jogos de janeiro de 2018)
    "2018/19": 132348,  # "2019"
    "2021": 159864,     # "2021"
}
# os jogos anulados: (temporada, clube) -> motivo. Os jogos do clube ficam de fora, e ele sai da tabela
ANULADOS: dict[tuple[str, str], str] = {
    ("2015", "Don Bosco SC"): "o Don Bosco foi desclassificado por escalar jogadores irregulares (\"disqualified for using "
                              "ineligible players; record at exclusion: 4 2 0 2 3-4 6\"); os 4 jogos dele ficam de fora, "
                              "como a tabela da RSSSF",
    ("2018/19", "Super Sun SC"): "o Super Sun foi excluído e todos os resultados dele foram anulados (\"excluded; all "
                                 "results annulled\", depois de abandonar o jogo contra o Renown na 13ª rodada); os 12 "
                                 "jogos dele ficam de fora, como a tabela da RSSSF (e como Hong Kong 2019/20)",
}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_sri.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "gols": [], "obs": [], "awd": False, "campo": None,
         "data_txt": "", "vencedor_clube": None}
    j.update(extra)
    return j


def anulado(tp: str, m: str, v: str) -> str | None:
    return ANULADOS.get((tp, m)) or ANULADOS.get((tp, v))


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida, vistos = [], []
    rep = REPETIDOS.get(tp)
    de = next(i for i, l in enumerate(ler_rsssf.trecho(tp)) if l.strip() == rep[0]) if rep else None
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if (tp, m, v, f"{j['gm']}-{j['gv']}") in JOGO_FORA or anulado(tp, m, v) or "annulled" in j["obs"]:
            continue
        if rep and j["n"] > de and any({m, v} == {a, b} and (j["gm"], j["gv"]) == ((x, y) if a == m else (y, x))
                                             for a, b, x, y in vistos):
            continue   # o mesmo jogo listado de novo (explicacoes.REPETIDOS)
        vistos.append((m, v, j["gm"], j["gv"]))
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=j["rodada"], autores=j["autores"],
                  obs_fonte=j["obs"], grupo=j["grupo"], awd=j["awd"], campo=j["campo"], data_txt=j["data_txt"],
                  cruzada=j.get("cruzada", False))
        o = j["obs"].strip()
        dado = re.search(r"(?i)awarded to (\w+)", o)
        if dado and not j["awd"]:   # 1989: "Saunders 3-3 Ratnam [awarded to Saunders as Ratnam refused to play]"
            x.update(awd=True, campo=(x["gm"], x["gv"]), gm=None, gv=None, vencedor_clube=_c(dado.group(1), tp))
            x["obs"].append(f"jogo dado ao {x['vencedor_clube']}, sem o placar dado ({x['campo'][0]}-{x['campo'][1]} em "
                            f"campo; RSSSF: \"{o.strip('[] ')}\")")
            saida.append(x)
            continue
        pen = ler_rsssf.pen(o)
        if pen:
            x["pm"], x["pv"] = pen
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        if j["awd"]:
            if j.get("vencedor"):
                x["vencedor_clube"] = _c(j["vencedor"], tp)
                x["obs"].append(f"jogo dado ao {x['vencedor_clube']}, sem o placar (RSSSF: \"{o.strip('[] ')}\")")
            else:
                x["obs"].append(f"jogo dado (RSSSF: \"{o.strip('[] ')}\")")
        elif o and not pen:
            x["obs"].append(f"RSSSF: \"{o.strip('[] ')}\"")
        elif o:
            x["obs"].append(f"RSSSF: \"{o.strip('[] ')}\"")
        if j["data_txt"] and not j["data"]:
            x["obs"].append(f"sem a data: a RSSSF dá \"{j['data_txt']}\"")
        saida.append(x)
    return saida


def rsssf_sem_placar(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    return [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp)) for x in p["sem_placar"]
            if x["tipo"] != "bye"]


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    t = [x for x in t if not ANULADOS.get((tp, x["clube"]))]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabela(tp: str, p: dict | None = None) -> list[dict]:
    tabs = (p or ler_rsssf.pagina(tp))["tabelas"]
    return _com_clube(tabs[-1], tp) if tabs else []


def ogol(tp: str, clubes: set[str], datas: tuple[str, str] | None) -> list[dict]:
    ed = OGOL_EDICAO.get(tp)
    arq = DADOS / "ogol" / f"{ed}.json"
    if not ed or not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        m, v = clube(o["mandante"], tp), clube(o["visitante"], tp)
        if m not in clubes or v not in clubes or o["gols_mandante"] is None:
            continue
        d = o["data"]
        if tp == "2017/18" and d < "2017-07-01":   # o ano errado do ogol nos jogos de janeiro de 2018
            d = "2018" + d[4:]
        if datas:
            ini = (datetime.date.fromisoformat(datas[0]) - datetime.timedelta(days=15)).isoformat()
            fim = (datetime.date.fromisoformat(datas[1]) + datetime.timedelta(days=15)).isoformat()
            if not ini <= d <= fim:
                continue
        # Sem a hora do ogol (conferida em 24/12/2026): ela não é a hora local nem a de Brasília convertida para
        # Asia/Colombo. Em 2021, dos 42 jogos casados com as caixas de jogo da Wikipédia, 0 batem depois da conversão
        # (3 sem ela), e a diferença muda de rodada para rodada; na rodada de 07/01/2022 o The Morning dá 15:30 em dois
        # jogos e os outros dois "under lights", e o ogol convertido erra três dos quatro. Em 2011/12 o ogol põe uma hora
        # só em todos os jogos (18:30 local até meados de outubro de 2011, 19:30 depois), em campos de várias cidades
        # (Welisara, Ratnapura, Negombo), e nenhuma fonte achada dá a hora desses jogos. Volta quando houver fonte com a
        # hora local conferida (como a uzb-1, UZB1-020).
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], d, "ogol", f"ogol:{o['id']}",
                           hora=None, rodada=o.get("rodada")))
    return saida
