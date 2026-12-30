"""Jogos e tabelas de cada fonte da 1ª divisão do Paquistão, já com o nome de exibição dos clubes (clubes_pak.py). A
temporada é a da lista de campeões da RSSSF ("2008", "2012/13", "1997-2"). Cópia adaptada do coleta/mng-1/fontes.py.

- rsssf_jogos(tp): jogos do trecho da temporada na página da RSSSF (ler_rsssf.TRECHO). Os anulados ("[annulled]": 2018/19,
  o Ashraf Sugar, que desistiu depois de 10 jogos) e os abandonados sem o resultado mantido ("abd": 2021/22, Army x Navy,
  1-1 na falta de luz) ficam de fora. O jogo com só o vencedor ("Afghan Club   bt  Panther Club", 2005) fica sem placar,
  com o vencedor;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos do trecho; as páginas repetem a tabela no começo e no fim);
- ogol(tp): jogos do calendário do ogol (só 2018/19 e 2021/22 têm o calendário; os "ANU" de 2021/22, os jogos que não
  houve depois do abandono, ficam de fora);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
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
from clubes_pak import clube  # noqa: E402
from explicacoes import FORA_RSSSF, OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "pak-1"
# clubes que desistiram e tiveram todos os jogos anulados (a RSSSF marca cada jogo com "[annulled]")
ANULADOS: dict = {"2018/19": {"Ashraf Sugar Mills"}}
# temporada -> id da edição do ogol com o calendário (as outras edições do ogol só têm o campeão: "Edição sem tabela")
OGOL_ID: dict[str, int] = {"2018/19": 132346, "2021/22": 159678}
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_pak.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ahmad Radi 3. Att: 5,000]" -> (5000, "[Ahmad Radi 3]")."""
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


_M = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
_INTERVALO = re.compile(rf"^{_M}\s+(\d{{1,2}})\s*(?:,|-)\s*(?:{_M}\s+)?(\d{{1,2}})$", re.I)
_MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def entre(intervalo: str) -> str:
    """D-228 (regra comum, 30/12/2026): o jogo da rodada de vários dias ("[Jul 30-Aug 1]") fica sem data, com "data entre
    30/07 e 01/08 (a página dá só o intervalo)"."""
    m = _INTERVALO.match(intervalo.strip())
    assert m, intervalo
    m1, d1 = _MESES[m.group(1).lower()], int(m.group(2))
    m2, d2 = _MESES[(m.group(3) or m.group(1)).lower()], int(m.group(4))
    dias = f"{d1} e {d2}/{m2:02d}" if m1 == m2 else f"{d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"
    return f"data entre {dias} (a página dá só o intervalo)"


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    """Os jogos do trecho (ou da página já lida p, um trecho de fase: parte2.py)."""
    p = p or ler_rsssf.pagina(tp)
    if tp not in ler_rsssf.ARQUIVO:
        return []
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if (tp, j["mandante"], j["visitante"]) in FORA_RSSSF:   # o jogo de exibição de 2001
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        if j.get("sem_placar"):   # "lt" (o mandante perdeu) ou "bt" (ganhou), sem os gols
            saida.append(_novo(m, v, None, None, j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                               obs_fonte=j["obs"].strip(" []") if j.get("awd") else j["linha"], secao=j["secao"],
                               bloco=j["bloco"], awd=j.get("awd", False), vencedor=v if j["sem_placar"] == "visitante" else m))
            if not j.get("awd"):   # o dado fora de campo leva a nota no importar
                saida[-1]["obs"].append(f"placar não conhecido: vitória do {saida[-1]['vencedor']} (RSSSF: \"{j['linha']}\")")
            continue
        pen = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:on )?pen", j["obs"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(re.search(r"(?i)\baet\b|\basdet\b", j["obs"]))))
        if j.get("intervalo") and not j["data"]:
            saida[-1]["obs"].append(entre(j["intervalo"]))
        if j.get("incerto") and j["data"]:
            saida[-1]["incerto"] = j["data"]
    for j in saida:
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    return saida


def _blocos(tp: str, p: dict | None = None) -> list[list[dict]]:
    brutas = []
    for x in (p or ler_rsssf.pagina(tp))["tabelas"]:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) < ant or x["secao"] != brutas[-1][-1]["secao"] or \
                x["_linha"] - brutas[-1][-1]["_linha"] > 3:
            if not (brutas and x["pos"] == ant + 1 and x["bloco"] == brutas[-1][-1]["bloco"]
                    and x["_linha"] - brutas[-1][-1]["_linha"] <= 3):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a última, a do fim da página)."""
    brutas = _blocos(tp)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    ed = OGOL_ID.get(tp)
    return ed if ed and (DADOS / "ogol" / f"{ed}.json").exists() else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           None if (o["data"] or "").startswith("0000") else o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
