"""Jogos e tabelas de cada fonte da liga da Cisjordânia, já com o nome de exibição dos clubes (clubes_ple.py). A temporada
é a das páginas da RSSSF ("1984", "2018/19").

- rsssf_jogos(tp): jogos do trecho da liga na página da RSSSF (ler_rsssf.trecho). Ficam fora os anulados ("[annulled]",
  com o jogo de novo depois: 2009/10 e 2020/21) e os abandonados sem o resultado mantido; o abandonado com o resultado
  mantido ("result stood") entra com o placar dele, e o resto do jogo abandonado jogado depois ("[remaining time]",
  "[second half]") entra com o placar final. O desempate pelo 10º lugar de 2008/09 ("Playoff for Tenth Place") fica na
  fase "Desempate do 10º lugar" (a página repete a tabela final e o desempate no fim das rodadas: os repetidos saem);
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos do trecho; a "Halfway Table" tem menos; em 2023/24, a
  "Table at abandonment"), com as notas entre colchetes ("[C]", "[P]", "[East Jerusalem]", o confronto direto) tiradas
  da observação;
- ogol(tp): jogos do calendário do ogol (2014/15 e de 2017/18 a 2023/24; só os com placar); a edição do ogol de cada
  temporada em OGOL_ID (o rótulo do seletor é a temporada; as edições de 2005/06 a 2013/14, 2015/16 e 2016/17 não têm
  jogos);
- wiki_tabela(tp): a tabela do artigo da temporada na Wikipédia (wiki.py; não há matriz de resultados).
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
from clubes_ple import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, SEM_DATA_RODADA, SOCCERWAY, SOCCERWAY_NOME  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "ple-1"
# clubes que desistiram e tiveram todos os jogos anulados (nenhum na Cisjordânia)
ANULADOS: dict = {}
# temporada -> id da edição do ogol (o rótulo do seletor; só as edições com jogos)
OGOL_ID: dict[str, int] = {
    "2014/15": 82949, "2017/18": 125239, "2018/19": 129043, "2019/20": 150978, "2020/21": 154084, "2021/22": 159680,
    "2022/23": 167902, "2023/24": 177586,
}
DESEMPATE = re.compile(r"(?i)^playoff for tenth")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_ple.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str) -> list[dict]:
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida, vistos = [], set()
    for j in p["jogos"]:
        if re.search(r"(?i)annulled", j["obs"]):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result (apparently )?stood", j["obs"]):
            continue
        chave = (j["secao"], j["data"], j["mandante"], j["visitante"], j["gm"], j["gv"])
        if chave in vistos:   # a tabela final e o desempate repetidos no fim da página (2008/09)
            continue
        vistos.add(chave)
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        desempate = bool(DESEMPATE.match(j["secao"]))
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                           obs_fonte=j["obs"], secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           campo=j.get("campo"), fase="Desempate do 10º lugar" if desempate else "Liga"))
        o = j["obs"].strip(" []")
        if re.search(r"(?i)result (apparently )?stood", o):
            saida[-1]["obs"].append(f"abandonado, com o resultado mantido (RSSSF: \"{o}\")")
        if re.search(r"(?i)^remaining time$|^second half$", o):
            ini, fim = j.get("inicio"), saida[-1]["data"]
            if ini and fim and ini != fim:   # D-259 (30/12/2026): um jogo só, com a data do início
                saida[-1].update(data=ini, data_ordem=fim)   # o id continua na ordem do dia do fim, como antes
                saida[-1]["obs"].append(f"suspenso em {ini[8:]}/{ini[5:7]}/{ini[:4]} e completado em "
                                        f"{fim[8:]}/{fim[5:7]}/{fim[:4]} (RSSSF: \"[{o}]\"); o placar é o final")
            else:
                saida[-1]["obs"].append(f"o resto do jogo abandonado, jogado em outro dia (RSSSF: \"[{o}]\"); o placar é o final")
        if j.get("incerta"):   # D-246 (30/12/2026): o dia com "?" no cabeçalho fica, com a nota
            saida[-1]["obs"].append(f"data incerta (a página: {j['incerta']})")
        if re.search(r"(?i)^replay", o):
            saida[-1]["obs"].append(f"jogo de novo (RSSSF: \"[{o}]\"); o primeiro jogo, abandonado ou anulado, fica fora")
        if re.search(r"(?i)also reported", o):
            saida[-1]["obs"].append(f"a RSSSF dá outro placar possível (\"[{o}]\"); fica o da lista, que fecha a tabela dela")
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) < ant or x["secao"] != brutas[-1][-1]["secao"]:
            if not (brutas and x["pos"] == ant + 1 and x["bloco"] == brutas[-1][-1]["bloco"]):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira)."""
    brutas = _blocos(tp)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    ed = OGOL_ID.get(tp)
    return ed if ed and (DADOS / "ogol" / f"{ed}.json").exists() else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           None if (o["data"] or "").startswith("0000") else o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def soccerway(tp: str) -> list[dict]:
    """Os jogos da página de resultados do Soccerway (o formato do flashscore embutido: registros "~AA÷id", AD = a hora
    unix, AE/AF = mandante/visitante, AG/AH = os gols, ER = a rodada), com o dia na hora da Palestina (UTC+2; os jogos
    são às 14h UTC, o dia não muda com o horário de verão). Cada jogo uma vez (a página repete o feed)."""
    arq = DADOS / "soccerway" / SOCCERWAY.get(tp, "-")
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8", errors="replace")
    vistos, saida = set(), []
    for rec in t.split("~AA÷")[1:]:
        sid = rec.split("¬", 1)[0]
        d = dict(x.split("÷", 1) for x in rec.split("¬") if "÷" in x)
        if sid in vistos or not all(k in d for k in ("AD", "AE", "AF")) or d.get("AG", "") == "":
            continue
        vistos.add(sid)
        m, v = (SOCCERWAY_NOME.get(n, (None,))[0] or _c(n, tp) for n in (d["AE"], d["AF"]))
        dia = (datetime.datetime.fromtimestamp(int(d["AD"]), datetime.timezone.utc) + datetime.timedelta(hours=2)).date()
        rod = re.match(r"(?i)round\s+(\d+)", d.get("ER", ""))
        saida.append(_novo(m, v, int(d["AG"]), int(d["AH"]), dia.isoformat(), "Soccerway", f"soccerway:{sid}",
                           rodada=int(rod.group(1)) if rod else None, secao=d.get("ER", ""), nomes=(d["AE"], d["AF"]),
                           ts=int(d["AD"])))
    return sorted(saida, key=lambda j: (j["ts"], j["rodada"] or 0, j["mandante"]))


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
