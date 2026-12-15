"""Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026).

ESPN (data/coleta/can-1/espn/can1_<ano>.json, 2010 em diante): hora (de Toronto), estádio,
cidade, público, gols com minuto e cartões.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

from clubes_can import clube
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


# ------------------------------------------------------------------------------------------------ Wikipédia (clubes)

_MESES = {m: k for k, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                       "October", "November", "December"], 1)}
_MESES.update({m[:3]: k for m, k in list(_MESES.items())})
_MESES["Sept"] = 9


def datas_clubes_wiki(ano: int) -> dict[tuple[str, str, int, int], list[tuple[date, str]]]:
    """Jogos das páginas de temporada dos clubes na Wikipédia en (data/coleta/can-1/wiki/clube_<ano>_*.wikitext; data local,
    CAN1-007): (mandante, visitante, gols do mandante, gols do visitante) -> [(data, página)]."""
    import re
    out: dict[tuple[str, str, int, int], list[tuple[date, str]]] = defaultdict(list)
    for f in sorted((PASTA_DADOS / "wiki").glob(f"clube_{ano}_*.wikitext")):
        for b in f.read_text(encoding="utf-8").split("{{football box")[1:]:
            dl, sc = re.search(r"\|\s*date\s*=\s*(.*)", b), re.search(r"\|\s*score\s*=\s*(\d+)\s*[–-]\s*(\d+)", b)
            t1, t2 = re.search(r"\|\s*team1\s*=\s*(.*)", b), re.search(r"\|\s*team2\s*=\s*(.*)", b)
            if not (dl and t1 and t2):
                continue
            m1 = re.search(r"\b([A-Z][a-z]+)\.? (\d{1,2})\b", dl.group(1))   # "May 1" ou "4 April" / "2 Aug."
            m2 = re.search(r"\b(\d{1,2}) ([A-Z][a-z]+)", dl.group(1))
            md = ((_MESES[m1.group(1)], int(m1.group(2))) if m1 and m1.group(1) in _MESES else
                  (_MESES[m2.group(2)], int(m2.group(1))) if m2 and m2.group(2) in _MESES else None)
            nm = [re.sub(r"\[\[([^|\]]*\|)?([^\]]*)\]\]", r"\2", t.group(1)).strip() for t in (t1, t2)]
            cm, cv = clube(nm[0], ano), clube(nm[1], ano)
            if md and cm and cv:
                # jogo sem placar na página (ainda não preenchido): entra sem os gols, só para conferir a data
                out[(cm, cv, int(sc.group(1)), int(sc.group(2))) if sc else (cm, cv, None, None)].append((date(ano, *md), f.stem))
    return out


def data_clubes_wiki(ano: int, m: str, v: str, gm, gv, data: str | None) -> tuple[str | None, str]:
    """Data do jogo pelas páginas dos clubes, quando ela difere da do ogol e as páginas concordam (até 3 dias de distância,
    mesmo placar ou a página sem placar): (data nova ou None, nota)."""
    if not data or gm is None:
        return None, ""
    d0 = date.fromisoformat(data)
    w = _WIKI.setdefault(ano, datas_clubes_wiki(ano))
    cands = [x for x in w.get((m, v, gm, gv), []) + w.get((m, v, None, None), []) if abs((x[0] - d0).days) <= 3]
    ds = {x[0] for x in cands}
    if not ds or ds == {d0}:
        return None, ""
    if len(ds) > 1:
        return None, (f"data do ogol; as páginas dos clubes na Wikipédia en divergem ("
                      f"{', '.join(f'{p}: {d.isoformat()}' for d, p in sorted(cands))}; CAN1-007)")
    return ds.pop().isoformat(), f"data local das páginas dos clubes na Wikipédia en (o ogol dá {data}; CAN1-007)"


_WIKI: dict[int, dict] = {}


# ------------------------------------------------------------------------------------------------ ESPN

_ESPN: dict[int, list[dict]] = {}


def _local(g: dict) -> datetime:
    utc = datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00"))
    # horário de Toronto
    from zoneinfo import ZoneInfo
    return utc.astimezone(ZoneInfo("America/Toronto")).replace(tzinfo=None)


def espn(e: Edicao, jogos: list[dict]) -> dict:
    fonte = []
    for a in range(e.ano_inicio, e.ano_fim + 1):
        if a not in _ESPN:
            f = PASTA_DADOS / "espn" / f"can1_{a}.json"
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
        if l["gol"]:
            # gol contra: a ESPN marca o time que ganhou o gol
            gols.append({"lado": l["lado"], "jogador": jog, "minuto": mi, "acrescimo": ac,
                         "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"})
        elif l["amarelo"] or l["vermelho"]:
            cartoes.append({"lado": l["lado"], "jogador": jog, "minuto": mi, "acrescimo": ac, "cor": "vermelho" if l["vermelho"] else "amarelo"})
    return gols, cartoes
