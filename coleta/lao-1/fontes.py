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
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_lao import clube  # noqa: E402
from datas_rsssf import MES_RX, MESES, mes_dia  # noqa: E402
from ogol import hora_local  # noqa: E402
from explicacoes import DIA_CONFIRMADO  # noqa: E402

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
# Hora: o ogol dá a de Brasília (2013, 2015, 2024/25 e 2025/26 têm hora); vai no fuso de Laos (hora_local). Conferida em
# 30/12/2026 com o gesamtspielplan do transfermarkt (hora da Europa Central): em UTC, 55 de 56 jogos casados iguais em
# 2024/25 e 59 de 76 em 2025/26 (os outros 17, de 01/10 a 06/11/2025, com meia hora ou uma hora de diferença, e o de
# 02/10/2024 ficam sem hora: explicacoes.SEM_HORA); 2013 e 2015 não têm hora no transfermarkt. Antes a hora ia como se
# fosse a local. As páginas do transfermarkt (gesamtspielplan e torschuetzenliste) ficam em data/cache/tm-lao-1/.
FUSO = "Asia/Vientiane"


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
            e = intervalo(j["data_texto"], tp)
            if e:   # D-228: só o intervalo ("[Jan 5,6]", "[Jun 6-14?]"): sem data, com a nota
                x["entre"] = e
                x["obs"].append(entre(*e))
            elif INCERTO.match(j["data_texto"].strip()):   # D-246: a nota (e a data) saem de datas_bloco, no importar.py
                x["incerto"] = dia_incerto(j["data_texto"], tp)
            else:
                x["obs"].append(f"data incerta na RSSSF: \"{j['data_texto']}\"")
            if inferido:
                x["obs"].append("resultado inferido pela RSSSF (\"Inferred Results\")")
        if re.search(r"(?i)\baet\b", o):
            x["prorrogacao"] = True
        saida.append(x)
    suspensos(saida, p, tp)
    return saida


# Regras comuns da Ásia (recado da revisão de 30/12/2026). Os jogos de data incerta já ficavam sem data (e a ordem dos
# ids os põe no fim da fase): a D-228 só padroniza a nota; a D-246 devolve o dia, que fica fora da ordem (data_ordem).
_INTERVALO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+(\d{{1,2}})(?!\d)\s*(?:,|-)\s*(?:{MES_RX}(?![a-z])\.?\s+)?"
                        r"(\d{1,2})(?!\d)\s*\??\s*\]$", re.I)
INCERTO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+\d{{1,2}}\s*\?\s*\]$", re.I)


def dia_incerto(texto: str, tp: str) -> str:
    mes, dia, ano = mes_dia(texto.replace("?", ""))
    return datetime.date(ano or ler_rsssf.ano_da_data(mes, tp), mes, dia).isoformat()


def intervalo(texto: str, tp: str) -> tuple[str, str] | None:
    """D-228: o 1º e o último dia de "[Jan 5,6]" ou "[Jun 6-14?]"; None quando não é um intervalo de dias seguidos ("[Nov
    5 or 12?]", dois dias possíveis, fica como está: sem data, com a nota da página)."""
    m = _INTERVALO.match((texto or "").strip())
    if not m:
        return None
    d1 = dia_incerto(f"[{m.group(1)} {m.group(2)}]", tp)
    mes2 = MESES[(m.group(3) or m.group(1)).lower()[:3]]
    try:
        d2 = datetime.date(int(d1[:4]) + (1 if mes2 < int(d1[5:7]) else 0), mes2, int(m.group(4))).isoformat()
    except ValueError:
        return None
    return (d1, d2) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """A nota da D-228: "data entre 5 e 6/01 (a página dá só o intervalo)"; "30/09 e 01/10" se o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def datas_bloco(r: dict) -> None:
    """D-246: o dia marcado com "?" ("[Oct 23?]") fica, com a nota "data incerta (a página: 23/10?)"; se o ogol dá o
    mesmo jogo (o mesmo par e placar, casado pela conferência) em outro dia, fica o dia do ogol, com "data incerta (a
    página: 18/05?; dia do ogol)"; sem data se um dos clubes ficaria com 2 jogos no mesmo dia. O dia fica fora da ordem
    dos ids (data_ordem "9999", a posição de antes). Chamado depois da conferência com o ogol. Põe na edição a contagem."""
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] for c in (j["mandante"], j["visitante"]))
    n228 = n246 = 0
    for j in r["jogos"]:
        if j.get("entre"):
            n228 += 1
        if not j.get("incerto"):
            continue
        n246 += 1
        d = j["incerto"]
        og = (j.get("_ogol") or j.get("_ogol_virado") or {}).get("data")
        nota = f"data incerta (a página: {d[8:]}/{d[5:7]}?"
        conf = DIA_CONFIRMADO.get((r["tp"], j["mandante"], j["visitante"], d))
        if conf:   # o dia da página confirmado por uma 3ª fonte (explicacoes.DIA_CONFIRMADO)
            j["obs"] = [o for o in j["obs"] if not o.startswith("o ogol dá o mando trocado")] + [conf]
            j["data"] = d
        elif og and og != d and not any(dia[(c, og)] for c in (j["mandante"], j["visitante"])):
            j["obs"].append(nota + "; dia do ogol)")
            j["data"] = og
        elif any(dia[(c, d)] for c in (j["mandante"], j["visitante"])):
            j["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
            continue
        else:
            j["obs"].append(nota + ")")
            j["data"] = d
        j["data_ordem"] = "9999"
        for c in (j["mandante"], j["visitante"]):
            dia[(c, j["data"])] += 1
    if n228:
        r["obs"].append(f"{n228} jogo(s) com só o intervalo de datas na RSSSF (\"[Jan 5,6]\"): sem data, com a nota "
                        "\"data entre ...\" (D-228)")
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"[Oct 23?]\"): fica o dia, com a nota (D-246)")


def suspensos(saida: list[dict], p: dict, tp: str) -> None:
    """D-259: o jogo completado depois do minuto em que parou ("[remaining 9']", 2019) é um jogo só, com o placar final, a
    data do início (a do "abd" do mesmo par, antes) e a nota "suspenso em ... e completado em ..."; a data do fim fica só
    por dentro (data_ordem: a ordem dos ids não muda). O "abd" sai da lista dos sem placar (rsssf_sem_placar)."""
    abd = [dict(x, mandante=clube(x["mandante"], tp), visitante=clube(x["visitante"], tp)) for x in p["sem_placar"]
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
        x["obs"] = [o for o in x["obs"] if o != f"RSSSF: \"{m.group(0)}\""]
        x["obs"].insert(0, f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em {fim[8:]}/{fim[5:7]}/{fim[:4]} "
                           f"(os {m.group(1)}' que faltavam; RSSSF: \"[{m.group(0)}]\"); o placar é o final")


def rsssf_sem_placar(tp: str) -> list[dict]:
    """Sem o "abd" que foi completado depois (D-259: virou um jogo só, rsssf_jogos)."""
    juntados = {(j["mandante"], j["visitante"], j["suspenso_de"]) for j in rsssf_jogos(tp) if j.get("suspenso_de")}
    saida = []
    for x in ler_rsssf.pagina(tp)["sem_placar"]:
        m, v = clube(x["mandante"], tp), clube(x["visitante"], tp)
        if x["mandante"] == "[unknown]" and v:
            saida.append(dict(x, mandante="(desconhecido)", visitante=v))
        elif "/" in x["visitante"] and m:
            saida.append(dict(x, mandante=m))
        elif m and v and not (x["tipo"] == "abd" and (m, v, x["data"]) in juntados):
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
                           hora=hora_local(o["data"], o.get("hora"), FUSO), rodada=o.get("rodada")))
    return saida


def wiki_tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    return wiki.tabela(tp, clubes)


def wiki_resultados(tp: str) -> list[tuple[str, str, int, int]]:
    return wiki.resultados(tp)


def dias(a: str | None, b: str | None) -> int:
    if not a or not b:
        return 999
    return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
