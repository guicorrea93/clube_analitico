"""Jogos e tabelas de cada fonte da liga do Butão, já com o nome de exibição dos clubes (clubes_bhu.py).

- rsssf_jogos(tp): os jogos com placar do trecho da liga na página da RSSSF (ler_rsssf.py), com a data, a rodada e os
  autores; os jogos dados ("awd") com o placar dado; em 1986 os 45 jogos da tabela de confrontos (sem a data);
- rsssf_sem_placar(tp): os resultados sem placar ("bt", "lt", "drw", "-", "abd"), que não entram como jogos e vão
  para a observação da edição;
- rsssf_tabela(tp): a tabela final da liga (a última "Final Table" do trecho; sem ela, a de mais jogos);
- ogol(tp): os jogos do calendário do ogol da temporada (OGOL_EDICAO: a edição sai das datas dos jogos, porque os
  rótulos do seletor estão deslocados), só os dos clubes da liga e dentro das datas da RSSSF (a mesma página do ogol traz
  as eliminatórias em 2022, 2023 e 2025);
- wiki_tabela(tp, clubes): a tabela do artigo da temporada na Wikipédia (wiki.py).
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
from clubes_bhu import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bhu-1"
# temporada -> edição do ogol (pelas datas dos jogos; o rótulo do seletor vem entre parênteses). 2014 não tem jogos no
# ogol (o 92132, "2014", é a de 2015); a 120831 ("2016") repete a de 2017 com outro nome de clube e fica de fora
OGOL_EDICAO = {
    "2010": 50514,      # "2010", a-division-2010
    "2012/13": 101874,  # "2011", liga-butao-2011
    "2013": 62524,      # "2014", coca-cola-national-league-2013
    "2015": 92132,      # "2014", liga-butao-2014
    "2016": 101873,     # "2015", liga-butao-2015
    "2017": 125415,     # "2017"
    "2018": 131364, "2019": 140550, "2020": 150121, "2021": 159652, "2022": 166806, "2023": 176246,
    "2024": 186599, "2025": 196912, "2026": 218527,
}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_bhu.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "secao": "", "gols": [], "obs": [], "awd": False,
         "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        x = _novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "RSSSF", fid,
                  rodada=j["rodada"], autores=j["autores"], obs_fonte=j["obs"], secao=j["secao"], awd=j["awd"],
                  campo=j["campo"])
        o = j["obs"].strip("[] ")
        if j["awd"]:
            x["obs"].append(f"jogo dado (RSSSF: \"{o}\")")
        elif re.search(r"(?i)also reported", o):
            x["obs"].append(f"divergência na RSSSF: \"{o}\"")
        elif o and not re.fullmatch(r"\w+\]?|simultaneously\]", o):
            x["obs"].append(f"RSSSF: \"{o}\"")
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        ini, fim = j.get("inicio"), j["data"]
        if ini and fim and ini != fim:   # D-259 (30/12/2026): um jogo só, com a data do início e o placar final
            x.update(data=ini, data_ordem=fim)   # o id continua na ordem do dia do fim, como antes
            x["obs"].append(f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]}")
        if j.get("incerta"):   # D-246 (30/12/2026): o dia com "?" no colchete da página fica, com a nota
            x["obs"].append(f"data incerta (a página: {j['incerta']})")
        saida.append(x)
    for j in p["cruzada"]:   # 1986: a tabela de confrontos, um resultado por par
        saida.append(_novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], None, "RSSSF", fid,
                           obs=["da tabela de confrontos da RSSSF (sem a data; turno único, a ordem da linha não diz o "
                                "mando: todos os jogos no Changlimithang, em Thimphu)"], cruzada=True))
    return saida


def rsssf_sem_placar(tp: str) -> list[dict]:
    return [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp))
            for x in ler_rsssf.pagina(tp)["sem_placar"] if clube(x["mandante"], tp) and clube(x["visitante"], tp)]


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    # a linha do clube que desistiu sem os números ("-.High Quality United FC    apparently withdrew", 2022) sai
    t = [x for x in t if not (x["pos"] is None and x["jogos"] is None and x["pontos"] is None)]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabela(tp: str, titulo: str = "Final Table") -> list[dict]:
    tabs = ler_rsssf.pagina(tp)["tabelas"]
    finais = [t for t in tabs if t[0]["titulo"] == titulo]
    if finais:
        return _com_clube(finais[-1], tp)
    return _com_clube(max(tabs, key=lambda t: sum(x["jogos"] or 0 for x in t)), tp) if tabs else []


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
        if datas:
            ini = (datetime.date.fromisoformat(datas[0]) - datetime.timedelta(days=5)).isoformat()
            fim = (datetime.date.fromisoformat(datas[1]) + datetime.timedelta(days=5)).isoformat()
            if not ini <= o["data"] <= fim:
                continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada")))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)
