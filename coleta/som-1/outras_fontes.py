"""Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py; sem a ESPN, que não tem a liga somali).

ogol (data/coleta/som-1/ogol/<id>.json): rodada e data quando a RSSSF não traz, conferência de placar e
data, código e nome do clube no ogol (o nomes_fonte "ogol:" leva o agente 1 aos escudos). A edição do ogol de cada
edição do pacote vem pelo id (edicoes.OGOL_ID).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from clubes_som import clube
from edicoes import PASTA_DADOS, Edicao


def _dia(s: str | None) -> int | None:
    try:
        return date.fromisoformat(s[:10]).toordinal() if s and s[:4] != "0000" else None
    except ValueError:
        return None


# ------------------------------------------------------------------------------------------------ ogol

_OGOL: dict[int, list[dict]] | None = None


def ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por id da edição do ogol."""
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
                    # (clube "999999", o time desconhecido do ogol: fica de fora)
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
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and (d is None or _dia(j["j"].data) is None or abs(_dia(j["j"].data) - d) <= 10)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    # 3º passo: mesmo par de clubes (mandante e visitante), em qualquer data, quando o par é único nos dois lados (turno e
    # returno: cada par ordenado joga uma vez); pega as datas de marcação do ogol ("2018-05-20" para 5 jogos de abril e
    # maio de 2018) e o placar diferente
    resto = [g for g in fonte if not any(x is g for x in ligado.values())]
    par = lambda g: (codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v]))
    pares_fonte = Counter(par(g) for g in resto)
    for g in resto:
        m, v = par(g)
        if not m or not v or pares_fonte[(m, v)] != 1:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    return ligado, codigo


# edições em que o ogol põe o ano errado nos jogos (o mesmo dia e mês da RSSSF): (anos a somar à data do ogol antes de
# casar, só nas datas antes desta). 2024/25: o ogol dá de dezembro de 2023 a abril de 2024 (antes da 2023/24, que foi
# de abril a agosto de 2024) e só a última rodada em maio de 2025
OGOL_ANO_A_MAIS: dict[str, tuple[int, str]] = {"2024/25": (1, "2024-09-01")}


def _mais_anos(d: str | None, n: int, antes: str) -> str | None:
    return f"{int(d[:4]) + n:04d}{d[4:]}" if d and d[:4] != "0000" and d < antes else d


def ogol(e: Edicao, jogos: list[dict]) -> dict:
    # a edição certa do ogol pelo id (os rótulos do ogol não seguem o ano nas temporadas de ano civil)
    fonte = [g for gs in ogol_por_ano().values() for g in gs if g["edicao"] == e.ogol_id]
    if (ajuste := OGOL_ANO_A_MAIS.get(e.temporada)):
        fonte = [{**g, "data": _mais_anos(g["data"], *ajuste), "data_ogol": g["data"]} for g in fonte]
    if not fonte:
        return {"ligado": {}, "codigo": {}, "n": 0}
    ligado, codigo = casar(e, jogos, fonte, "mandante", "visitante", "mandante_id", "visitante_id",
                           lambda g: _dia(g["data"]), lambda g: (g["gols_mandante"], g["gols_visitante"]))
    # edição do ogol que corresponde a esta (a que tem mais jogos ligados)
    eds = Counter(g["edicao"] for g in ligado.values())
    ed = eds.most_common(1)[0][0] if eds else None
    return {"ligado": ligado, "codigo": codigo, "n": sum(1 for g in fonte if g["edicao"] == ed), "edicao": ed}
