"""Jogos e tabelas de cada fonte da liga chinesa, já com o nome de exibição dos clubes (clubes_chn.py). A temporada é o
ano ("1994"; a de 2021 terminou em janeiro de 2022).

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, a 2ª e a 3ª
  divisão e a repescagem ficam fora; ler_rsssf.py; o jogo das estrelas de 2006 também). Fases: "Liga" nas temporadas de
  pontos corridos; em 2020 e 2021 (covid), a "Primeira fase" em dois grupos (A e B) e depois, em 2020, o mata-mata do
  título e o do rebaixamento em ida e volta, com as disputas de colocação (FASE_2020), e, em 2021, a "Segunda fase" em
  dois grupos ("Título" e "Rebaixamento"). Os abandonados sem placar dado e os anulados ficam de fora;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com as notas entre
  colchetes tiradas da observação; em 2021, as tabelas finais dos grupos da segunda fase (1º a 8º e 9º a 16º); em 2020,
  as dos grupos da primeira fase (rsssf_tabelas_grupos);
- ogol(tp): jogos do calendário do ogol (só a liga: R1, R2... ou a fase única "1F" de 2022 em diante; sem os sem
  placar; 2002 e 2003 sem jogos no ogol; 1998 e 1999 sem as datas), com a hora passada para a de Pequim (hora_local).
  A edição do ogol de cada temporada sai do rótulo;
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
- tm_gols(tp): os jogos das rodadas do transfermarkt, com os autores dos gols (baixar_tm_gols.py; pendência de fonte de
  25/12/2026).
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_chn import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "chn-1"
BRASILIA, PEQUIM = ZoneInfo("America/Sao_Paulo"), ZoneInfo("Asia/Shanghai")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
# 2021: a segunda fase, em dois grupos (o do título e o do rebaixamento, jogados ao mesmo tempo)
GRUPO_2A = {"Championship Playoff": "Título", "Relegation Playoff": "Rebaixamento"}
# 2020: o mata-mata da segunda fase (ida e volta): título da RSSSF -> (fase, colocação de quem vence a disputa)
FASE_2020 = {
    ("Championship Playoff", "Quarterfinals"): ("Quartas de final", None),
    ("Championship Playoff", "Semifinals"): ("Semifinais", None),
    ("Championship Playoff", "Semifinals 5th-8th Place"): ("Semifinais do 5º ao 8º lugar", None),
    ("Championship Playoff", "Seventh Place Playoff"): ("Disputa do 7º lugar", 7),
    ("Championship Playoff", "Fifth Place Playoff"): ("Disputa do 5º lugar", 5),
    ("Championship Playoff", "Third Place Playoff"): ("Disputa do 3º lugar", 3),
    ("Championship Playoff", "Final"): ("Final", 1),
    ("Relegation Playoff", "Quarterfinals"): ("Quartas de final do rebaixamento", None),
    ("Relegation Playoff", "Semifinals 13th-16th Place"): ("Semifinais do 13º ao 16º lugar", None),
    ("Relegation Playoff", "Semifinals 9th-12th Place"): ("Semifinais do 9º ao 12º lugar", None),
    ("Relegation Playoff", "Fifteenth Place Playoff"): ("Disputa do 15º lugar", 15),
    ("Relegation Playoff", "Thirteenth Place Playoff"): ("Disputa do 13º lugar", 13),
    ("Relegation Playoff", "Eleventh Place Playoff"): ("Disputa do 11º lugar", 11),
    ("Relegation Playoff", "Ninth Place Playoff"): ("Disputa do 9º lugar", 9),
}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_chn.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Hu Zhijun 30. Att: 5,000]" -> (5000, "[Hu Zhijun 30]")."""
    m = re.search(r"[;,.]?\s*att\s*:\s*([\d,.]+)", autores or "", flags=re.I)
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def fase_da_secao(tp: str, etapa: str, bloco: str) -> tuple[str, str, int | None]:
    """(fase, grupo, colocação decidida) dos jogos da RSSSF."""
    if tp in ("2020", "2021") and etapa == "Group Stage":
        return "Primeira fase", bloco.replace("Group ", ""), None
    if tp == "2021" and etapa in GRUPO_2A:
        return "Segunda fase", GRUPO_2A[etapa], None
    if tp == "2020" and (etapa, bloco) in FASE_2020:
        f, col = FASE_2020[(etapa, bloco)]
        return f, "", col
    return "Liga", "", None


def rsssf_jogos(tp: str) -> list[dict]:
    saida = []
    for j in ler_rsssf.pagina(tp)["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd"):   # abandonado sem placar dado: sem resultado
            continue
        if re.search(r"(?i)all star", j["secao"]):   # o jogo das estrelas (2006)
            continue
        fase, grupo, col = fase_da_secao(tp, j.get("etapa", ""), j["bloco"])
        if fase == "Liga" and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):   # mata-mata da copa
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        publico, autores = _publico(j.get("autores", ""))
        pm, pv = _penaltis(j["obs"])
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        perna = 1 if re.match(r"(?i)first leg", j["secao"]) else 2 if re.match(r"(?i)second leg", j["secao"]) else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", ler_rsssf.ARQUIVO[tp][:-5], publico=publico,
                           rodada=int(rod.group(1)) if rod and fase in ("Liga", "Primeira fase", "Segunda fase") else None,
                           autores=autores, obs_fonte=j["obs"], fase=fase, grupo=grupo, colocacao=col, perna=perna,
                           pm=pm, pv=pv, prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"])),
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           sem_placar=j.get("sem_placar", False),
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
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas_grupos(tp: str, etapa: str) -> list[list[dict]]:
    """As tabelas finais dos grupos de uma etapa (2020 e 2021)."""
    por_grupo = {}   # a tabela final aparece duas vezes (antes e depois das rodadas): uma por grupo
    for t in _blocos(tp):
        if t[0]["etapa"] == etapa and re.match(r"(?i)final", t[0]["secao"]):
            por_grupo.setdefault(t[0]["bloco"], t)
    return [_com_clube(t, tp) for t in por_grupo.values()]


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira). Em 2021, os dois grupos da segunda fase."""
    if tp == "2021":
        grupos = rsssf_tabelas_grupos(tp, "Championship Playoff") + rsssf_tabelas_grupos(tp, "Relegation Playoff")
        return [[x for t in grupos for x in t]] if grupos else []
    brutas = _blocos(tp)
    if tp == "2020":
        return []   # sem a classificação final na RSSSF: sai das disputas de colocação (importar.py)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo (1998 e 1999 vêm sem as datas)."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def hora_local(data: str | None, hora: str | None) -> str | None:
    """A hora do ogol está no horário de Brasília (revisão de 16/12/2026, CHN1-013: 08:35 no ogol = 19:35 em Pequim, a
    hora da Wikipédia en): passa para a de Pequim (UTC+8), com o horário de verão de Brasília (até 2019) pelo tzdata.
    Fica vazia quando não é uma hora de jogo: "00:00" (1998 e 1999, o ogol sem data nem hora) e a hora padrão do ogol
    (19:00, 20:00 e 21:00 de 1994 a 1997, 2000 e 2005), que em Pequim cai na manhã do dia seguinte."""
    if not data or not hora or hora == "00:00":
        return None
    try:
        t = datetime.fromisoformat(f"{data}T{hora}").replace(tzinfo=BRASILIA).astimezone(PEQUIM)
    except ValueError:
        return None
    if t.date().isoformat() != data or not 11 <= t.hour <= 22:
        return None
    return t.strftime("%H:%M")


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not re.match(r"^(R\d+|1F)$", o.get("fase") or "") or o.get("gols_mandante") is None:   # "1F": fase única
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        data = o["data"] if o.get("data") and not o["data"].startswith("0000") else None
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           data, "ogol", f"ogol:{o['id']}", hora=hora_local(data, o.get("hora")), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if re.match(r"^(R\d+|1F)$", o.get("fase") or "") and o.get("gols_mandante") is None]


def tm_gols(tp: str) -> list[dict]:
    """Jogos das rodadas do transfermarkt ({rodada, data, m, v, gm, gv, tm_id, lances}; baixar_tm_gols.py), com o nome
    do transfermarkt (pendência de fonte de 25/12/2026)."""
    arq = DADOS / "transfermarkt" / f"gols_{tp}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
