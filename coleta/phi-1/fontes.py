"""Jogos e tabelas de cada fonte da PFL, já com o nome de exibição dos clubes (clubes_phi.py). A temporada é a da lista
de campeões da RSSSF ("2017", "2022/23").

- rsssf_jogos(tp, p): os jogos do trecho da PFL na página da RSSSF (ler_rsssf.py; as copas, a Philippine Premier League
  de 2019 e a Final Series de 2024/25 ficam fora). O abandonado fica de fora e o "[replay]" entra, com a nota do
  abandonado; o não jogado com o placar presumido pela RSSSF (2019) entra como dado, com a nota;
- rsssf_tabelas(tp, p): as tabelas do trecho, em blocos (a última é a final), com as notas entre colchetes tiradas da
  observação;
- ogol(tp): jogos do calendário do ogol, com placar. O rótulo do seletor do ogol não é sempre a temporada da RSSSF
  ("2023" é a 2022/23 e "2026" é a 2025/26: OGOL_ROTULO); as edições de 2010 a 2016 do ogol são a UFL (fora);
- wiki_tabela(tp), wiki_tabelas(tp), wiki_resultados(tp): as tabelas e as matrizes de resultados do artigo da temporada
  na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_phi import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "phi-1"
# o rótulo do seletor do ogol -> a temporada da RSSSF (pelas datas dos jogos: o "2026" vai de 30/08/2025 a 30/05/2026)
OGOL_ROTULO = {"2023": "2022/23", "2026": "2025/26"}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_phi.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def _local(local: str | None) -> tuple[str | None, str]:
    """O estádio e a cidade que a RSSSF põe na data ("Rizal Memorial Stadium, Manila City"; "Biñan Football Stadium,
    Biñan, Laguna") ou no jogo ("[at Panaad Park and Stadium, Bacolod City]"): (estádio, cidade)."""
    if not local:
        return None, ""
    partes = [x.strip() for x in local.split(",")]
    cidade = partes[1] if len(partes) > 1 else ""
    cidade = {"Manila City": "Manila", "Bacolod City": "Bacolod"}.get(cidade, cidade)
    return partes[0], cidade


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        estadio, cidade = _local(j.get("local"))
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                  autores=j.get("autores", ""), obs_fonte=j["obs"], secao=j["secao"], bloco=j["bloco"],
                  awd=j.get("awd", False), campo=j.get("campo"), prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"])),
                  estadio=estadio, cidade=cidade)
        if j.get("nota_data"):
            x["obs"].append(j["nota_data"])
        if j.get("presumido"):
            x["obs"].append(f"não jogado: a RSSSF presume o {j['gm']}-{j['gv']} (\"{j['obs']}\"; não houve tabela oficial "
                            "depois de agosto de 2019), e a tabela da RSSSF e a da Wikipédia contam assim")
        if re.search(r"(?i)\breplay\b", j["obs"]):
            ab = next((a for a in p.get("abandonados", []) if (_c(a["mandante"], tp), _c(a["visitante"], tp)) == (m, v)), None)
            x["obs"].append("jogo de novo" + (f": o de {ab['data']} foi abandonado (RSSSF: \"{ab['obs']}\")" if ab else ""))
        if re.search(r"(?i)suspended|hosted", j["obs"]):   # 2024/25: "[match suspended at 0-0 in 15' ...]"
            if re.search(r"(?i)suspended.*finished the same (night|day)", j["obs"]) and j["data"]:
                # D-259 (recado da revisão de 30/12/2026): um jogo só, a data do início e a nota padrão
                d = j["data"]
                x["obs"].append(f"suspenso em {d[8:]}/{d[5:7]}/{d[:4]} e completado em {d[8:]}/{d[5:7]}/{d[:4]}")
            x["obs"].append("RSSSF: " + j["obs"].strip("[] "))
        saida.append(x)
    return saida


def _blocos(tabelas: list[dict]) -> list[list[dict]]:
    """As tabelas em blocos: um bloco novo quando a posição volta para trás ou a seção muda."""
    brutas: list[list[dict]] = []
    for x in tabelas:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:   # o "-." fica na tabela de cima
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) <= ant or x["secao"] != brutas[-1][-1]["secao"]:
            brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str, p: dict | None = None) -> list[list[dict]]:
    p = p or ler_rsssf.pagina(tp)
    return [_com_clube(b, tp) for b in _blocos(p["tabelas"])]


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2018"; OGOL_ROTULO para as que o ogol rotula diferente)."""
    arq = DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return None
    eds = [e for e in json.loads(arq.read_text(encoding="utf-8")) if OGOL_ROTULO.get(e["rotulo"], e["rotulo"]) == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    """Os jogos com placar (todas as fases: "C" e "R1"... da liga, "SF" e "F" do mata-mata de 2017, "POff" e "POut" da
    segunda fase de 2025/26)."""
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], list[tuple[int, int]]]:
    return wiki.resultados(tp)
