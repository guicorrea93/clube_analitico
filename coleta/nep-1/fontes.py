"""Jogos e tabelas de cada fonte da liga do Nepal, já com o nome de exibição dos clubes (clubes_nep.py).

- rsssf_jogos(tp): os jogos com placar do trecho da A-Division na página da RSSSF (ler_rsssf.py), com a data, a rodada,
  a seção (a fase, em 2004, 2012/13 e 2013/14) e os autores; os jogos dados ("awd") com o placar dado, menos em
  explicacoes.CAMPO (2023, decisão do Guilherme: o placar de campo); os de explicacoes.JOGO_FORA ficam de fora;
- rsssf_sem_placar(tp): os jogos abandonados ("abd") e jogados de novo, que não entram como jogos e vão para a
  observação da edição;
- rsssf_tabela(tp, titulo, secao): a tabela final da liga (a última com o título pedido; sem ela, a de mais jogos);
- ogol(tp): os jogos do calendário do ogol da temporada (OGOL_EDICAO: o rótulo do seletor está deslocado, "2017/18" é a
  2018/19), só os dos clubes da liga e dentro das datas da RSSSF;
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
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from datas_rsssf import MESES  # noqa: E402
from clubes_nep import clube  # noqa: E402
from explicacoes import CAMPO, JOGO_FORA  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "nep-1"
# temporada -> edição do ogol (pelas datas dos jogos; o rótulo do seletor entre parênteses). As edições de 1986 a
# 2013/14 não têm jogos no ogol (baixadas em 23/12/2026: 0 jogos)
OGOL_EDICAO = {
    "2018/19": 130997,   # "2017/18", a-division-league-2018
    "2019/20": 142451,   # "2019/20"
    "2021/22": 165089,   # "2021/22"
    "2023": 179409,      # "2022/23", a-division-league-2023
}
# o clube do ogol pelo código, quando o nome engana: na 2021/22 o ogol dá "Nepal Army" (66486, o código do Nepal Army
# nas outras temporadas) nos jogos do APF e "Tribhuvan Army" (28415) nos do Tribhuvan Army Club; os 13 jogos do
# "Nepal Army" casam com os do APF na RSSSF (mesma data e mesmo adversário)
OGOL_CODIGO = {("2021/22", "66486"): "APF FC"}
# Hora: o ogol dá a de Brasília (só a 2023 tem hora); vai no fuso do Nepal (hora_local, +8h45). Conferida em 30/12/2026
# com o comunicado da ANFA no Kathmandu Post de 30/04/2023 ("a-division-league-matches-postponed"): os 4 jogos de 30/04
# batem depois da conversão (Sankata x Jawalakhel 13:00, Church Boys x Manang 15:30, Sherpa x Tribhuvan Army 16:30 e
# Machhindra x Satdobato 18:00 NST; o ogol 04:15, 06:45, 07:45 e 09:15). Antes a hora ia como se fosse a local.
FUSO = "Asia/Kathmandu"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_nep.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "secao": "", "gols": [], "obs": [], "awd": False,
         "campo": None, "intervalo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if (tp, j["data"], m, v) in JOGO_FORA:
            continue
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=j["rodada"], autores=j["autores"],
                  obs_fonte=j["obs"], secao=j["secao"], awd=j["awd"], campo=j["campo"], intervalo=j["intervalo"])
        o = j["obs"].strip("[] ")
        if j["awd"] and tp in CAMPO and j["campo"]:   # 2023: o placar de campo (decisão do Guilherme)
            x["gm"], x["gv"] = j["campo"]
            x["awd"], x["campo"] = False, None
            x["obs"].append(CAMPO[tp])
        elif j["awd"]:
            x["obs"].append(f"jogo dado (RSSSF: \"{o}\")")
        elif re.search(r"(?i)remaining", o):
            pass   # o jogo completado em outro dia: a nota vem de suspensos() (2023) ou de explicacoes.JOGO_CORRIGE (2010)
        elif o and not re.fullmatch(r"\w+\]?", o):
            x["obs"].append(f"RSSSF: \"{o}\"")
        if j["intervalo"] and not j["data"]:
            x["obs"].append(entre(j["intervalo"], tp))
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        saida.append(x)
    suspensos(saida, p, tp)
    return saida


def entre(intervalo: str, tp: str) -> str:
    """D-228 (regra comum, 30/12/2026): a nota padrão do jogo da rodada com só o intervalo ("Round 1 [May 3-5]", 2000):
    "data entre 3 e 5/05 (a página dá só o intervalo)" (antes: "sem a data: a RSSSF dá só o intervalo da rodada (May
    3-5)"). O jogo já fica sem data (a ordem dos ids de 2000 é a das rodadas). Nenhuma outra fonte tem 2000."""
    m = re.fullmatch(r"(\w+)\.?\s+(\d{1,2})\s*-\s*(\d{1,2})", intervalo.strip())
    mes = MESES[m.group(1).lower()[:3]]
    return f"data entre {int(m.group(2))} e {int(m.group(3))}/{mes:02d} (a página dá só o intervalo)"


def suspensos(saida: list[dict], p: dict, tp: str) -> None:
    """D-259 (regra comum, 30/12/2026): o jogo completado depois do minuto em que parou ("[remaining 40']", 2023) é um jogo
    só, com o placar final, a data do início (a do "abd" do mesmo par, antes) e a nota "suspenso em ... e completado em
    ..."; a data do fim fica só por dentro (data_ordem: a ordem dos ids não muda). O "abd" sai da lista dos sem placar.
    Em 2010 o começo do jogo tem placar (não é "abd"): explicacoes.JOGO_FORA e JOGO_CORRIGE."""
    abd = [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp)) for x in p["sem_placar"]
           if x["tipo"] == "abd" and x["data"]]
    for x in saida:
        m = re.fullmatch(r"(?i)remaining (\d+)'", x["obs_fonte"].strip("[] "))
        if not m or not x["data"]:
            continue
        a = [y for y in abd if (y["mandante"], y["visitante"]) == (x["mandante"], x["visitante"]) and y["data"] < x["data"]]
        if not a:
            continue
        ini, fim = max(a, key=lambda y: y["data"])["data"], x["data"]
        x["data_ordem"], x["data"], x["suspenso_de"] = fim, ini, ini
        x["obs"].insert(0, f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]} "
                           f"(os {m.group(1)}' que faltavam; RSSSF: \"[{x['obs_fonte'].strip('[] ')}]\"); o placar é o final")


def rsssf_sem_placar(tp: str) -> list[dict]:
    """Sem o "abd" que foi completado depois (D-259: virou um jogo só, rsssf_jogos)."""
    juntados = {(j["mandante"], j["visitante"], j["suspenso_de"]) for j in rsssf_jogos(tp) if j.get("suspenso_de")}
    return [y for y in (dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp))
                        for x in ler_rsssf.pagina(tp)["sem_placar"])
            if not (y["tipo"] == "abd" and (y["mandante"], y["visitante"], y["data"]) in juntados)]


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    # a linha do clube excluído sem os números (" -.Morang FC (Morang)   excluded", 2018/19) sai
    t = [x for x in t if not (x["pos"] is None and x["jogos"] is None)]
    t = [dict(x, clube=_c(x["nome"], tp)) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabela(tp: str, titulo: str = "Final Table", secao: str | None = None) -> list[dict]:
    tabs = [t for t in ler_rsssf.pagina(tp)["tabelas"] if secao is None or t[0]["secao"] == secao]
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
        m = OGOL_CODIGO.get((tp, o.get("mandante_id"))) or clube(o["mandante"], tp)
        v = OGOL_CODIGO.get((tp, o.get("visitante_id"))) or clube(o["visitante"], tp)
        if m not in clubes or v not in clubes or o["gols_mandante"] is None:
            continue
        if datas:
            ini = (datetime.date.fromisoformat(datas[0]) - datetime.timedelta(days=15)).isoformat()
            fim = (datetime.date.fromisoformat(datas[1]) + datetime.timedelta(days=15)).isoformat()
            if not ini <= o["data"] <= fim:
                continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=hora_local(o["data"], o.get("hora"), FUSO), rodada=o.get("rodada")))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)
