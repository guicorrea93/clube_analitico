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
from collections import defaultdict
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


# D-259 (recado da revisão de 30/12/2026): o resto do jogo abandonado, jogado depois do minuto em que parou
# ("[remaining 83']", "[second half]", "[remaining injury time first half and second half]")
RESTO_DO_JOGO = re.compile(r"(?i)\[\s*(?:remaining\b(?![^\]]*\bor replay)|second half\s*\])")   # "[remaining time or replay]": não
# D-246: o cabeçalho de data com "?" ("[Nov 24?]")
DATA_INCERTA = re.compile(r"^\[\s*[A-Za-z]{3,9}\.?\s+\d{1,2}\s*\?\s*\]$")
_ABANDONADOS: dict = {}
_INCERTAS: dict = {}


def _br(d: str) -> str:
    return f"{d[8:]}/{d[5:7]}/{d[:4]}"


def abandonados(tp: str) -> dict[tuple[str, str], list[str]]:
    """D-259: os jogos abandonados da página ("Musfat B.  abd Umayya  [abandoned at 0-0 in 80']"), pelos nomes da
    página -> as datas (a do cabeçalho de data de cima)."""
    if tp not in _ABANDONADOS:
        saida, data = defaultdict(list), None
        for linha in ler_rsssf.texto(tp).split("\n"):
            ab = re.match(r"^\s*(\S.*?)\s+abd\s+(\S.*?)(?:\s{2,}|\s*\[|\s*$)", linha)
            if ab:
                saida[(ab.group(1).strip(), ab.group(2).strip())].append(data)
                continue
            if linha.strip().startswith("[") or not re.search(r"\d+\s*-\s*\d+|\b(awd|bye|n/p|ppd)\b",
                                                               re.sub(r"\[[^\]]*\]?", "", linha)):
                d = ler_rsssf._data(linha.strip(), tp)
                data = d or data
        _ABANDONADOS[tp] = saida
    return _ABANDONADOS[tp]


def incertas(tp: str) -> dict[tuple[str, str], str]:
    """D-246: os jogos logo abaixo de um cabeçalho de data com "?" ("[Nov 24?]"): (a linha do jogo, a data) -> "24/11?"."""
    if tp not in _INCERTAS:
        saida, atual = {}, None
        for linha in ler_rsssf.texto(tp).split("\n"):
            s = linha.strip()
            if DATA_INCERTA.match(s):
                d = ler_rsssf._data(s, tp)
                atual = (d, f"{d[8:]}/{d[5:7]}?") if d else None
                continue
            if not s or s.startswith("[") or not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+|\s-\s|\bdrw\b", s):
                atual = None
                continue
            if atual:
                saida[(s, atual[0])] = atual[1]
        _INCERTAS[tp] = saida
    return _INCERTAS[tp]


def marca_datas(x: dict, j: dict, tp: str) -> None:
    """D-259 e D-246 no jogo novo x (j: o da página): só marca; datas_finais aplica no fim, depois das conferências."""
    if RESTO_DO_JOGO.search(j.get("obs") or "") and j.get("data"):
        ini = max((d for d in abandonados(tp).get((j["mandante"], j["visitante"]), []) if d and d < j["data"]),
                  default=None)
        if ini:
            x["suspenso_em"] = ini
    inc = incertas(tp).get(((j.get("linha") or "").strip(), j.get("data")))
    if inc:
        x["incerta"] = inc


def datas_finais(jogos: list[dict]) -> None:
    """D-259: o jogo suspenso e completado depois fica com a data do início e a nota "suspenso em ... e completado em
    ..."; D-246: o dia com "?" da página fica, com a nota "data incerta (a página: 24/11?)", ou sem data quando daria a
    um clube dois jogos no mesmo dia. A data de antes fica só por dentro (data_ordem: a ordem e os ids não mudam)."""
    for j in jogos:
        if j.get("suspenso_em") and j["data"]:
            j["data_ordem"], j["data"] = j["data"], j["suspenso_em"]
            j["obs"].append(f"suspenso em {_br(j['data'])} e completado em {_br(j['data_ordem'])}")
    for j in jogos:
        if not (j.get("incerta") and j["data"]):
            continue
        nota = f"data incerta (a página: {j['incerta']})"
        dois = [c for c in (j["mandante"], j["visitante"]) if any(
            k is not j and k["data"] == j["data"] and c in (k["mandante"], k["visitante"]) for k in jogos)]
        if dois:
            j["data_ordem"], j["data"] = j.get("data_ordem") or j["data"], None
            nota += f"; fica sem data: o {' e o '.join(dois)} teria dois jogos nesse dia"
        j["obs"].append(nota)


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
        marca_datas(x, j, tp)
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
