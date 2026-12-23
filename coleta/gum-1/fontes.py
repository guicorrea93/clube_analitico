"""Jogos e tabelas de cada fonte da liga de Guam, já com o nome de exibição dos clubes (clubes_gum.py).

- rsssf_fase(tp, fase, linhas): os jogos com placar do trecho da fase na página da RSSSF (ler_rsssf.py), com a data, a
  rodada, o grupo e os autores; os jogos dados ("awd") com o placar dado e o de campo na nota; os sem placar ("bt",
  "lt", "drw", "w/o", "-", "n/p", "ppd", "abd") em `sem_placar`; os anulados (2025, a U16 National Academy) em
  `anulados`; os de explicacoes.JOGO_FORA ficam de fora; as tabelas com o clube;
- ogol(clubes, datas): os jogos do calendário do ogol dos clubes da edição e dentro das datas da RSSSF, de todas as
  edições baixadas (os rótulos do seletor do ogol não batem com os da RSSSF: "2014/15", id 75232, tem jogos de março de
  2014; "2025/26", id 217375, é a de 2026): o jogo vai para a edição pelas datas, não pelo rótulo;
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
from clubes_gum import chave, clube  # noqa: E402
from explicacoes import JOGO_FORA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "gum-1"
# as edições do ogol com jogos (as outras, baixadas em 23/12/2026, vêm vazias: 2002/03 a 2007/08, 2015/16, 2016/17 e
# 2019/20)
OGOL_EDICOES = [39394, 14786, 39393, 49150, 53604, 70494, 75232, 124992, 133612, 183791, 187204, 196998, 217375]
# as grafias do ogol que a regra geral não pega (o ogol encurta o nome do patrocinador)
OGOL_NOME = {"benjaminmoore": "Strykers FC", "fujiichiban": "Espada FC", "guahan": "Guahan ICRC",
             "tumon": "University of Guam"}   # "Tumon" em 2024: o Tumon FC University of Guam


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_gum.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "gols": [], "obs": [], "awd": False, "campo": None,
         "sem_data": False}
    j.update(extra)
    return j


PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def rsssf_fase(tp: str, f: dict, linhas: list[str]) -> dict:
    p = ler_rsssf.pagina(tp, linhas, f.get("outono", False))
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    jogos, anulados = [], []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if (tp, j["data"], m, v) in JOGO_FORA:
            continue
        o = j["obs"].strip("[] ")
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=j["rodada"] if f["tipo"] != "mata_mata" else None,
                  autores=j["autores"], obs_fonte=j["obs"], awd=j["awd"], campo=j["campo"], fase=f["fase"],
                  grupo=j["grupo"] if f["tipo"] == "grupos" else "", sem_data=j["sem_data"], nome_m=j["mandante"],
                  nome_v=j["visitante"], ambos=j.get("ambos", False))
        if re.search(r"(?i)annulled", o):
            anulados.append(x)
            continue
        if j.get("ambos"):
            x["obs"].append(f"derrota por 0-3 dada aos dois clubes, sem o placar (RSSSF: \"{o}\"); a tabela da RSSSF conta "
                            "a derrota e os 3 gols contra para os dois")
        elif j["awd"]:
            x["obs"].append(f"jogo dado (RSSSF: \"{o}\")")
        elif o:
            x["obs"].append(f"RSSSF: \"{o}\"")
        if re.search(r"(?i)\b(aet|asdet)\b", o):
            x["prorrogacao"] = True
        pen = PEN.search(o)
        if pen:
            x["pm"], x["pv"] = int(pen.group(1)), int(pen.group(2))
            x["prorrogacao"] = bool(re.search(r"(?i)\baet\b", o))
        if re.search(r"(?i)\basdet\b", o):
            x["obs"].append("decidido na prorrogação com gol de ouro (RSSSF: \"asdet\")")
        if j["sem_data"] or (j["data"] is None and f["tipo"] != "mata_mata"):
            x["obs"].append("sem a data (a RSSSF não dá a data do jogo)")
        jogos.append(x)
    sem = [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp)) for x in p["sem_placar"]]
    tabs = []
    for t in p["tabelas"]:
        tabs.append([dict(x, clube=_c(x["nome"], tp)) for x in t])
    return {"jogos": jogos, "sem_placar": sem, "anulados": anulados, "tabelas": tabs, "sobras": p["sobras"]}


def _ogol_bruto() -> list[dict]:
    saida, vistos = [], set()
    for ed in OGOL_EDICOES:
        arq = DADOS / "ogol" / f"{ed}.json"
        if not arq.exists():
            continue
        for o in json.loads(arq.read_text(encoding="utf-8")):
            if o["id"] in vistos:
                continue
            vistos.add(o["id"])
            saida.append(dict(o, edicao_ogol=ed))
    return saida


def ogol_clube(nome: str, tp: str) -> str | None:
    return OGOL_NOME.get(chave(nome)) or clube(nome, tp)


def ogol(tp: str, clubes: set[str], datas: tuple[str, str] | None) -> list[dict]:
    if not datas:
        return []
    ini = (datetime.date.fromisoformat(datas[0]) - datetime.timedelta(days=15)).isoformat()
    fim = (datetime.date.fromisoformat(datas[1]) + datetime.timedelta(days=15)).isoformat()
    saida = []
    for o in _ogol_bruto():
        if o["gols_mandante"] is None or not o.get("data") or not ini <= o["data"] <= fim:
            continue
        m, v = ogol_clube(o["mandante"], tp), ogol_clube(o["visitante"], tp)
        if m not in clubes or v not in clubes:
            continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), nome_m=o["mandante"], nome_v=o["visitante"],
                           edicao_ogol=o["edicao_ogol"]))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)
