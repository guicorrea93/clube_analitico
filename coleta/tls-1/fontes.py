"""Jogos e tabelas de cada fonte da Primeira Divisão de Timor-Leste, já com o nome de exibição dos clubes
(clubes_tls.py). A temporada é a do pacote ("2016" é a "2015/16" da RSSSF).

- rsssf_jogos(tp, p): os jogos do trecho da Primeira Divisaun na página da RSSSF (ler_rsssf.py; a Faze Apuramentu,
  a Segunda Divisaun e as copas ficam fora). O abandonado fica de fora e o resto do jogo, jogado noutro dia
  ("[remaining 22']", 2019; "[second half]", 2026), entra com o placar final, a data do início e as notas "suspenso em ...
  e completado em ..." (D-259) e explicacoes.COMPLETADO;
- rsssf_tabelas(tp, p): as tabelas do trecho, em blocos (a última é a final);
- ogol(tp): jogos do calendário do ogol, com placar (o rótulo do seletor é a temporada);
- wiki_tabela(tp), wiki_tabelas(tp), wiki_resultados(tp): a tabela e a matriz de resultados da 1ª divisão no artigo da
  temporada na Wikipédia (wiki.py).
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
from clubes_tls import clube  # noqa: E402
from explicacoes import COMPLETADO, OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tls-1"
OGOL_ROTULO: dict[str, str] = {}
# as temporadas com todos os jogos no mesmo estádio (RSSSF: "NB: all matches played in Dili (Municipal Stadium)",
# 2015/16; "NB: all matches at Estadio Municipal, Dili", 2021)
ESTADIO = {"2016": ("Estádio Municipal de Dili", "Dili"), "2021": ("Estádio Municipal de Dili", "Dili")}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_tls.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    estadio, cidade = ESTADIO.get(tp, (None, ""))
    saida = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                  autores=j.get("autores", ""), obs_fonte=j["obs"], secao=j["secao"], bloco=j["bloco"],
                  awd=j.get("awd", False), campo=j.get("campo"), estadio=estadio, cidade=cidade)
        if re.search(r"(?i)remaining \d+'|second half", j["obs"]):
            nota = COMPLETADO.get((tp, m, v))
            if nota is None:
                raise SystemExit(f"jogo completado sem nota em explicacoes.COMPLETADO: {tp} {m} x {v}")
            # D-259 (regra comum, 30/12/2026): um jogo só, com o placar final e a data do início (a do abandono); a do
            # fim fica só por dentro (data_ordem: a ordem dos jogos e os ids não mudam)
            ini = [a["data"] for a in p["abandonados"] if (_c(a["mandante"], tp), _c(a["visitante"], tp)) == (m, v)
                   and a["data"] and j["data"] and a["data"] < j["data"]]
            assert len(ini) == 1, (tp, m, v, ini)
            x["data_ordem"], x["data"] = j["data"], ini[0]
            x["obs"].append(f"suspenso em {ini[0][8:]}/{ini[0][5:7]}/{ini[0][:4]} e completado em "
                            f"{j['data'][8:]}/{j['data'][5:7]}/{j['data'][:4]}")
            x["obs"].append(nota)
        saida.append(x)
    return saida


def _blocos(tabelas: list[dict]) -> list[list[dict]]:
    """As tabelas em blocos: um bloco novo quando a posição volta para trás ou a seção muda."""
    brutas: list[list[dict]] = []
    for x in tabelas:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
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
    """O id da edição do ogol da temporada, pelo rótulo do seletor."""
    arq = DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return None
    eds = [e for e in json.loads(arq.read_text(encoding="utf-8")) if OGOL_ROTULO.get(e["rotulo"], e["rotulo"]) == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    """Os jogos com placar."""
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], list[tuple[int, int]]]:
    return wiki.resultados(tp)
