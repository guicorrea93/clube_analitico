"""Casa os jogos da RSSSF do campeonato da Libéria com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN).

ogol (data/coleta/lbr-1/ogol/<id>.json): rodada e data quando a RSSSF não traz, conferência de placar e
data, código e nome do clube no ogol (o nomes_fonte "ogol:" leva o agente 1 aos escudos).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from clubes_lbr import clube
from edicoes import PASTA_DADOS, Edicao


def _dia(s: str | None) -> int | None:
    try:
        return date.fromisoformat(s[:10]).toordinal() if s and s[:4] != "0000" else None
    except ValueError:
        return None


# ------------------------------------------------------------------------------------------------ ogol

_OGOL: dict[int, list[dict]] | None = None


def ogol_por_ano() -> dict[int, list[dict]]:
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
                    # clube "999999" (time desconhecido do ogol, com o nome partido): o jogo fica de fora
                    if "999999" in (str(g["mandante_id"]), str(g["visitante_id"])):
                        continue
                    _OGOL[ed["ano_inicio"]].append({**g, "edicao": ed["id"], "edicao_nome": ed["nome"]})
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
    # 2º passo: mesmo par de clubes, até 10 dias
    for g in fonte:
        if any(x is g for x in ligado.values()):
            continue
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        d = dia_fonte(g)
        if not m or not v:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and (d is None or _dia(j["j"].data) is None or abs(_dia(j["j"].data) - d) <= 10)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 3º passo (na Libéria o ogol tem datas de outra rodada em 2013/14 e 2016/17, até 3 semanas de diferença): mesmo par
    # de clubes, na mesma ordem, e o mesmo placar (ou a RSSSF sem placar), quando só há um jogo assim de cada lado
    livres = lambda: [g for g in fonte if not any(x is g for x in ligado.values())]
    for g in livres():
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        gm, gv = gols_fonte(g)
        if not m or not v:
            continue
        mesmos = [x for x in livres() if (codigo.get(str(x[id_m])) or resolve(x[nome_m])) == m and
                  (codigo.get(str(x[id_v])) or resolve(x[nome_v])) == v]
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]]
        if len(mesmos) == 1 and len(cands) == 1 and (jogos[cands[0]]["j"].gm is None or
                                                       (jogos[cands[0]]["j"].gm, jogos[cands[0]]["j"].gv) == (gm, gv)):
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 4º passo: o ogol troca o mandante e o visitante (mesmo dia, até 3 dias, e o placar trocado): liga, com a marca
    # "invertido" (o relatório conta os casos; fica o mando da RSSSF)
    for g in livres():
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        gm, gv = gols_fonte(g)
        d = dia_fonte(g)
        if not m or not v or d is None:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == v and j["v"] == m and j["j"]
                 and _dia(j["j"].data) is not None and abs(_dia(j["j"].data) - d) <= 3
                 and (j["j"].gm, j["j"].gv) == (gv, gm)]
        if len(cands) == 1:
            ligado[cands[0]] = {**g, "invertido": True}
            usado.add(cands[0])
    return ligado, codigo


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
    return {"ligado": ligado, "codigo": codigo, "n": sum(1 for g in fonte if g["edicao"] == ed), "edicao": ed,
            "invertidos": [k for k, g in ligado.items() if g.get("invertido")]}
