"""Jogos e tabelas de cada fonte da liga do Iêmen, já com o nome de exibição dos clubes (clubes_yem.py). A temporada é
a da lista de campeões da RSSSF ("1990/91", "1999/00"; "2002", "2005", "2006", "2007", "2013" e "2021" de ano civil).

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª divisão, a repescagem e
  as ligas regionais ficam fora; ler_rsssf.py). Os anulados ("n/p": 2021, os três clubes de Áden; 2023/24, o Al-Saqr e
  o Al-Taliya de Taiz, excluídos depois de faltar a dois jogos) já ficam fora na leitura; os do ogol também
  (ANULADOS). O jogo sem data leva o intervalo dos dias da rodada na observação, "data entre 4 e 5/12 (a página dá
  só o intervalo)" (D-228, entre());
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos); os excluídos (linhas
  "-." sem números) ficam em EXCLUIDOS;
- ogol(tp): jogos do calendário do ogol (só há jogos em 2019/20, a final; 2021, rótulo "2020/21"; e 2023/24; nas
  edições antigas o calendário vem vazio, menos as duas finais de 1999/2000);
- wiki_tabela(tp): a tabela do artigo da temporada na Wikipédia (wiki.py); wiki_resultados(tp): {} (sem matriz).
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
from clubes_yem import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, RETOMADA, SEM_DATA_RODADA, WIKI_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "yem-1"
# clubes excluídos com todos os jogos anulados (a RSSSF marca "n/p"; o ogol ainda pode ter os jogos)
ANULADOS = {"2021": {"Al-Tilal", "Al-Shula", "Al-Wahda de Áden"}, "2023/24": {"Al-Saqr", "Al-Taliya de Taiz"},
            "2010/11": {"Al-Rasheed de Taiz", "Al-Saqr", "Hassan Abyan"}}
# o rótulo do ogol de cada temporada, quando é outro
OGOL_ROTULO = {"2021": "2020/21"}
# os excluídos tirados da tabela: temporada -> [(nome, observação)]
EXCLUIDOS: dict[str, list] = {}
DESEMPATE = re.compile(r"(?i)^championship play-?off\b(?!.*golden)")
FINAL_AFC = re.compile(r"(?!x)x")
SEGUNDO = re.compile(r"(?i)^playoff for second place")   # 2007/08: Al-Ahli de Sanaa x Al-Shula, os dois com 43 pontos
# "Final Round" (1996/97) é a última rodada da liga, não mata-mata
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings|round))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F|A|B|F|3/4|)$")
SOLTOS = re.compile(r"(?i)^known results?\b")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_yem.REGRAS)")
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
    """D-228 (regra comum, 30/12/2026): o jogo da rodada de vários dias ("[Dec 4,5]", "[May 30-Jun 1]", "[Oct 31, Nov
    1]") fica sem data, com "data entre 4 e 5/12 (a página dá só o intervalo)". Nenhuma fonte independente dá o dia
    desses jogos (o ogol só tem 2019/20, 2021 e 2023/24)."""
    m = _INTERVALO.match(intervalo.strip())
    assert m, intervalo
    m1, d1 = _MESES[m.group(1).lower()], int(m.group(2))
    m2, d2 = _MESES[(m.group(3) or m.group(1)).lower()], int(m.group(4))
    assert (m1, d1) != (m2, d2), intervalo
    dias = f"{d1} e {d2}/{m2:02d}" if m1 == m2 else f"{d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"
    return f"data entre {dias} (a página dá só o intervalo)"


def rsssf_jogos(tp: str, p: dict | None = None, todos: bool = False) -> list[dict]:
    """Com p (um trecho já lido, parte2.py) e todos, sem o corte dos jogos de mata-mata."""
    p = p or ler_rsssf.pagina(tp)
    if tp not in ler_rsssf.ARQUIVO:
        return []
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        if not todos and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)rounds?\s+(\d+)", j["secao"]) or re.match(r"(?i)rounds?\s+(\d+)", j.get("rodada_tit") or "")
        desempate = bool(DESEMPATE.match(j["secao"]))
        segundo = bool(SEGUNDO.match(j["secao"]))
        perna = j.get("perna") or (1 if re.match(r"(?i)^first leg", j["secao"]) else 2 if re.match(r"(?i)^second leg", j["secao"])
                                   else None)
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=perna, fase="Desempate do título" if desempate else "Desempate do 2º lugar" if segundo else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
        x = saida[-1]
        if j.get("intervalo") and not j["data"]:
            x["obs"].append(entre(j["intervalo"]))
        if SOLTOS.match(j["secao"]) or SOLTOS.match(j["bloco"]):
            x["obs"].append("resultado solto, sem a data e sem a rodada (\"Known Result\"; a RSSSF não tem os outros jogos)")
        if re.match(r"(?i)^final round", j["secao"]):
            x["obs"].append("última rodada (\"Final Round\"; a RSSSF não tem os outros jogos)")
        duvida = re.search(r"\[(\d+-\d+)\?\]|\[\?\]", j["obs"])
        if duvida:
            x["obs"].append("a RSSSF tem dúvida no placar (\"" + duvida.group(0) + "\")")
        if not desempate and re.search(r"(?i)\bpen\b", j["obs"]):
            x["obs"].append("a RSSSF registra uma disputa de pênaltis depois do empate, sem valor na tabela (\""
                            + j["obs"].strip("[] ") + "\")")
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if not brutas or (x["pos"] or 0) < ant or x["secao"] != brutas[-1][-1]["secao"]:
            if not (brutas and x["pos"] == ant + 1 and x["bloco"] == brutas[-1][-1]["bloco"]):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def excluidos(tp: str, p: dict | None = None) -> list[tuple[str, str]]:
    """[(clube, observação da RSSSF)] dos excluídos da tabela (linhas "-." sem números), sem repetir."""
    p = p or ler_rsssf.pagina(tp)
    saida = []
    for x in p["excluidos"]:
        if x["fora"]:
            continue
        par = (_c(x["nome"], tp), x["obs"])
        if par not in saida:
            saida.append(par)
    return saida


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira)."""
    brutas = [b for b in _blocos(tp) if b]
    EXCLUIDOS[tp] = excluidos(tp)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2023/24")."""
    rot = OGOL_ROTULO.get(tp, tp)
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == rot]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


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
                           o["data"], "ogol", f"ogol:{o['id']}", hora=o.get("hora"), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    r = wiki.resultados(tp)
    for (t, m, v), (m2, v2, _motivo) in WIKI_CORRIGE.items():
        if t == tp and (m, v) in r:
            r[(m2, v2)] = r.pop((m, v))
    return r
