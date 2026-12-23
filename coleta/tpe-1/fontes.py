"""Jogos e tabelas de cada fonte da liga de Taipé Chinesa, já com o nome de exibição dos clubes (clubes_tpe.py). A
temporada é a da lista de campeões ("1983", "2000/01", "2015/16", "2017" para a 2016/17 da RSSSF, "2025/26").

- rsssf_jogos(tp): jogos do trecho da liga na página da RSSSF (ler_rsssf.TRECHO; as copas, a repescagem, a 2ª divisão, o
  classificatório e a Intercity de 2007 e 2008 ficam fora). O abandonado ("abd") fica de fora; o jogo de novo ("[replay]",
  2025/26) ou o resto do jogo ("[remaining injury time ...]", 2020) entra com a nota;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página);
- participantes(tp): os quatro primeiros e os outros participantes (1983, 1986 a 1993, 1995, 1996);
- ogol(tp): jogos do calendário do ogol (a edição pelas datas dos jogos, edicao_ogol; só os com placar);
- wiki_tabela(tp), wiki_resultados(tp), wiki_caixas(tp): a tabela, a matriz de resultados e as caixas de jogo do artigo
  da temporada na Wikipédia (wiki.py).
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
from clubes_tpe import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tpe-1"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_tpe.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "cidade": "", "publico": None,
         "fonte": fonte, "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    """Com p (um trecho já lido, parte2.py), os jogos dele."""
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        nota = j["obs"].strip()
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                  obs_fonte=nota, secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                  estadio=j.get("estadio"), cidade=j.get("cidade") or "", nome_m=j["mandante"], nome_v=j["visitante"],
                  prorrogacao=bool(re.search(r"(?i)\baet\b", nota)))
        if nota and not x["awd"] and not re.fullmatch(r"(?i)\[aet\]", nota):
            x["obs"].append(f"RSSSF: \"{nota.strip('[]')}\"")
        if re.match(r"(?i)^intermediate round", j["secao"]):
            x["obs"].append(f"RSSSF: \"{j['secao']}\" (no lugar da 4ª rodada)")
        saida.append(x)
    return saida


def _blocos(tp: str, p: dict | None = None) -> list[list[dict]]:
    brutas = []
    for x in (p or ler_rsssf.pagina(tp))["tabelas"]:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) <= ant and not x.get("empatado") or x["secao"] != brutas[-1][-1]["secao"]:
            brutas.append([])
        brutas[-1].append(x)
    return brutas


def com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str, p: dict | None = None) -> list[list[dict]]:
    """A tabela final: a de mais jogos (no empate, a primeira)."""
    brutas = _blocos(tp, p)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [com_clube(melhor, tp)] if melhor else []


def participantes(tp: str) -> list[dict]:
    """[{"pos": 1 a 4 ou None, "nome", "clube", "rebaixado"}] na ordem da página."""
    return [{"pos": pos, "nome": n, "clube": _c(n, tp), "rebaixado": bool(re.search(r"(?i)relegated", nota)),
             "nota": nota} for pos, n, nota in ler_rsssf.participantes(tp)]


def _janela(tp: str) -> tuple[str, str]:
    ini, fim = ler_rsssf.anos(tp)
    return (f"{ini}-07-01", f"{fim}-06-30") if ini != fim else (f"{ini}-01-01", f"{ini}-12-31")


def edicao_ogol(tp: str) -> int | None:
    """A edição do ogol da temporada, pelas datas dos jogos (o rótulo do seletor erra nas antigas: o "2010" tem os jogos
    de 2009): a que tem ao menos 90% dos jogos na janela da temporada."""
    a, b = _janela(tp)
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        arq = DADOS / "ogol" / f"{e['id']}.json"
        if not e["jogos"] or not arq.exists():
            continue
        datas = [j["data"] for j in json.loads(arq.read_text(encoding="utf-8")) if j["data"]]
        if datas and sum(a <= d <= b for d in datas) >= 0.9 * len(datas):
            return e["id"]
    return None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return [x for x in wiki.tabela(tp) if x["jogos"]]   # 2022: o CPC, que desistiu antes, com 0 jogos


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


def wiki_resultados_todos(tp: str) -> list[tuple[str, str, int, int]]:
    return wiki.resultados_todos(tp)


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)
