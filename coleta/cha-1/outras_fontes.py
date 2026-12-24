"""Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, com o 3º passo da les-1 e os mandos
trocados da cpv-1; a ESPN não tem a liga do Chade).

ogol (data/coleta/cha-1/ogol/<id>.json): rodada e data quando a RSSSF não traz, conferência de placar e data, código e
nome do clube no ogol (o nomes_fonte "ogol:" leva o agente 1 aos escudos).

O ogol às vezes troca o mandante e o visitante de um jogo (mesma data, placar espelhado: a final de 2020). Esses jogos
saem antes do casamento e voltam à parte, em "invertidos", para o relatório. O 3º passo (mesmo par e mesmo placar, a
qualquer distância) liga os jogos de 2019, que o ogol tem com o mês errado (outubro no lugar de junho).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date

from clubes_cha import clube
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
                    # (jogo com o clube "999999", time desconhecido do ogol: fica de fora; nenhum no Chade)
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
    # 3º passo: mesmo par de clubes e mesmo placar, o único que sobra, a qualquer distância (o ogol tem os jogos de 2019
    # em outubro, com o mesmo dia de junho da RSSSF); a data diferente vai para o relatório
    for g in fonte:
        if any(x is g for x in ligado.values()):
            continue
        m, v = codigo.get(str(g[id_m])) or resolve(g[nome_m]), codigo.get(str(g[id_v])) or resolve(g[nome_v])
        gm, gv = gols_fonte(g)
        if not m or not v or gm is None:
            continue
        cands = [k for k, j in enumerate(jogos) if k not in usado and j["m"] == m and j["v"] == v and j["j"]
                 and (j["j"].gm, j["j"].gv) == (gm, gv)]
        if len(cands) == 1:
            ligado[cands[0]] = g
            usado.add(cands[0])
    return ligado, codigo


def ogol(e: Edicao, jogos: list[dict]) -> dict:
    # a edição certa do ogol pelo id (o ogol rotula pelo ano do fim)
    fonte = [g for gs in ogol_por_ano().values() for g in gs if g["edicao"] == e.ogol_id]
    if not fonte:
        return {"ligado": {}, "codigo": {}, "n": 0, "invertidos": []}
    # jogo do ogol com o mando trocado: o par de clubes ao contrário, o placar espelhado e a data a até 2 dias de um jogo
    # da RSSSF, sem jogo da RSSSF no mesmo sentido nesses dias
    resolve = lambda nome: clube(nome, e.ano_inicio) if nome else None
    invertidos = []
    for g in fonte:
        d, m, v = _dia(g["data"]), resolve(g["mandante"]), resolve(g["visitante"])
        if d is None or g["gols_mandante"] is None or not m or not v:
            continue
        perto = [j for j in jogos if j["j"] and _dia(j["j"].data) is not None and abs(_dia(j["j"].data) - d) <= 2]
        direto = any(j["m"] == m and j["v"] == v for j in perto)
        inv = next((j for j in perto if j["m"] == v and j["v"] == m and (j["j"].gm, j["j"].gv) ==
                    (g["gols_visitante"], g["gols_mandante"])), None)
        if inv is not None and not direto:
            invertidos.append((inv, g))
    fonte = [g for g in fonte if not any(g is x for _, x in invertidos)]
    total = len(fonte) + len(invertidos)
    ligado, codigo = casar(e, jogos, fonte, "mandante", "visitante", "mandante_id", "visitante_id",
                           lambda g: _dia(g["data"]), lambda g: (g["gols_mandante"], g["gols_visitante"]))
    # edição do ogol que corresponde a esta (a que tem mais jogos ligados)
    eds = Counter(g["edicao"] for g in ligado.values())
    ed = eds.most_common(1)[0][0] if eds else (e.ogol_id if invertidos else None)
    return {"ligado": ligado, "codigo": codigo, "n": total, "edicao": ed, "invertidos": invertidos}
