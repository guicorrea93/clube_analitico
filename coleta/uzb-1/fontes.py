"""Jogos e tabelas de cada fonte da liga uzbeque, já com o nome de exibição dos clubes (clubes_uzb.py). A temporada é o
ano ("1992").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, a 2ª e a 3ª
  divisão e a repescagem ficam fora; ler_rsssf.py). A liga nunca teve mata-mata: semifinais e final na página são da
  copa e ficam fora. Em 2018, a segunda fase (os grupos do título e do rebaixamento) entra com a fase de cada grupo. Os
  abandonados sem placar dado e os anulados ficam de fora;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página, que às vezes vem repetida no fim das rodadas;
  a "Halfway Table" tem menos jogos), com as notas entre colchetes tiradas da observação. Em 2018, as duas tabelas
  finais dos grupos, uma embaixo da outra (rsssf_tabela_2018_fase1 dá a da primeira fase);
- ogol(tp): jogos do calendário do ogol (2009 em diante; o de 2008 vem com a fase "C" e fica de fora, a RSSSF tem os
  240 jogos; só a liga, R1, R2...; sem os sem placar). A edição do ogol de cada temporada sai do ano do primeiro jogo;
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
- tm_datas(tp): as datas do calendário do transfermarkt por par de clubes (data/coleta/uzb-1/transfermarkt/<ano - 1>.json,
  extraído por coleta/comum-asia/transfermarkt.py das páginas de data/cache/tm-uzb-1/, que vieram do cache da 1ª revisão;
  2007 a 2026): o desempate entre a data do ogol e a da RSSSF (UZB1-006 e UZB1-007);
- tm_gols(tp): as rodadas do transfermarkt com os lances de gol (baixar_tm_gols.py, transfermarkt/gols_<ano - 1>.json;
  pendências de fonte de 25/12/2026);
- pfl(tp): os jogos do site da liga, pfl.uz (baixar_pfl.py, pfl/<ano>.json; 2016 e 2018 a 2026), com estádio, público,
  hora de início em UTC e os lances (gols e cartões);
- tm_hora(tp): a hora de início do calendário do transfermarkt, em UTC, por par de clubes (extrair_tm_hora.py,
  transfermarkt/hora_<ano - 1>.json; 2018 a 2026): a conferência da hora do site da liga (D-251).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_uzb import NOMES_TM, clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "uzb-1"
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
# 2018: a segunda fase, em dois grupos (o do título e o do rebaixamento, jogados ao mesmo tempo)
FASE_2018 = {"Championship Playoff": "Título", "Relegation Playoff": "Rebaixamento"}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_uzb.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Oleg Burov 89. Att: 5,000]" -> (5000, "[Oleg Burov 89]")."""
    m = re.search(r"[;,.]?\s*att\s*:\s*([\d,.]+)", autores or "", flags=re.I)
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def fase_da_secao(tp: str, bloco: str) -> tuple[str, str]:
    """(fase, grupo) dos jogos da RSSSF."""
    if tp == "2018":
        g = next((f for k, f in FASE_2018.items() if bloco.startswith(k)), "")
        if g:
            return "Segunda fase", g
    return "Liga", ""


def rsssf_jogos(tp: str) -> list[dict]:
    saida = []
    for j in ler_rsssf.pagina(tp)["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd"):   # abandonado sem placar dado: sem resultado
            continue
        if MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"]):   # mata-mata da copa
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        fase, grupo = fase_da_secao(tp, j["bloco"])
        gols_texto = ""
        if not autores and j["obs"].startswith("(") and re.search(r"\d", j["obs"]):   # 1997: "(Kolyada'2 - ...)"
            gols_texto = j["obs"].strip("() ")
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", ler_rsssf.ARQUIVO[tp][:-5], publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"], fase=fase, grupo=grupo,
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           sem_placar=j.get("sem_placar", False), gols_texto=gols_texto, varios_dias=j.get("varios", ""),
                           vencedor=(v if _c(j["perdedor"], tp) == m else m) if j.get("perdedor") else None))
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        if not brutas or x["pos"] <= brutas[-1][-1]["pos"] or x["secao"] != brutas[-1][-1]["secao"]:
            if not (brutas and x["pos"] == brutas[-1][-1]["pos"] + 1 and x["bloco"] == brutas[-1][-1]["bloco"]):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip()) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira). Em 2018, os dois grupos da segunda fase."""
    brutas = _blocos(tp)
    if tp == "2018":
        grupos = [t for t in brutas if re.match(r"(?i)final", t[0]["secao"]) and t[0]["bloco"] in FASE_2018]
        return [_com_clube([x for t in grupos for x in t], tp)] if grupos else []
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def rsssf_tabela_2018_fase1() -> list[dict]:
    t = next((t for t in _blocos("2018") if t[0]["bloco"].startswith("Regular Stage") and re.match(r"(?i)final", t[0]["secao"])), [])
    return _com_clube(t, "2018")


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada: a que tem o primeiro jogo no ano da temporada (com duas, a de mais jogos)."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
           if e["primeira"] and int(e["primeira"][:4]) == int(tp[:4])]
    return max(eds, key=lambda e: e["jogos"])["id"] if eds else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        # Sem a hora do ogol (UZB1-020, decisão do Guilherme de 24/12/2026): ela não é a hora local; a diferença para a
        # lista de jogos da Wikipédia ru muda por temporada (+7 h em 2012-2014, +8 h em 2015 e 2024, +9 h em 2016 e
        # 2018), a conversão de fuso só acerta 35% e o transfermarkt dá uma terceira hora. Volta quando houver fonte
        # com a hora local conferida.
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=None, rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_fases(tp: str) -> set[str]:
    return {o.get("fase") or "" for o in _ogol_bruto(tp)}


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


def tm_gols(tp: str) -> list[dict]:
    """Os jogos das rodadas do transfermarkt com os lances de gol (baixar_tm_gols.py; 2007 a 2026), com o nome do pacote
    (clubes_uzb.NOMES_TM)."""
    arq = DADOS / "transfermarkt" / f"gols_{int(tp[:4]) - 1}.json"
    if not arq.exists():
        return []
    saida = []
    for t in json.loads(arq.read_text(encoding="utf-8")):
        m, v = (NOMES_TM.get(n) or NOMES_TM.get(n.strip()) for n in (t["m"], t["v"]))
        if not m or not v:
            raise SystemExit(f"clube do transfermarkt sem nome: {t['m']!r} x {t['v']!r} ({tp}; acrescente em clubes_uzb.NOMES_TM)")
        saida.append(dict(t, mandante=m, visitante=v))
    return saida


def pfl(tp: str) -> list[dict]:
    """Os jogos do site da liga (pfl.uz; baixar_pfl.py; 2016 e 2018 a 2026), com o nome do site (o pacote liga os dois
    pelos votos: importar.fontes_novas)."""
    arq = DADOS / "pfl" / f"{tp}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def tm_datas(tp: str) -> dict[tuple[str, str], list[str]]:
    """{(mandante, visitante): [datas]} do calendário do transfermarkt da temporada (saison_id = ano - 1)."""
    arq = DADOS / "transfermarkt" / f"{int(tp[:4]) - 1}.json"
    if not arq.exists():
        return {}
    saida: dict[tuple[str, str], list[str]] = {}
    for t in json.loads(arq.read_text(encoding="utf-8")):
        if not t["data"]:
            continue
        if t["m"] not in NOMES_TM or t["v"] not in NOMES_TM:
            raise SystemExit(f"clube do transfermarkt sem nome: {t['m']!r} x {t['v']!r} ({tp}; acrescente em clubes_uzb.NOMES_TM)")
        saida.setdefault((NOMES_TM[t["m"]], NOMES_TM[t["v"]]), []).append(t["data"])
    return saida


def tm_hora(tp: str) -> dict[tuple[str, str], list[dict]]:
    """{(mandante, visitante): [{"data", "utc", "gm", "gv"}]} do calendário do transfermarkt com a hora (saison_id = ano -
    1; extrair_tm_hora.py). "data" é o dia na Europa Central, "utc" a hora de início em UTC ("2021-03-09T13:30")."""
    arq = DADOS / "transfermarkt" / f"hora_{int(tp[:4]) - 1}.json"
    if not arq.exists():
        return {}
    saida: dict[tuple[str, str], list[dict]] = {}
    for t in json.loads(arq.read_text(encoding="utf-8")):
        if not t["utc"]:
            continue
        if t["m"] not in NOMES_TM or t["v"] not in NOMES_TM:
            raise SystemExit(f"clube do transfermarkt sem nome: {t['m']!r} x {t['v']!r} ({tp}; acrescente em clubes_uzb.NOMES_TM)")
        saida.setdefault((NOMES_TM[t["m"]], NOMES_TM[t["v"]]), []).append(t)
    return saida
