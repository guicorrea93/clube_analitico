"""Jogos e tabelas de cada fonte da liga tailandesa, já com o nome de exibição dos clubes (clubes_tha.py). A temporada é a
escrita ("1996/97", "1997", "2020/21"): 1996/97 e 1997 terminam no mesmo ano.

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª divisão e a repescagem
  ficam fora; ler_rsssf.py). Os abandonados sem placar dado ficam de fora. Fase "Liga", menos a fase final dos 4 primeiros de 1996/97 ("Championship Playoffs":
  "Semifinais" e "Final"). Os jogos anulados ("[annulled]", os do Esan United, excluído em 2013) ficam de fora. Com
  intervalo de datas na página ("23/25- 1-97"), "entre" leva os dois dias e a data fica a do 1º, só por dentro (D-228:
  o pacote grava a data vazia; importar.py);
- rsssf_tabelas(tp): a tabela final da liga (a primeira da página), com a cidade e as notas entre colchetes tiradas da
  observação;
- ogol(tp): jogos do calendário do ogol (2009 em diante, menos 2016; só a fase de liga, R1, R2...; sem os sem placar).
  A edição do ogol de cada temporada sai do ano do primeiro jogo (o rótulo do ogol nem sempre é a temporada). A hora
  vai na hora da Tailândia (o ogol dá a de Brasília; hora_local, THA1-012);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_tha import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tha-1"
FASE_DO_PLAYOFF = {"semifinal": "Semifinais", "final": "Final"}
BRASILIA, BANGCOC = ZoneInfo("America/Sao_Paulo"), ZoneInfo("Asia/Bangkok")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_tha.REGRAS)")
    return c


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Teerasil 10; att: 12,000]" -> (12000, "[Teerasil 10]")."""
    m = re.search(r"[;,]?\s*att\s*:\s*([\d,.]+)", autores or "")
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "", "etapa": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str) -> list[dict]:
    saida = []
    pg = ler_rsssf.pagina(tp)
    for j in pg["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"]):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd"):   # "abandoned after 65 mins." (1996/97): sem resultado
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        pm, pv = _penaltis(j["obs"])
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        fase = "Liga"
        if re.match(r"(?i)championship playoffs?$", j["bloco"]):
            fase = next((f for k, f in FASE_DO_PLAYOFF.items() if j["secao"].lower().startswith(k)), "Liga")
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", ler_rsssf.ARQUIVO[tp][:-5], pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])), publico=publico,
                           rodada=int(rod.group(1)) if rod and fase == "Liga" else None, autores=autores,
                           obs_fonte=j["obs"], fase=fase, secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           wo=j.get("wo", False), campo=j.get("campo"), entre=j.get("entre")))
        if re.search(r"(?i)remaining \d+'", j["obs"]):   # D-259: o resto do jogo suspenso, jogado depois
            ab = next((x for x in reversed(pg.get("abandonados", [])) if (x["mandante"], x["visitante"]) ==
                       (j["mandante"], j["visitante"]) and x["data"] and j["data"] and x["data"] < j["data"]), None)
            if ab:
                saida[-1]["suspenso"] = (ab["data"], ab["obs"])
    return saida


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a primeira da página (as de baixo são a do meio do campeonato e as das copas)."""
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        if x["pos"] == 1 or not brutas:
            brutas.append([])
        brutas[-1].append(x)
    tabs = [[dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip()) for x in t]
            for t in brutas[:1]]
    for t in tabs:
        clubes = [x["clube"] for x in t]
        assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return tabs


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada: a que tem o primeiro jogo no ano em que a temporada começa."""
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if e["primeira"] and int(e["primeira"][:4]) == int(tp[:4]):
            return e["id"]
    return None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def hora_local(data: str | None, hora: str | None) -> str | None:
    """Hora do ogol (a de Brasília, com o horário de verão de antes de 2019) na hora da Tailândia (UTC+7).

    Revisão de 16/12/2026, THA1-012: o ogol.com.br mostra a hora de Brasília (2023/24 Nakhon Pathom x Port "09:00"; o
    transfermarkt dá 2:00 PM na hora da Europa Central, 19:00 em Bangkok). Conferido com o transfermarkt (cache da
    revisão, saison_id 2012 a 2025): a mesma hora em UTC em 2.616 de 2.677 jogos casados (98%); as 3.195 horas
    convertidas ficam entre 15:00 e 21:30 (antes, entre 05:00 e 11:30). Se a conversão mudar o dia (não acontece hoje),
    fica sem hora.
    """
    if not data or not hora or not re.fullmatch(r"\d{1,2}:\d{2}", hora):
        return None
    hh, mm = map(int, hora.split(":"))
    d = date.fromisoformat(data)
    local = datetime(d.year, d.month, d.day, hh, mm, tzinfo=BRASILIA).astimezone(BANGCOC)
    return local.strftime("%H:%M") if local.date() == d else None


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_local(o["data"], o.get("hora")),
                           rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
