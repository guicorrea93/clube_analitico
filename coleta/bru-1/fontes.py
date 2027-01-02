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

import datetime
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
from clubes_bru import clube  # noqa: E402
from datas_rsssf import MES_RX, MESES  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bru-1"
# Hora (conferência de 30/12/2026): o ogol dá a de Brasília, e o pacote a levava sem converter (05:00 e 09:15 em vez de
# 16:00 e 20:15); vai no fuso do Brunei (hora_local, UTC+8). Conferida com as 152 caixas de jogo da versão de 29/09/2023
# do artigo da Wikipédia da Super League de 2023 (revisão 1177729471, "16:00 UTC+8" e "20:15 UTC+8"): dos 125 jogos com
# hora no ogol, 115 caem em dias com caixa, e a caixa do dia tem a hora convertida em todos (nenhuma tem a hora de
# Brasília; os outros 10 são de dias sem caixa). A hora que a
# conta leva para outro dia ou para fora das 10h às 23h (os 8 "20:00" de 2020, 07:00 no Brunei) sai (hora_local)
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
        e = intervalo(j["nota_data"], j["data"]) if j["nota_data"] else None
        if e:   # D-228: só o intervalo ("[Jun 21,22]", "[Jan 19 or 20]"): sem data no pacote, o 1º dia só por dentro
            x["entre"] = e[:2]
            x["obs"].append(entre(*e[:2]))
            if e[2]:
                x["obs"].append(f"RSSSF: \"{e[2]}\"")
        elif j["nota_data"] and j["data"] and INCERTO.match(j["nota_data"]):
            x["incerto"] = True   # D-246: a nota (ou a data vazia) sai de datas_bloco, no importar.py
        elif j["nota_data"]:
            x["obs"].append(f"data incerta na RSSSF: \"{j['nota_data']}\"" if j["data"]
                            else f"sem data na RSSSF (\"{j['nota_data']}\")")
        saida.append(x)
    suspensos(saida, p, tp)
    # regra comum (a) (02/01/2027, BRU1-002): o resultado sem placar ("A bt B" venceu, "A lt B" perdeu, "A drw B"
    # empatou) entra como jogo sem os gols, com o resultado (vit_m, vit_v, emp), e conta na tabela; o id no fim da
    # temporada (novo), para os outros não mudarem
    for x in p["sem_placar"]:
        if x["tipo"] not in SEM_PLACAR_JOGO:
            continue
        esp, txt = SEM_PLACAR_JOGO[x["tipo"]]
        o = x["obs"].strip("[] ")
        j = _novo(_c(x["mandante"], tp), _c(x["visitante"], tp), None, None, x["data"], "RSSSF", fid,
                  rodada=x["rodada"], obs_fonte=x["obs"], fase_rsssf=x["fase"], grupo_rsssf=x["grupo"], especial=esp,
                  novo=True)
        j["obs"].append(f"{txt}, sem o placar (RSSSF: \"{x['linha']}\"" + (f"; \"[{o}]\"" if o and o not in x["linha"] else "") + "); a tabela "
                        "da RSSSF conta o resultado sem os gols")
        saida.append(j)
    return saida


# os resultados sem placar que entram como jogo: tipo da RSSSF -> (resultado_especial, texto)
SEM_PLACAR_JOGO = {"bt": ("vit_m", "vitória do mandante"), "lt": ("vit_v", "vitória do visitante"),
                   "drw": ("emp", "empate")}


# Regras comuns da Ásia (recado da revisão de 30/12/2026)
_INTERVALO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+(\d{{1,2}})(?!\d)\s*(?:,|-|&|/|\bor\b|\band\b)\s*"
                        rf"(?:{MES_RX}(?![a-z])\.?\s+)?(\d{{1,2}})(?!\d)\s*\??\s*(?:;\s*(.*?)\s*)?\]$", re.I)
INCERTO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+\d{{1,2}}\s*\?\s*\]$", re.I)


def intervalo(nota: str, d1: str | None) -> tuple[str, str, str] | None:
    """D-228: (1º dia, último dia, resto da nota) de "[Jun 21,22]", "[Jul 6,7?; inferred, home/away unclear]", "[Jan 19
    or 20]" ou "[Mar 30-Apr 1]"; d1 é o 1º dia já lido (com o ano). None quando a nota não é um intervalo."""
    m = _INTERVALO.match((nota or "").strip())
    if not m or not d1 or (MESES[m.group(1).lower()[:3]], int(m.group(2))) != (int(d1[5:7]), int(d1[8:])):
        return None
    mes2 = MESES[(m.group(3) or m.group(1)).lower()[:3]]
    try:
        d2 = datetime.date(int(d1[:4]) + (1 if mes2 < int(d1[5:7]) else 0), mes2, int(m.group(4))).isoformat()
    except ValueError:
        return None
    return (d1, d2, m.group(5) or "") if d2 > d1 else None


def entre(d1: str, d2: str, fonte: str = "") -> str:
    """A nota da D-228: "data entre 21 e 22/06 (a página dá só o intervalo)"; "30/09 e 01/10" se o mês muda; com o dia de
    outra fonte (D-245): "(a página dá só o intervalo; dia do ogol)"."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo" + (f"; dia do {fonte})" if fonte else ")")


def datas_bloco(r: dict) -> None:
    """D-246: o dia marcado com "?" ("[Jul 30?]") fica, com a nota "data incerta (a página: 30/07?)"; sem data (o dia só
    por dentro, para a ordem dos ids) se um dos clubes ficaria com 2 jogos no mesmo dia. Nenhuma outra fonte tem esses
    anos (o ogol começa em 2014). Põe na edição a contagem da D-228 e da D-246."""
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] and not j.get("entre") for c in (j["mandante"], j["visitante"]))
    n228 = n246 = 0
    for j in r["jogos"]:
        if j.get("entre"):
            n228 += 1
        elif j.get("incerto"):
            d = j["data"]
            n246 += 1
            if any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
                j["sem_data"] = True
                j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
            else:
                j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
    if n228:
        r["obs"].append(f"{n228} jogo(s) com só o intervalo de datas na RSSSF (\"[Jun 21,22]\"): sem data, com a nota "
                        "\"data entre ...\" (D-228)")
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"[Jul 30?]\"): fica o dia, com a nota (D-246)")


def suspensos(saida: list[dict], p: dict, tp: str) -> None:
    """D-259: o jogo completado depois do minuto em que parou ("[remaining 33']") é um jogo só, com o placar final, a data
    do início (a do "abd" do mesmo par, antes) e a nota "suspenso em ... e completado em ..."; a data do fim fica só por
    dentro (data_ordem: a ordem dos ids não muda). O "abd" sai da lista dos sem placar (rsssf_sem_placar)."""
    abd = [dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp)) for x in p["sem_placar"]
           if x["tipo"] == "abd" and x["data"]]
    for x in saida:
        m = re.fullmatch(r"(?i)remaining (\d+)'", x["obs_fonte"].strip("[] "))
        if not m or not x["data"]:
            continue
        a = [y for y in abd if (y["mandante"], y["visitante"]) == (x["mandante"], x["visitante"]) and y["data"] < x["data"]]
        if not a:
            continue
        ini = max(a, key=lambda y: y["data"])["data"]
        fim = x["data"]
        x["data_ordem"], x["data"], x["suspenso_de"] = fim, ini, ini
        x["obs"] = [o for o in x["obs"] if not o.startswith("o jogo foi abandonado antes e completado nesta data")]
        x["obs"].insert(0, f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]} "
                           f"(os {m.group(1)}' que faltavam; RSSSF: \"[{x['obs_fonte'].strip('[] ')}]\"); o placar é o final")


def rsssf_anulados(tp: str) -> list[dict]:
    return [dict(j, mandante=_c(j["mandante"], tp), visitante=_c(j["visitante"], tp))
            for j in ler_rsssf.pagina(tp)["jogos"] if _anulado(j)]


def rsssf_sem_placar(tp: str) -> list[dict]:
    """Sem o "abd" que foi completado depois (D-259: virou um jogo só, rsssf_jogos)."""
    juntados = {(j["mandante"], j["visitante"], j["suspenso_de"]) for j in rsssf_jogos(tp) if j.get("suspenso_de")}
    return [y for y in (dict(x, mandante=_c(x["mandante"], tp), visitante=_c(x["visitante"], tp))
                        for x in ler_rsssf.pagina(tp)["sem_placar"])
            if not (y["tipo"] == "abd" and (y["mandante"], y["visitante"], y["data"]) in juntados)
            and y["tipo"] not in SEM_PLACAR_JOGO]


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
                           hora=hora_local(o["data"], o.get("hora"), "Asia/Brunei"), rodada=o.get("rodada")))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)
