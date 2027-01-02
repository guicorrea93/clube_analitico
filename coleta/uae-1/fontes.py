"""Jogos e tabelas de cada fonte da liga dos Emirados, já com o nome de exibição dos clubes (clubes_uae.py).

- rsssf_jogos(fim): jogos da página da RSSSF do ano que são da 1ª divisão (fora as copas e a 2ª divisão), com o bloco
  ("First Stage", "Championship Playoff", "Fifth Place Playoff"...) e a seção ("Round 3", "First Leg"); a rodada com
  intervalo de datas ("[Sep 11-15]", "[Dec 5,6]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228);
- rsssf_confrontos(fim): jogos da tabela de confrontos que vem junto da classificação (só 1993/94);
- rsssf_tabelas(fim): as tabelas da página (uma por grupo ou fase), sem as repetidas e sem a do meio do campeonato;
- ogol(fim): jogos do calendário do ogol (2006/07 em diante; só a fase de liga, R1, R2...);
- uaepl(fim): jogos do site oficial da liga (uaeproleague.ae, 2008/09 em diante; baixar_uaepl.py), com o estádio e, de
  2018/19 em diante, os gols e os cartões da linha do tempo (com o clube).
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
    return rsssf_jogos_de(ler_rsssf.pagina(fim)["jogos"], fim)


def rsssf_jogos_de(jogos: list[dict], fim: int) -> list[dict]:
    saida = []
    for j in jogos:
        if j["fora"] or re.search(r"(?i)relegation|promotion", j["bloco"] + " " + j["secao"]):
            continue
        m, v = clube(j["mandante"]), clube(j["visitante"])
        if not (m and v):   # texto corrido lido como jogo ("Wahda in their final match at Sharjah ...", 2005/06)
            continue
        pm, pv = _penaltis(j["obs"])
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        ent = j.get("entre")   # D-228 (25/12/2026): intervalo de datas na página = sem data, com a nota
        saida.append(_novo(m, v, j["gm"], j["gv"], None if ent else j["data"], "RSSSF", f"uae{fim}", pm=pm, pv=pv,
                           obs=[ler_rsssf.entre(*ent)] if ent else [], data_ordem=ent[0] if ent else None,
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


# nomes do site oficial (a lista é fechada: nome novo é erro; "Al Orooba" é o de Fujairah, não o antigo Sharjah)
SITE = {"Ajman": "Ajman", "Al Ain": "Al-Ain", "Al Bataeh": "Al-Bataeh", "Al Dhafra": "Al-Dhafra", "Al Jazira": "Al-Jazira",
        "Al Nasr": "Al-Nasr de Dubai", "Al Orooba": "Al-Urooba de Fujairah", "Al Shaab": "Al-Shaab",
        "Al Shabab": "Al-Shabab de Dubai", "Al Wahda": "Al-Wahda de Abu Dhabi", "Al Wasl": "Al-Wasl", "Bani Yas": "Baniyas",
        "Dibba": "Dibba Al-Fujairah", "Dibba Al-Hisn": "Dibba Al-Hisn", "Dubai": "Dubai CSC", "Emirates": "Emirates Club",
        "Fujairah": "Al-Fujairah", "Hatta": "Hatta", "Kalba": "Ittihad Kalba", "Khorfakkan": "Khor Fakkan",
        "Shabab AlAhli": "Shabab Al-Ahli", "Sharjah": "Sharjah"}


def _estadio(nome: str | None) -> str | None:
    if not nome:
        return None
    return re.sub(r"\bstadium\b", "Stadium", re.sub(r"\s+", " ", nome).strip())


def uaepl(fim: int) -> list[dict]:
    """Jogos do site oficial: {mandante, visitante, gm, gv, data, hora, rodada, estadio, codigo, gols, cartoes, sem_lado}
    (gols e cartões com o clube; None quando a página do jogo não tem linha do tempo)."""
    arq = DADOS / "uaepl" / f"{fim}.json"
    if not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        if o.get("gm") is None:
            continue
        m, v = SITE[o["mandante"]], SITE[o["visitante"]]
        ev = o.get("eventos")
        lado = {"m": m, "v": v}
        gols = cartoes = sem_lado = None
        if ev and (ev["gols"] or ev["cartoes"] or ev["subs"]):
            gols = [dict(g, clube=lado[g["lado"]]) for g in ev["gols"]]
            cartoes = [dict(c, clube=lado[c["lado"]]) for c in ev["cartoes"]]
            sem_lado = ev["sem_lado"]
        saida.append({"mandante": m, "visitante": v, "gm": o["gm"], "gv": o["gv"], "data": o["data"], "hora": o["hora"],
                      "rodada": o["rodada"], "estadio": _estadio(o["estadio"]), "codigo": o["codigo"], "gols": gols,
                      "cartoes": cartoes, "sem_lado": sem_lado})
    return saida
