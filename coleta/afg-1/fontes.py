"""Jogos e tabelas de cada fonte da liga do Afeganistão, já com o nome de exibição dos clubes (clubes_afg.py).

- rsssf_jogos(tp): os jogos com placar do trecho da liga na página da RSSSF (ler_rsssf.py), com a data, a rodada, a
  seção (grupo, semifinal, 3º lugar, final), a perna (ida e volta das semifinais de 2013 a 2017), a prorrogação e os
  pênaltis ("[aet, 7-8 pen]") e os autores; os anulados ("[annulled]") vêm marcados;
- rsssf_sem_placar(tp): os resultados sem placar (2021: "Istiqlal  -  Jabal Siraj"), que não entram como jogos e vão
  para a observação da edição;
- rsssf_tabelas(tp): as tabelas do trecho com o nome do clube (a "Final Table" da liga ou as dos grupos);
- ogol(tp): os jogos do calendário do ogol da temporada (OGOL_ID; o ogol só tem 2012 a 2020 e 2022). Em 2022 o ogol dá
  o Atalan Club com o nome e o código da franquia De Maiwand Atalan ("De Maiwand Atalan 2-4 Wahidy", 08/11/2022; a
  RSSSF "Atalan 2-4 Wahidy"): OGOL_NOME;
- wiki_tabelas(tp): as tabelas do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_afg import clube  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "afg-1"
# temporada -> edição do ogol (os rótulos do seletor batem com o ano)
OGOL_ID = {"2012": 55300, "2013": 62544, "2014": 84026, "2015": 92302, "2016": 101925, "2017": 120193,
           "2018": 131161, "2019": 147480, "2020": 150045, "2022": 175688}
# (temporada, nome no ogol) -> clube, quando a regra do nome não serve
OGOL_NOME = {("2022", "De Maiwand Atalan"): "Atalan"}
# Hora: o ogol dá a de Brasília (2012, 2013 e 2020 têm hora); vai no fuso do Afeganistão (hora_local). Conferida em
# 30/12/2026 com as caixas de jogo da Wikipédia (hora local, "16:00 AFT"): 2012 e 2013 batem depois da conversão (11 de
# 11), 2020 não (0 de 15: meia hora ou duas horas de diferença). A hora da caixa da Wikipédia, quando há, vale sobre a do
# ogol (importar.caixas_wiki). Antes a hora do ogol ia como se fosse a local.
FUSO = "Asia/Kabul"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_afg.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "secao": "", "perna": "", "gols": [], "obs": [],
         "anulado": False, "awd": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        o = j["obs"].strip("[] ")
        x = _novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "RSSSF", fid,
                  rodada=j["rodada"], autores=j["autores"], obs_fonte=j["obs"], secao=j["secao"], grupo=j["grupo"],
                  perna=j["perna"], anulado=bool(re.search(r"(?i)annulled", o)))
        x["incerto"] = bool(j["data_duvida"] and j["data"])   # D-246: a nota sai depois do laço
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        pen = re.search(r"(\d+)-(\d+)\s*pen", o)
        if pen:
            x["pm"], x["pv"] = int(pen.group(1)), int(pen.group(2))
        if re.search(r"(?i)also reported", o):
            x["obs"].append(f"divergência na RSSSF: \"{o}\"")
        elif re.search(r"(?i)replay", o):
            x["obs"].append("jogo jogado de novo (RSSSF: \"replay\")")
        saida.append(x)
    # D-246 (regra comum, 30/12/2026): o dia marcado com "?" na página ("[Mar 25?]", 2021) fica, com "data incerta (a
    # página: 25/03?)"; sem data (o dia só por dentro, data_ordem: a ordem dos ids não muda) se um dos clubes ficaria com
    # 2 jogos no mesmo dia. Nenhuma outra fonte tem o jogo (o ogol não tem 2021).
    dia = Counter((c, x["data"]) for x in saida if x["data"] for c in (x["mandante"], x["visitante"]))
    for x in saida:
        if x["incerto"]:
            d = x["data"]
            if any(dia[(c, d)] > 1 for c in (x["mandante"], x["visitante"])):
                x["data_ordem"], x["data"] = d, None
                x["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
            else:
                x["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
    return saida


def rsssf_sem_placar(tp: str) -> list[dict]:
    return [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp))
            for x in ler_rsssf.pagina(tp)["sem_placar"]]


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str, titulo: str = "Final Table") -> list[list[dict]]:
    """As tabelas finais do trecho (as dos grupos na APL; a da liga, uma vez só, na ACL: a página repete a tabela no
    começo e no fim)."""
    tabs = [_com_clube(t, tp) for t in ler_rsssf.pagina(tp)["tabelas"] if t[0]["titulo"].startswith(titulo)]
    unicas = []
    for t in tabs:
        if not any([(x["clube"], x["pontos"], x["gp"]) for x in t] == [(y["clube"], y["pontos"], y["gp"]) for y in u]
                   for u in unicas):
            unicas.append(t)
    return unicas


def ogol(tp: str) -> list[dict]:
    ed = OGOL_ID.get(tp)
    arq = DADOS / "ogol" / f"{ed}.json"
    if not ed or not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        m = OGOL_NOME.get((tp, o["mandante"])) or clube(o["mandante"], tp)
        v = OGOL_NOME.get((tp, o["visitante"])) or clube(o["visitante"], tp)
        if m is None or v is None or o["gols_mandante"] is None:
            continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=hora_local(o["data"], o.get("hora"), FUSO), rodada=o.get("rodada"), fase_ogol=o.get("fase"),
                           resultado=o.get("resultado", "")))
    return saida


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)
