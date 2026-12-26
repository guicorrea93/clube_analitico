"""Jogos e tabelas de cada fonte da liga australiana, já com o nome de exibição dos clubes (clubes_aus.py). A temporada
é a escrita ("1977", "1989/90").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, as ligas estaduais e a W-League
  ficam fora; ler_rsssf.py), com a fase: "Liga" na fase regular; na fase final (FASE_FINAL), "Eliminatória",
  "Semifinal de classificação", "Semifinal menor", "Semifinal maior", "Semifinais", "Preliminar da Grand Final",
  "Decisão da conferência" (1984 e 1985) e "Final" (a Grand Final); "Grupo do título" (2002/03, o grupo dos 6 primeiros). Os
  abandonados sem placar dado e os anulados ficam de fora;
- rsssf_tabelas(tp): a tabela da fase regular (a final de mais jogos da página; em 1984, 1985 e 1986 as duas
  conferências), com as notas entre colchetes tiradas da observação; 1986, 1989/90 e 1990/91 das tabelas finais
  (aushist.html);
- ogol(tp): jogos do calendário do ogol (1977 a 1983 e 2005/06 em diante; só a fase regular, R1, R2...; sem os sem
  placar). A edição do ogol de cada temporada sai das datas (o rótulo do ogol está deslocado: "1976/77" é 1977);
- oz_jogos(tp): jogos da página de resultados do ozfootball (1977 a 1993/94; ozfootball.py) e das páginas de rodada
  (1994/95 e 1995/96), com a fase (FASE_OZ); o importar.py só usa os de 1984 a 1995/96 (1994/95 e 1995/96: D-124
  estendida pelo Guilherme em 24/12/2026) e só se a tabela refeita fecha com a da RSSSF (D-124);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).

Fontes novas das pendências de fonte de 25/12/2026 (A-League, lidas no importar.py): transfermarkt (baixar_tm.py,
data/coleta/aus-1/transfermarkt/rodadas_<ano>.json) e ESPN (baixar_espn.py, data/coleta/aus-1/espn/aus1_<ano>.json).
Procuradas sem proveito: FBref (403), o site da A-League (keepup.com.au vai para aleagues.com.au, que mostra os jogos
por um widget da Opta), o Trove (a API pede chave) e os artigos de temporada dos clubes na Wikipédia en de 1977 a 1983
(copiam o ozfootball).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import ozfootball  # noqa: E402
import wiki  # noqa: E402
from clubes_aus import clube  # noqa: E402
from explicacoes import DIA_COMENTARIO, OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "aus-1"
# fase final: (expressão sobre o título da seção, fase)
CONFERENCIAS = {"1984", "1985", "1986"}
FASE_FINAL = [
    (r"(?i)^(northern|southern) grand final", "Decisão da conferência"),
    (r"(?i)^grand final|^final\b(?! (table|standings|series))", "Final"),
    (r"(?i)^preliminary final", "Preliminar da Grand Final"),
    (r"(?i)^major semi", "Semifinal maior"),
    (r"(?i)^minor semi", "Semifinal menor"),
    (r"(?i)^qualifying semi", "Semifinal de classificação"),
    (r"(?i)^(elimination|first round|playoff stage|quarter)", "Eliminatória"),
    (r"(?i)^semi", "Semifinais"),
    (r"(?i)^championship playoff", "Grupo do título"),   # 2002/03: grupo dos 6; em 1984 e 1985 é a final (importar.py)
]


def fase_da_secao(secao: str, bloco: str) -> str:
    if re.match(r"(?i)^(first|second) legs?", secao):   # "First Legs [May 5]": a fase é a do bloco de cima
        secao = bloco
    for rx, f in FASE_FINAL:
        if re.match(rx, secao):
            return f
    if re.match(r"(?i)^championship playoff", bloco):
        return "Grupo do título"
    return "Liga"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_aus.REGRAS)")
    return c


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Teerasil 10; att: 12,000]" -> (12000, "[Teerasil 10]")."""
    m = re.search(r"[;,]?\s*att\s*:\s*([\d,.]+)", autores or "")
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "", "etapa": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str) -> list[dict]:
    saida = []
    if tp in ler_rsssf.HIST:   # as tabelas finais de 1977 a 2002/03 só servem para a tabela
        return saida
    for j in ler_rsssf.pagina(tp)["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"]):
            continue
        if j["visitante"].lower() == "on penalties" and saida:   # "Marconi Fairfield win 4-3 on penalties": o jogo de cima
            ant, venc = saida[-1], clube(re.sub(r"(?i)\s+win$", "", j["mandante"]), tp)
            ant["pm"], ant["pv"] = (j["gm"], j["gv"]) if venc == ant["mandante"] else (j["gv"], j["gm"])
            continue
        if not j["mandante"][:1].isupper():   # nota ("all matches vs Carlton awarded to opponents", 2000/01)
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd"):   # abandonado sem placar dado: sem resultado
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        pm, pv = _penaltis(j["obs"])
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        fase = fase_da_secao(j["secao"], j["bloco"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", ler_rsssf.ARQUIVO.get(tp, "aushist.html")[:-5], pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])), publico=publico,
                           rodada=int(rod.group(1)) if rod and fase == "Liga" else None, autores=autores,
                           obs_fonte=j["obs"], fase=fase, secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           wo=j.get("wo", False), campo=j.get("campo"), dias=j.get("dias") or []))
    return saida


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a primeira da página (as de baixo são a do meio do campeonato e as das copas)."""
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        if x["pos"] == 1 or not brutas:
            brutas.append([])
        brutas[-1].append(x)
    # a final ("Final Table", "Final Standings") de mais jogos (1989: a "Final Standings", e não a dos "Known Results";
    # a do meio do campeonato tem menos); no empate, a primeira
    if tp in CONFERENCIAS:   # 1984, 1985 e 1986: as duas conferências, as duas primeiras tabelas da página
        return [[dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(),
                      conferencia="Conferência Norte" if i == 0 else "Conferência Sul") for x in t]
                for i, t in enumerate(brutas[:2])]
    melhor = max(brutas, key=lambda t: (bool(re.search(r"(?i)final|standings", t[0]["secao"])), sum(x["jogos"] or 0 for x in t),
                                         len(t), -brutas.index(t))) if brutas else None
    tabs = [[dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip()) for x in t]
            for t in ([melhor] if melhor else [])]
    for t in tabs:
        clubes = [x["clube"] for x in t]
        assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return tabs


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelas datas: a de calendário tem o último jogo no ano dela; a de dois anos, o
    primeiro no ano em que começa e o último no seguinte (em 1983 a primeira data do ogol é "0000-00-00")."""
    ini = int(tp[:4])
    fim = ini + 1 if "/" in tp else ini
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["ultima"] or not e["jogos"]:
            continue
        p, u = int((e["primeira"] or "0")[:4]), int(e["ultima"][:4])
        if u == fim and p in (ini, 0) and (("/" in tp) == (p != u) or p == 0):
            return e["id"]
    return None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=o.get("hora"), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]


# fase final no ozfootball: (expressão sobre o título da seção, fase), na ordem (a primeira que casa)
FASE_OZ = [
    (r"(?i)(conference|division) grand final", "Decisão da conferência"),
    (r"(?i)grand final", "Final"),
    (r"(?i)preliminary final", "Preliminar da Grand Final"),
    (r"(?i)major semi", "Semifinal maior"),
    (r"(?i)minor semi", "Semifinal menor"),
    (r"(?i)(preliminary|qualifying) semi|first elimination final|second elimination final", "Semifinal de classificação"),
    (r"(?i)elimination", "Eliminatória"),
]


def oz_jogos(tp: str) -> list[dict]:
    """Jogos da página de resultados do ozfootball (ozfootball.py), com o nome de exibição e a fase. Em 1984 o Newcastle KB
    United jogou as 7 primeiras rodadas e o Adamstown Rosebud assumiu o time (ozfootball, tabela de 1984; a RSSSF só tem o
    Rosebud, com os 28 jogos): os jogos do KB United ficam com o Rosebud, com a observação (AUS1-025)."""
    saida = []
    for o in ozfootball.jogos(tp):
        m, v = _c(o["mandante"], tp), _c(o["visitante"], tp)
        obs = []
        if tp == "1984" and "Newcastle KB United" in (m, v):
            obs.append("o time jogou como Newcastle KB United (o Adamstown Rosebud assumiu depois da rodada 7; ozfootball)")
            m, v = ("Newcastle Rosebud United" if c == "Newcastle KB United" else c for c in (m, v))
        dc = DIA_COMENTARIO.get((tp, m, v))
        d0 = o["data"]
        if o.get("nota_data") and dc:   # o comentário do jogo dá o dia (RC5-222; D-245)
            o = dict(o, data=dc[0])
            obs.append(o["nota_data"][:-1] + f"; dia pelo comentário da página: {dc[1]})")
        elif o.get("nota_data"):   # 1994/95: a rodada de vários dias sem o dia do jogo
            obs.append(o["nota_data"])
        fase = "Liga" if o["secao"].startswith("Round") else next((f for rx, f in FASE_OZ if re.search(rx, o["secao"])), None)
        saida.append(_novo(m, v, o["gm"], o["gv"], o["data"], "ozfootball", f"ozfootball:{ozfootball.pasta(tp)}", pm=o["pm"],
                           pv=o["pv"], prorrogacao=o["prorrogacao"], publico=o["publico"], rodada=o["rodada"], fase=fase or "?",
                           secao=o["secao"], obs=obs, obs_fonte=o["notas"], gols_m=o["gols_m"], gols_v=o["gols_v"]))
        if d0 != o["data"]:   # a ordem (e o id) do jogo segue a do 1º dia livre da rodada
            saida[-1]["data_ordem"] = d0
    return saida


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
