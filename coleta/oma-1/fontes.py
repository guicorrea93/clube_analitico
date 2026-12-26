"""Jogos e tabelas de cada fonte da liga omanita, já com o nome de exibição dos clubes (clubes_oma.py). A temporada é a
da lista de campeões da RSSSF ("1975/76", "1999/00", "2025/26").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, a Prime Cup, a
  Professional Cup, a 1ª divisão e a repescagem ficam fora; ler_rsssf.py), com a data; na rodada de vários dias, "entre"
  leva o 1º e o último dia (D-228; a data fica a do 1º, só para a ordem). Os desempates ficam em fases
  próprias: "Championship Playoff" (2011/12 e 2012/13) na fase "Desempate do título", com os pênaltis; "Second Place
  Playoff" (1998/99) na fase "Desempate do 2º lugar". Os abandonados sem placar dado ("abd") ficam de fora;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com as notas entre
  colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (de 2016/17 em diante; só a liga; sem os sem placar), com a hora de Omã (o
  ogol dá a de Brasília; hora_local);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(1, str(AQUI.parent / "comum-asia"))
import ler_rsssf  # noqa: E402
from ogol import hora_local  # noqa: E402
import wiki  # noqa: E402
from clubes_oma import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "oma-1"
DESEMPATE = re.compile(r"(?i)^championship play-?off")
SEGUNDO = re.compile(r"(?i)^second place play-?off")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings|ranking))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^R\d+$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_oma.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ahmad Radi 3. Att: 5,000]" -> (5000, "[Ahmad Radi 3]")."""
    m = re.search(r"[;,.]?\s*att\s*:\s*([\d,.]+)", autores or "", flags=re.I)
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None, todos: bool = False) -> list[dict]:
    """Com p (um trecho já lido, parte2.py) e todos, sem o corte dos jogos de mata-mata."""
    if tp not in ler_rsssf.ARQUIVO:   # 1975/76 a 1982/83, 1984/85, 1986/87, 1988/89 a 1990/91, 1992/93, 1993/94
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        # o abandonado fica fora, menos o de resultado mantido
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        if not todos and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        desempate = bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        segundo = bool(SEGUNDO.match(j["secao"]) or SEGUNDO.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate or segundo else None
        fase = "Desempate do título" if desempate else "Desempate do 2º lugar" if segundo else "Liga"
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase=fase, entre=j.get("entre"),
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        # tabela nova quando a posição volta (o empatado sem número repete a posição do de cima: a mesma tabela)
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:   # o "-." fica na tabela de cima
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
    """O id da edição do ogol da temporada, pelo rótulo ("2018/19")."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def _co(nome: str, tp: str) -> str:
    return OGOL_CORRIGE.get((tp, nome), {}).get("clube") or _c(nome, tp)


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = _co(o["mandante"], tp), _co(o["visitante"], tp)
        # Hora: o ogol dá a de Brasília; vai na de Omã (UTC+4). Conferido em 24/12/2026: em 2025/26, a mesma hora em
        # UTC em 123 de 136 jogos do transfermarkt e em 98 de 99 do Soccerway; em 2022/23, em 102 de 103 do Soccerway.
        # As horas de 2025/26 ficam entre 16:40 e 22:30 (antes, entre 09:40 e 15:30).
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_local(o["data"], o.get("hora"), "Asia/Muscat"),
                           rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_co(o["mandante"], tp), visitante=_co(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def ogol_jogo(tp: str, fase: str) -> list[dict]:
    """Os jogos do ogol de uma fase que não é de rodada ("F": o desempate do título de 1994/95)."""
    return [dict(o, mandante=_co(o["mandante"], tp), visitante=_co(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if o.get("fase") == fase]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
