"""Jogos e tabelas de cada fonte da liga de Laos, já com o nome de exibição dos clubes (clubes_lao.py).

- rsssf_jogos(tp): os jogos com placar do trecho da liga na página da RSSSF (ler_rsssf.py), com a data, a rodada e os
  autores; os jogos dados ("awd") com o placar dado; o jogo abandonado e terminado (ou jogado de novo) em outro dia fica
  só com o placar final (o "abd" vai para rsssf_sem_placar);
- rsssf_sem_placar(tp): os resultados sem placar ("bt", "lt", "drw", "-", "abd") e os de adversário desconhecido
  ("MIC/Ezra", 2008), que não entram como jogos e vão para a observação da edição;
- rsssf_tabela(tp, titulo): a última tabela do trecho com esse título ("Final Table", "Table at abandonment"...);
- ogol(tp, clubes, datas): os jogos do calendário do ogol da temporada (OGOL_EDICAO, pelas datas dos jogos; o rótulo do
  seletor é o ano em que a temporada termina: "2024" é a 2024/25 e "2026" a 2025/26), só os dos clubes da liga;
- wiki_tabela(tp, clubes), wiki_resultados(tp): a tabela e a matriz do artigo da temporada na Wikipédia (wiki.py).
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
from clubes_lao import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "lao-1" / "ogol"
# temporada -> edição do ogol (as que têm jogos; as outras 20 edições do seletor, de 1990 a 2012, 2016 e 2022, vêm sem
# nenhum jogo)
OGOL_EDICAO = {
    "2013": 57180, "2014": 73289, "2015": 87453, "2017": 120911, "2018": 126363, "2019": 140560, "2020": 150620,
    "2023": 178198, "2024/25": 194176, "2025/26": 203370,
}
# a rodada que a RSSSF dá a jogos que não são dela (os jogos listados sob "Round 1" de 2006/07 e 2011 são de várias
# rodadas): temporada -> datas em que a rodada fica vazia (None = a temporada toda)
SEM_RODADA: dict = {"2011": None, "2006/07": {"2007-02-10", "2007-02-11"}}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_lao.REGRAS)")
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
    sem = SEM_RODADA.get(tp, set())
    saida = []
    for j in p["jogos"]:
        rodada = None if tp in SEM_RODADA and (sem is None or j["data"] in sem) else j["rodada"]
        x = _novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "RSSSF", fid,
                  rodada=rodada, autores=j["autores"], obs_fonte=j["obs"], secao=j["secao"], awd=j["awd"],
                  campo=j["campo"])
        o = j["obs"].strip("[] ")
        if j["awd"]:
            x["obs"].append(f"jogo dado (RSSSF: \"{o}\")")
        elif re.fullmatch(r"\d+-\d+\?", o):
            x["obs"].append(f"a RSSSF anota outro placar possível: \"{o}\"")
        elif o:
            x["obs"].append(f"RSSSF: \"{o}\"")
        if j["data_texto"]:
            inferido = "inferred" in j["data_texto"].lower() or j["secao"].startswith("Inferred")
            x["obs"].append(f"data incerta na RSSSF: \"{j['data_texto']}\"" +
                            ("; resultado inferido pela RSSSF (\"Inferred Results\")" if inferido else ""))
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        saida.append(x)
    return saida


def rsssf_sem_placar(tp: str) -> list[dict]:
    saida = []
    for x in ler_rsssf.pagina(tp)["sem_placar"]:
        m, v = clube(x["mandante"], tp), clube(x["visitante"], tp)
        if x["mandante"] == "[unknown]" and v:
            saida.append(dict(x, mandante="(desconhecido)", visitante=v))
        elif "/" in x["visitante"] and m:
            saida.append(dict(x, mandante=m))
        elif m and v:
            saida.append(dict(x, mandante=m, visitante=v))
    return saida


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabela(tp: str, titulo: str = "Final Table") -> list[dict]:
    tabs = [t for t in ler_rsssf.pagina(tp)["tabelas"] if t[0]["titulo"] == titulo and not t[0].get("so_nome")]
    return _com_clube(tabs[-1], tp) if tabs else []


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """Todas as tabelas com números do trecho (as parciais vão para tabelas_publicadas), sem as repetidas."""
    saida, vistos = [], set()
    for t in ler_rsssf.pagina(tp)["tabelas"]:
        if t[0].get("so_nome") or any(x["jogos"] is None for x in t):
            continue
        chave = tuple((x["nome"], x["jogos"], x["pontos"]) for x in t)
        if chave in vistos:
            continue
        vistos.add(chave)
        saida.append(_com_clube(t, tp))
    return saida


def ogol(tp: str, clubes: set[str]) -> list[dict]:
    ed = OGOL_EDICAO.get(tp)
    arq = DADOS / f"{ed}.json"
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


def wiki_resultados(tp: str) -> list[tuple[str, str, int, int]]:
    return wiki.resultados(tp)


def dias(a: str | None, b: str | None) -> int:
    if not a or not b:
        return 999
    return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
