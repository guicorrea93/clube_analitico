"""Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em São Vicente e Granadinas a ESPN não cobre a liga; o
ogol (cache da coleta, data/cache/ogol-vin-1/) serve para os escudos e, na edição sem página da RSSSF (2014/15, D-144), é a
fonte dos jogos (jogos_ogol). As funções de casar ficam para quando houver outra fonte.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

from clubes_vin import clube
from edicoes import PASTA_DADOS, Edicao

# nome que a ESPN traz estragado (HON1-006): sem acento, como ela escreve os outros "Hernandez" de 2006
NOMES_ESPN = {"Yerbi Hern?ez": "Yerbi Hernandez"}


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
        lista = pasta / "edicoes.json"   # os EUA não usam o ogol
        for ed in json.loads(lista.read_text(encoding="utf-8")) if lista.exists() else []:
            f = pasta / f"{ed['id']}.json"
            if f.exists():
                for g in json.loads(f.read_text(encoding="utf-8")):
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
    return ligado, codigo


def ogol(e: Edicao, jogos: list[dict]) -> dict:
    fonte = [g for g in ogol_por_ano().get(e.ano_inicio, [])]
    if not fonte:
        return {"ligado": {}, "codigo": {}, "n": 0}
    ligado, codigo = casar(e, jogos, fonte, "mandante", "visitante", "mandante_id", "visitante_id",
                           lambda g: _dia(g["data"]), lambda g: (g["gols_mandante"], g["gols_visitante"]))
    # edição do ogol que corresponde a esta (a que tem mais jogos ligados)
    eds = Counter(g["edicao"] for g in ligado.values())
    ed = eds.most_common(1)[0][0] if eds else None
    return {"ligado": ligado, "codigo": codigo, "n": sum(1 for g in fonte if g["edicao"] == ed), "edicao": ed}


def jogos_ogol(id_ogol: int, ano: int, corte_fase_final: str, grupos: dict[str, set[str]]) -> list[dict]:
    """Jogos de uma edição do ogol (data/cache/ogol-vin-1/<id>.json) como EXTRAS da edição: até `corte_fase_final` a fase de
    zonas (grupo pelo conjunto de clubes de `grupos`), dali em diante a "Fase final". O ogol dá a rodada de cada fase ("R1" a
    "R7" nas duas) e a data da rodada (não a do jogo: VIN1-017), que entra com o aviso."""
    pasta = PASTA_DADOS.parent.parent / "cache" / "ogol-vin-1"
    saida = []
    nome = lambda n: clube(n[:-3] if n.endswith(" FC") else n, ano)  # noqa: E731   ("Prospect United FC")
    for g in sorted(json.loads((pasta / f"{id_ogol}.json").read_text(encoding="utf-8")), key=lambda g: (g["data"], int(g["id"]))):
        m, v = nome(g["mandante"]), nome(g["visitante"])
        assert m and v, (g["mandante"], g["visitante"])
        final = g["data"] >= corte_fase_final
        grupo = "" if final else next(k for k, cs in grupos.items() if m in cs)
        assert final or v in grupos[grupo], (m, v)
        saida.append({"mandante": m, "visitante": v, "gm": g["gols_mandante"], "gv": g["gols_visitante"],
                      "fase": "Fase final" if final else "", "grupo": grupo, "rodada": g["rodada"], "data": g["data"],
                      "fonte": "ogol", "fonte_id": f"ogol:{g['id']}", "nomes": (g["mandante"], g["visitante"]),
                      "obs": "data do ogol (a da rodada; pode não ser a do jogo)"})
    return saida


# ------------------------------------------------------------------------------------------------ ESPN

_ESPN: dict[int, list[dict]] = {}


def _local(g: dict) -> datetime:
    utc = datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00"))
    # horário de Honduras
    from zoneinfo import ZoneInfo
    return utc.astimezone(ZoneInfo("America/Tegucigalpa")).replace(tzinfo=None)


def espn(e: Edicao, jogos: list[dict]) -> dict:
    fonte = []
    for a in range(e.ano_inicio, e.ano_fim + 1):
        if a not in _ESPN:
            f = PASTA_DADOS / "espn" / f"hon1_{a}.json"
            _ESPN[a] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
        fonte += [g for g in _ESPN[a] if g["situacao"] in ("STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_AET", "STATUS_FINAL_PEN")]
    if not fonte:
        return {"ligado": {}, "codigo": {}}
    num = lambda x: int(x) if x not in (None, "") else None
    ligado, codigo = casar(e, jogos, fonte, "mandante", "visitante", "mandante_id", "visitante_id",
                           lambda g: _local(g).date().toordinal(), lambda g: (num(g["gols_mandante"]), num(g["gols_visitante"])))
    return {"ligado": ligado, "codigo": codigo}


def lances_espn(g: dict) -> tuple[list[dict], list[dict]]:
    """Gols e cartões da ESPN: ([{lado, jogador, minuto, acrescimo, tipo}], [{lado, jogador, minuto, acrescimo, cor}])."""
    gols, cartoes = [], []
    for l in g["lances"]:
        mi, ac = None, None
        if l.get("minuto"):
            s = l["minuto"].replace("'", "")
            p = s.split("+")
            mi = int(p[0]) if p[0].isdigit() else None
            ac = int(p[1]) if len(p) > 1 and p[1].isdigit() else None
        jog = (l["jogadores"] or [None])[0]
        jog = NOMES_ESPN.get(jog, jog)
        if l["gol"]:
            # gol contra: a ESPN marca o time que ganhou o gol
            gols.append({"lado": l["lado"], "jogador": jog, "minuto": mi, "acrescimo": ac,
                         "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"})
        elif l["amarelo"] or l["vermelho"]:
            cartoes.append({"lado": l["lado"], "jogador": jog, "minuto": mi, "acrescimo": ac, "cor": "vermelho" if l["vermelho"] else "amarelo"})
    return gols, cartoes
