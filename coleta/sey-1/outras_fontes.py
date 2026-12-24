"""Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, que veio da chi-1).

ogol (data/coleta/sey-1/ogol/<id>.json, "Liga Seicheles"): rodada e data quando a RSSSF não traz, conferência de placar
e data, código e nome do clube no ogol (o nomes_fonte "ogol:" leva o agente 1 aos escudos). Cada edição do pacote
aponta para a sua edição do ogol pelo id (Edicao.ogol_id: os rótulos do ogol até 2018 são o ano anterior e o ano).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from clubes_sey import clube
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
                    # (clube "999999": time desconhecido do ogol, fica de fora; não aparece em Seicheles)
                    if "999999" in (str(g["mandante_id"]), str(g["visitante_id"])):
                        continue
                    _OGOL[ed["id"]].append({**g, "edicao": ed["id"], "edicao_nome": ed["nome"]})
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
        # (o jogo que não valeu, "n/p", anulado ou abandonado e repetido, não é candidato: em 2011 o The Lions x Northern
        # Dynamo de 31/10, dado 2-0 e mandado repetir, tirava o par do jogo de 08/11)
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and j["esp"] not in _NAO_VALEU
                 and (d is None or _dia(j["j"].data) is None or abs(_dia(j["j"].data) - d) <= 10)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 3º passo (Seicheles): mesmo par de clubes, com o mesmo mando e o mesmo placar, sem limite de data (o ogol dá a data
    # da rodada marcada, às vezes semanas antes do jogo: 2010, 2017, 2018 e 2019/20); só com candidato único
    for g in fonte:
        if any(x is g for x in ligado.values()):
            continue
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        gm, gv = gols_fonte(g)
        if not m or not v or gm is None:
            continue
        # (o placar que vale: no jogo decidido fora de campo, o dado, que é o que o ogol mostra)
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and j["esp"] not in _NAO_VALEU and (j["gm"], j["gv"]) == (gm, gv)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 4º passo (Seicheles): o mesmo jogo com o mando trocado (mesmo dia, até 3 dias, e o placar trocado; 2012 e 2013): liga e
    # marca (INVERTIDO); fica o mando da RSSSF
    for g in fonte:
        if any(x is g for x in ligado.values()):
            continue
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        gm, gv = gols_fonte(g)
        d = dia_fonte(g)
        if not m or not v or gm is None or d is None:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == v and j["v"] == m and j["j"]
                 and (j["j"].gm, j["j"].gv) == (gv, gm) and _dia(j["j"].data) is not None and abs(_dia(j["j"].data) - d) <= 3]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
            INVERTIDO.add(id(g))
    return ligado, codigo


# jogos do ogol ligados com o mando trocado (id do dicionário do jogo)
INVERTIDO: set[int] = set()
# resultados especiais de jogo que não valeu
_NAO_VALEU = ("n/p", "anulado", "abd")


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
            "invertido": {k for k, g in ligado.items() if id(g) in INVERTIDO}}
