"""Jogos e tabelas de cada fonte da liga do Brunei, já com o nome de exibição dos clubes (clubes_bru.py).

- rsssf_jogos(tp): os jogos com placar do trecho da liga na página da RSSSF (ler_rsssf.py), com a data, a rodada e os
  autores; os jogos dados ("awd") com o placar dado. Os anulados ficam fora ("[annulled]": os do DPMM em 2005/06, que
  desistiu ao entrar na liga da Malásia; os do Kasuka em 2007/08; os do Majra em 2014), como no sgp-1 e no mng-1;
- rsssf_anulados(tp): os jogos anulados (para a observação e a contagem);
- rsssf_sem_placar(tp): os resultados sem placar ("bt", "lt", "-", "n/p", "abd", "ppd"), que não entram como jogos e
  vão para a observação da edição;
- rsssf_tabela(tp): a tabela final da liga (a última "Final Table" do trecho, ou a "Table at abandonment" das
  abandonadas; sem elas, a de mais jogos);
- ogol(tp): os jogos do calendário do ogol da temporada (OGOL_EDICAO; os rótulos do seletor estão deslocados: a edição
  sai das datas), só os que têm placar e só os dos clubes da liga;
- wiki_tabela(tp, clubes): a tabela do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_bru import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bru-1"
# temporada -> edição do ogol (pelas datas dos jogos; o rótulo do seletor entre parênteses). As edições de 2002 a 2013
# (79603 a 79614), a de 2015 (92134), a de 2016 (101876) e a "2023/24" (189435, não disputada) não têm jogos
OGOL_EDICAO = {
    "2014": 78517,      # "Brunei Super League 2014"
    "2017/18": 125418,  # "Super League 17/18"
    "2018/19": 140555,  # "Super League 18/19"
    "2020": 150100,     # "Super League 20" (240 jogos, 224 "ANU", não jogados)
    "2021": 159662,     # "Super League 22" (105 jogos, 57 sem placar)
    "2023": 174008,     # "Super League 23" (240 jogos, 112 "ANU")
    "2024/25": 189436,  # "Liga Brunei 2024/25"
    "2025/26": 206434,  # "Liga Brunei 2025/26"
}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_bru.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "gols": [], "obs": [], "awd": False, "campo": None}
    j.update(extra)
    return j


def _anulado(j: dict) -> bool:
    return bool(re.search(r"(?i)annulled", j["obs"]))


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if _anulado(j):
            continue
        x = _novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "RSSSF", fid,
                  rodada=j["rodada"], autores=j["autores"], obs_fonte=j["obs"], awd=j["awd"], campo=j["campo"],
                  fase_rsssf=j["fase"], grupo_rsssf=j["grupo"])
        o = j["obs"].strip("[] ")
        if j["awd"]:
            x["obs"].append(f"jogo dado (RSSSF: \"{o}\")")
        elif re.search(r"(?i)also reported", o):
            x["obs"].append(f"divergência na RSSSF: \"{o}\"")
        elif re.fullmatch(r"\d+-\d+\?", o):
            x["obs"].append(f"a RSSSF anota \"[{o}]\" (o placar pode ser o inverso)")
        elif re.fullmatch(r"(?i)remaining \d+'", o):
            x["obs"].append(f"o jogo foi abandonado antes e completado nesta data (os {o.split()[1]} que faltavam; RSSSF: "
                            f"\"[{o}]\"); o placar é o final")
        elif o.lower() == "replay":
            x["obs"].append("jogo repetido (o primeiro foi abandonado; RSSSF: \"[replay]\")")
        elif o:
            x["obs"].append(f"RSSSF: \"{o}\"")
        if j["nota_data"]:
            x["obs"].append(f"data incerta na RSSSF: \"{j['nota_data']}\"" if j["data"]
                            else f"sem data na RSSSF (\"{j['nota_data']}\")")
        saida.append(x)
    return saida


def rsssf_anulados(tp: str) -> list[dict]:
    return [dict(j, mandante=_c(j["mandante"], tp), visitante=_c(j["visitante"], tp))
            for j in ler_rsssf.pagina(tp)["jogos"] if _anulado(j)]


def rsssf_sem_placar(tp: str) -> list[dict]:
    return [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp))
            for x in ler_rsssf.pagina(tp)["sem_placar"]]


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    # a linha do clube que desistiu sem os números ("-.DPMM FC (Jerudong)  withdrew, all matches annulled") sai
    t = [x for x in t if x["jogos"] is not None]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabela(tp: str) -> list[dict]:
    tabs = ler_rsssf.pagina(tp)["tabelas"]
    for titulo in ("Final Table", "Table at abandonment", "Table"):
        finais = [t for t in tabs if t[0]["titulo"] == titulo]
        if finais:
            return _com_clube(finais[-1], tp)
    return _com_clube(max(tabs, key=lambda t: sum(x["jogos"] or 0 for x in t)), tp) if tabs else []


def ogol(tp: str, clubes: set[str]) -> list[dict]:
    ed = OGOL_EDICAO.get(tp)
    arq = DADOS / "ogol" / f"{ed}.json"
    if not ed or not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        m, v = clube(o["mandante"], tp), clube(o["visitante"], tp)
        if m not in clubes or v not in clubes or o["gols_mandante"] is None:
            continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada")))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)
