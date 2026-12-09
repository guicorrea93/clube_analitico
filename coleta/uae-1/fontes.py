"""Jogos e tabelas de cada fonte da liga dos Emirados, já com o nome de exibição dos clubes (clubes_uae.py).

- rsssf_jogos(fim): jogos da página da RSSSF do ano que são da 1ª divisão (fora as copas e a 2ª divisão), com o bloco
  ("First Stage", "Championship Playoff", "Fifth Place Playoff"...) e a seção ("Round 3", "First Leg");
- rsssf_confrontos(fim): jogos da tabela de confrontos que vem junto da classificação (só 1993/94);
- rsssf_tabelas(fim): as tabelas da página (uma por grupo ou fase), sem as repetidas e sem a do meio do campeonato;
- ogol(fim): jogos do calendário do ogol (2006/07 em diante; só a fase de liga, R1, R2...).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
from clubes_uae import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "uae-1"


def _c(nome: str) -> str:
    c = clube(nome)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} (acrescente em clubes_uae.REGRAS)")
    return c


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "", "gols": [],
         "cartoes": [], "obs": [], "awd": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(fim: int) -> list[dict]:
    saida = []
    for j in ler_rsssf.pagina(fim)["jogos"]:
        if j["fora"] or re.search(r"(?i)relegation|promotion", j["bloco"] + " " + j["secao"]):
            continue
        m, v = clube(j["mandante"]), clube(j["visitante"])
        if not (m and v):   # texto corrido lido como jogo ("Wahda in their final match at Sharjah ...", 2005/06)
            continue
        pm, pv = _penaltis(j["obs"])
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", f"uae{fim}", pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])),
                           rodada=int(rod.group(1)) if rod else None, autores=j.get("autores", ""), obs_fonte=j["obs"],
                           perna=j.get("perna") or (1 if re.match(r"(?i)first leg", j["secao"]) else
                                                    2 if re.match(r"(?i)second leg", j["secao"]) else None),
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo")))
    return saida


def rsssf_confrontos(fim: int) -> list[dict]:
    """Tabela de confrontos na linha de cada clube da classificação ("1.Sharjah 18 ... 39  -   0-0  2-1 ..."): a linha é o
    mandante e as colunas seguem a ordem das linhas."""
    linhas = [x for x in ler_rsssf.pagina(fim)["tabelas"] if not x["fora"] and len(re.findall(r"\d+-\d+", x["obs"])) >= 3]
    vistos, tab = set(), []
    for x in linhas:
        if x["nome"] in vistos:
            break
        vistos.add(x["nome"])
        tab.append(x)
    saida = []
    for i, x in enumerate(tab):
        cel = re.findall(r"\d+-\d+|-(?=\s|$)", x["obs"])
        for k, c in enumerate(cel[:len(tab)]):
            if k == i or c == "-":
                continue
            gm, gv = map(int, c.split("-"))
            saida.append(_novo(_c(x["nome"]), _c(tab[k]["nome"]), gm, gv, None, "RSSSF", f"uae{fim}",
                               obs=["da tabela de confrontos da RSSSF (sem data)"]))
    return saida


def rsssf_tabelas(fim: int) -> list[list[dict]]:
    tabs = []
    for x in ler_rsssf.pagina(fim)["tabelas"]:
        if x["fora"]:
            continue
        if (x["pos"] == 1 and not x.get("sem_pos")) or not tabs:   # a linha empatada sem posição fica na mesma tabela
            tabs.append([])
        tabs[-1].append(dict(x, clube=_c(x["nome"])))
    saida, vistas = [], set()
    for tab in tabs:
        k = tuple((x["clube"], x["pontos"]) for x in tab)
        if re.search(r"(?i)halfway|half-?time|first half|1st half", tab[0]["secao"]) or k in vistas:
            continue
        vistas.add(k)
        saida.append(tab)
    return saida


def ogol(fim: int) -> list[dict]:
    arq = DADOS / "ogol" / f"{fim}.json"
    if not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        saida.append(_novo(_c(o["mandante"]), _c(o["visitante"]), o["gols_mandante"], o["gols_visitante"], o["data"], "ogol",
                           f"ogol:{o['id']}", rodada=o.get("rodada"), secao=o.get("fase")))
    return saida
