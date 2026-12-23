"""Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, sem a ESPN, que não tem a liga do Gabão).

ogol (data/coleta/gab-1/ogol/<id>.json): rodada e data quando a RSSSF não traz, conferência de placar e data, código e
nome do clube no ogol (o nomes_fonte "ogol:" leva o agente 1 aos escudos). invertidos(): os jogos do ogol com o mando
trocado (mesma data, mesmos clubes e o placar ao contrário), que o casar não liga.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from clubes_gab import clube
from edicoes import PASTA_DADOS, Edicao


def _dia(s: str | None) -> int | None:
    try:
        return date.fromisoformat(s[:10]).toordinal() if s and s[:4] != "0000" else None
    except ValueError:
        return None


# ------------------------------------------------------------------------------------------------ ogol

_OGOL: dict[int, list[dict]] | None = None


def ogol_por_ano() -> dict[str, list[dict]]:
    """Jogos do ogol por temporada do pacote (edicoes.json: id, rótulo do ogol e temporada)."""
    global _OGOL
    if _OGOL is None:
        _OGOL = defaultdict(list)
        pasta = PASTA_DADOS / "ogol"
        if not (pasta / "edicoes.json").exists():
            return _OGOL
        for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
            f = pasta / f"{ed['id']}.json"
            if f.exists():
                for g in json.loads(f.read_text(encoding="utf-8")):
                    # (clube "999999": time desconhecido do ogol, com o nome partido; fica de fora)
                    if "999999" in (str(g["mandante_id"]), str(g["visitante_id"])):
                        continue
                    _OGOL[ed["temporada"]].append({**g, "edicao": ed["id"], "edicao_nome": ed["nome"]})
    return _OGOL


def casar(e: Edicao, jogos: list[dict], fonte: list[dict], nome_m: str, nome_v: str, id_m: str, id_v: str,
          dia_fonte, gols_fonte) -> tuple[dict[int, dict], dict[str, str]]:
    """Liga cada jogo da RSSSF (índice em `jogos`) a um jogo da fonte. Devolve (ligações, código da fonte -> clube)."""
    por_dia: dict[int, list[int]] = defaultdict(list)
    for k, j in enumerate(jogos):
        d = _dia(j["j"].data if j["j"] else None)
        if d:
            por_dia[d].append(k)
    ligado: dict[int, dict] = {}
    usado: set[int] = set()
    votos: dict[str, Counter] = defaultdict(Counter)
    resolve = lambda nome: clube(nome, e.ano_inicio) if nome else None
    # 1º passo: dia e placar
    for g in fonte:
        d = dia_fonte(g)
        gm, gv = gols_fonte(g)
        if d is None or gm is None:
            continue
        m, v = resolve(g[nome_m]), resolve(g[nome_v])
        cands = [k for dd in range(d - 2, d + 3) for k in por_dia.get(dd, []) if k not in usado
                 and (jogos[k]["j"].gm, jogos[k]["j"].gv) == (gm, gv)
                 and (m is None or jogos[k]["m"] == m) and (v is None or jogos[k]["v"] == v)]
        if m is None or v is None:
            cands = [k for k in cands if m == jogos[k]["m"] or v == jogos[k]["v"]] or (cands if len(cands) == 1 else [])
        if len(cands) == 1:
            k = cands[0]
            ligado[k] = g
            usado.add(k)
            votos[str(g[id_m])][jogos[k]["m"]] += 1
            votos[str(g[id_v])][jogos[k]["v"]] += 1
    codigo = {i: c.most_common(1)[0][0] for i, c in votos.items()}
    # 2º passo: mesmo par de clubes (o mesmo mando só se repete uma vez por temporada), até 30 dias (2016/17: o ogol
    # traz várias rodadas uma a três semanas depois da data da RSSSF)
    for g in fonte:
        if any(x is g for x in ligado.values()):
            continue
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        d = dia_fonte(g)
        if not m or not v:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and (d is None or _dia(j["j"].data) is None or abs(_dia(j["j"].data) - d) <= 30)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 3º passo: o outro clube com o mesmo nome e o mesmo código no ogol (OUTRO_NOME), pelo dia e pelo placar
    for g in fonte:
        if any(x is g for x in ligado.values()) or dia_fonte(g) is None:
            continue
        d, (gm, gv) = dia_fonte(g), gols_fonte(g)
        rm, rv = resolve(g[nome_m]), resolve(g[nome_v])
        om, ov = OUTRO_NOME.get((e.temporada, g[nome_m])), OUTRO_NOME.get((e.temporada, g[nome_v]))
        pares = {p for p in ((om, rv), (rm, ov), (om, ov)) if all(p)}   # (o dérbi "US Oyem x US Oyem": um de cada)
        if not pares:
            continue
        cands = [k for dd in range(d - 2, d + 3) for k in por_dia.get(dd, []) if k not in usado
                 and (jogos[k]["j"].gm, jogos[k]["j"].gv) == (gm, gv) and (jogos[k]["m"], jogos[k]["v"]) in pares]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    return ligado, codigo


# (temporada, nome no ogol) -> o outro clube: na 2025/26 o ogol junta o Oyem AC e o US Oyem num clube só ("US Oyem",
# código 54239, nos jogos dos dois); o jogo que não casa como US Oyem tenta o Oyem AC
OUTRO_NOME: dict[tuple[str, str], str] = {("2026", "US Oyem"): "Oyem AC"}


def ogol(e: Edicao, jogos: list[dict]) -> dict:
    # a edição certa do ogol pelo id (os rótulos do ogol não seguem o ano nas temporadas de ano civil)
    fonte = [g for gs in ogol_por_ano().values() for g in gs if g["edicao"] == e.ogol_id]
    if not fonte:
        return {"ligado": {}, "codigo": {}, "n": 0}
    ligado, codigo = casar(e, jogos, fonte, "mandante", "visitante", "mandante_id", "visitante_id",
                           lambda g: _dia(g["data"]), lambda g: (g["gols_mandante"], g["gols_visitante"]))
    # edição do ogol que corresponde a esta (a que tem mais jogos ligados)
    eds = Counter(g["edicao"] for g in ligado.values())
    ed = eds.most_common(1)[0][0] if eds else None
    return {"ligado": ligado, "codigo": codigo, "n": sum(1 for g in fonte if g["edicao"] == ed), "edicao": ed}


def invertidos(e: Edicao, jogos: list[dict], ligado: dict[int, dict]) -> list[tuple[int, dict]]:
    """Jogos do ogol não ligados que são um jogo da RSSSF com o mando trocado: mesmos clubes ao contrário, placar ao
    contrário e data a até 3 dias. [(índice do jogo da RSSSF, jogo do ogol)]."""
    fonte = [g for gs in ogol_por_ano().values() for g in gs if g["edicao"] == e.ogol_id]
    usados = {id(g) for g in ligado.values()}
    saida = []
    for g in fonte:
        if id(g) in usados or g["gols_mandante"] is None:
            continue
        m, v = clube(g["mandante"], e.ano_inicio), clube(g["visitante"], e.ano_inicio)
        d = _dia(g["data"])
        for k, j in enumerate(jogos):
            x = j["j"]
            if k in ligado or not x or (j["m"], j["v"]) != (v, m) or (x.gm, x.gv) != (g["gols_visitante"], g["gols_mandante"]):
                continue
            dr = _dia(x.data)
            if d is None or dr is None or abs(dr - d) <= 3:
                saida.append((k, g))
                break
    return saida
