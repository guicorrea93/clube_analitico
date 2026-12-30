"""Jogos e tabelas de cada fonte da 1ª divisão da Índia, já com o nome de exibição dos clubes (clubes_ind.py), fase a
fase (edicoes.EDICOES). Cópia adaptada do coleta/idn-1/fontes.py.

- rsssf_fase(tp, fase): as tabelas e os jogos do trecho da fase na página da RSSSF (a âncora da fase, cortada pelos
  cabeçalhos ini e fim). Nas fases de grupos, o grupo de cada tabela sai do cabeçalho de cima ("Group A:") e o de cada
  jogo, do cabeçalho ("Group A [Dec 17,18,19]") ou da tabela que tem os dois clubes (1998/99);
- ogol(tp): os jogos do calendário do ogol (data/coleta/ind-1/ogol/<id>.json), sem os sem placar; na ISL de 2025/26 só
  os de antes de julho de 2026 (a edição do ogol traz os de 2026/27 misturados);
- wiki_tabelas(tp), wiki_resultados(tp): as tabelas e a matriz de resultados do artigo da temporada (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_ind import clube  # noqa: E402
from edicoes import POR_TP, anos  # noqa: E402
from explicacoes import DIA_OUTRA_FONTE, OGOL_CORRIGE  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "ind-1"
# Hora: o ogol dá a de Brasília; vai no fuso da Índia (hora_local, +8h30). Conferida em 24/12/2026 com as caixas de
# jogo dos artigos das temporadas 2025/26 dos clubes na Wikipédia (data/cache/wiki-ind-1/, hora IST): dos 40 jogos
# casados, 39 dão a mesma hora (0 lidos como hora local); o outro é Kerala Blasters x Chennaiyin (07/03/2026: ogol
# 19:30, Wikipédia 17:00). Ex.: Mohun Bagan x Kerala Blasters, 14/02/2026, ogol 08:30, Wikipédia 17:00. Só a ISL de
# 2025/26 tem hora no ogol; fica 17:00 ou 19:30.
FUSO = "Asia/Kolkata"
GRUPO = re.compile(r"(?i)^group ([A-Z])\b")


def _c(nome: str, tp: str, ogol_id: str | None = None) -> str:
    c = clube(nome, tp, ogol_id)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_ind.REGRAS)")
    return c


_MES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def entre(dias: str) -> str:
    """Nota D-228 dos dias da rodada da RSSSF ("Dec 17,18,19", "Dec 31, Jan 3"): "data entre 17 e 19/12 (a página dá só
    o intervalo)"; "31/12 e 03/01" quando o mês muda."""
    ps = re.findall(r"(?i)(?:([a-z]{3})[a-z]*\.?\s+)?(\d{1,2})", dias)
    m1 = _MES[ps[0][0].lower()]
    m2 = next((_MES[a.lower()] for a, _ in reversed(ps) if a), m1)
    d1, d2 = int(ps[0][1]), int(ps[-1][1])
    txt = f"{d1} e {d2}/{m2:02d}" if m1 == m2 else f"{d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"
    return f"data entre {txt} (a página dá só o intervalo)"


def novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "cidade": "", "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "nota": "", "gols": [], "obs": [], "awd": False, "campo": None,
         "derrota_dupla": False, "gols_texto": ""}
    j.update(extra)
    return j


@lru_cache(maxsize=None)
def _itens(arq: str, ancora: str, tp: str) -> tuple:
    return tuple(ler_rsssf.itens(arq, ancora, tp))


def _trecho(tp: str, f: dict) -> list[dict]:
    e = POR_TP[tp]
    it = list(_itens(e["arq"], f["ancora"], tp))
    ini = 0
    if f.get("ini"):
        k = next((k for k, x in enumerate(it) if x["tipo"] == "cab" and re.search(f["ini"], x["texto"])), None)
        if k is None:
            raise SystemExit(f"{tp}: cabeçalho {f['ini']!r} não achado na âncora {f['ancora']}")
        ini = k
    fim = len(it)
    if f.get("fim"):
        k = next((k for k in range(ini + 1, len(it)) if it[k]["tipo"] == "cab" and re.search(f["fim"], it[k]["texto"])),
                 None)
        if k is not None:
            fim = k
    return it[ini:fim]


def _placar_nota(nota: str) -> dict:
    """"aet, 2-4 pen" -> prorrogação e pênaltis (na ordem mandante-visitante)."""
    d = {"prorrogacao": bool(re.search(r"(?i)\baet\b|a\.e\.t", nota))}
    p = re.search(r"(\d+)-(\d+)\s*(?:on\s*)?pen", nota)
    if p:
        d.update(pm=int(p.group(1)), pv=int(p.group(2)), prorrogacao=True)
    return d


def rsssf_fase(tp: str, f: dict) -> dict:
    """{"tabelas": {grupo: [linhas com clube]}, "jogos": [jogos]} do trecho da fase."""
    e = POR_TP[tp]
    it = _trecho(tp, f)
    fid = e["arq"][:-5]
    tabelas: dict[str, list[dict]] = {}
    grupo_cab = f.get("grupo", "")
    jogos = []
    for x in it:
        if x["tipo"] == "cab":
            g = GRUPO.match(x["texto"])
            if g and f["tipo"] == "grupos" and not f.get("grupo"):
                grupo_cab = f"Grupo {g.group(1)}"
            continue
        if x["tipo"] == "tabela":
            linhas = [dict(y, clube=_c(y["nome"], tp)) for y in x["linhas"]]
            clubes = [y["clube"] for y in linhas]
            assert len(set(clubes)) == len(clubes), (tp, clubes)
            g = grupo_cab if f["tipo"] == "grupos" else ""
            # a de mais jogos (a final); no empate, a última (a página repete a tabela depois dos jogos)
            if g not in tabelas or sum(y["jogos"] for y in linhas) >= sum(y["jogos"] for y in tabelas[g]):
                tabelas[g] = linhas
            continue
        m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
        j = novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["nome"], nota=x["nota"], cidade=x["local"],
                 nome_m=x["mandante"], nome_v=x["visitante"],
                 autores=x["autores"], rodada=x["rodada"] if f["tipo"] != "mata_mata" else None,
                 grupo=grupo_cab if f["tipo"] == "grupos" else "")
        j.update(_placar_nota(x["nota"]))
        if x["dias"]:   # D-228: sem data, com o intervalo na nota; D-245: o dia de outra fonte, quando há
            nota_ = entre(x["dias"])
            dia = DIA_OUTRA_FONTE.get((tp, m, v, x["gm"], x["gv"]))
            if dia:
                j["data"], j["data_ordem"] = dia[0], None   # a ordem dos jogos (os ids) fica a de antes
                nota_ = nota_[:-1] + f"; dia da {dia[1]})"
            j["obs"].append(nota_)
        if x["especial"] == "awd":
            d = re.search(r"awarded (\d+)\s*-\s*(\d+)(?: to ([^;\]]+))?", x["nota"])
            if not d:
                raise SystemExit(f"{tp}: jogo dado sem placar: {x}")
            a, b = int(d.group(1)), int(d.group(2))
            ganhou = d.group(3) and _c(d.group(3).strip(), tp)
            if ganhou == v and a > b:   # "awarded 3-0 to <visitante>": o placar fica do lado do visitante
                a, b = b, a
            j.update(gm=a, gv=b, awd=True)
        elif x["especial"]:
            j["especial"] = x["especial"]
        dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", x["nota"]) if not x["especial"] else None
        if dado and (int(dado.group(1)), int(dado.group(2))) != (j["gm"], j["gv"]):
            j.update(campo=(j["gm"], j["gv"]), gm=int(dado.group(1)), gv=int(dado.group(2)), awd=True)
        jogos.append(j)
    # o grupo pela tabela que tem os dois clubes (1998/99: as rodadas misturam os grupos)
    if f["tipo"] == "grupos" and not f.get("grupo"):
        de = {y["clube"]: g for g, ls in tabelas.items() for y in ls}
        for j in jogos:
            if de.get(j["mandante"]) and de.get(j["mandante"]) == de.get(j["visitante"]):
                j["grupo"] = de[j["mandante"]]
    return {"tabelas": tabelas, "jogos": jogos}


def ogol(tp: str) -> list[dict]:
    e = POR_TP[tp]
    arq = DADOS / "ogol" / f"{e['ogol']}.json"
    if not e["ogol"] or not arq.exists():
        return []
    ini, fim = anos(tp)
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        if o.get("gols_mandante") is None:
            continue
        if tp == "2025/26" and o["data"] >= "2026-07-01":   # os jogos de 2026/27 na mesma edição do ogol
            continue
        m = OGOL_CORRIGE.get((tp, o["mandante"]), {}).get("clube") or _c(o["mandante"], tp, o.get("mandante_id"))
        v = OGOL_CORRIGE.get((tp, o["visitante"]), {}).get("clube") or _c(o["visitante"], tp, o.get("visitante_id"))
        saida.append(novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                          hora=hora_local(o["data"], o.get("hora"), FUSO), rodada=o.get("rodada"),
                          fase_ogol=o.get("fase") or "",
                          nome_m=o["mandante"], nome_v=o["visitante"],
                          resultado=o.get("resultado") or ""))
    return saida


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
