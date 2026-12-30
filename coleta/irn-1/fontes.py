"""Jogos e tabelas de cada fonte da liga iraniana, já com o nome de exibição dos clubes (clubes_irn.py).

- rsssf_jogos(fim): jogos da página da RSSSF do ano que são da 1ª divisão. Até 2000/01 o bloco é "Azadegan League" (ou a
  "Official Final Table" de 1998/99); de 2001/02 em diante é "Iran Pro League" ou "Halfway Table" (a tabela do meio do
  campeonato fica entre os turnos), porque a Azadegan League passou a ser a 2ª divisão. A Copa Hazfi, misturada na
  página, fica fora. Nos anos de grupos e mata-mata (1970/71, 1971/72, 1989/90, 1992/93, 1994/95) entram todos os jogos
  da página, com a etapa ("Region A (Kerman)", "Final Group Stage", "Group Stage"). O público ("att:25,000") sai da linha
  dos autores;
- rsssf_tabelas(fim): as tabelas da página (uma por grupo ou fase), com a etapa;
- ogol(fim): jogos do calendário do ogol (2005/06 em diante; só a fase de liga, R1, R2...; sem os jogos sem placar).

Pendências de fonte (25/12/2026): os autores dos gols de 2006/07 em diante vêm das fichas dos jogos (autores_fichas.py:
transfermarkt até 2011/12, ogol depois); o mando, os jogos, os pênaltis, os autores e a data que a RSSSF não tem e as
Wikipédias en e fa dão estão em explicacoes.py (MANDO_RSSSF, JOGOS_EXTRA, PENALTIS, GOLS_EXTRA, DATA_EXTRA). As matrizes
de resultados da Wikipédia fa de 1974/75 a 1978/79 (do jornal Ettela'at) foram conferidas e não fecham com a tabela da
própria página nem com a da RSSSF: ficaram de fora (data/cache/wikipedia-irn-1/).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
from clubes_irn import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "irn-1"
MATA_MATA = {1971, 1972, 1990, 1993, 1995}   # anos de grupos e mata-mata: todos os jogos da página são da liga


def _c(nome: str, fim: int) -> str:
    c = clube(nome, fim)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({fim}; acrescente em clubes_irn.REGRAS)")
    return c


def da_liga(fim: int, j: dict) -> bool:
    if j["fora"]:
        return False
    if fim in MATA_MATA:
        return True
    if fim <= 2001:
        return bool(re.search(r"(?i)azadegan|official final", j["bloco"]))
    return bool(re.search(r"(?i)iran pro league|halfway table|persian gulf", j["bloco"]))


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Sattar Hamedani 29, 41; att:20,000]" -> (20000, "[Sattar Hamedani 29, 41]"). Também sem os dois-pontos ("... Riahi
    88 - att 2,000]", iran00, 2000-0149 Foolad x Tractor; RC5-349): sem isso o público era lido como gol e os autores caíam."""
    m = re.search(r"[;,]?\s*(?<![A-Za-z])att\s*:?\s*(\d[\d,.]*)", autores or "")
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


def rsssf_jogos(fim: int) -> list[dict]:
    saida = []
    for j in ler_rsssf.pagina(fim)["jogos"]:
        if not da_liga(fim, j):
            continue
        m, v = clube(j["mandante"], fim), clube(j["visitante"], fim)
        if not (m and v):
            raise SystemExit(f"clube sem regra: {j['mandante']!r} x {j['visitante']!r} ({fim})")
        pm, pv = _penaltis(j["obs"])
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", f"iran{fim}", pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])), publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           perna=j.get("perna") or (1 if re.match(r"(?i)first legs?", j["secao"]) else
                                                    2 if re.match(r"(?i)second legs?", j["secao"]) else None),
                           secao=j["secao"], bloco=j["bloco"], etapa=j.get("etapa", ""), awd=j.get("awd", False),
                           wo=j.get("wo", False), campo=j.get("campo")))
    return saida


def rsssf_tabelas(fim: int) -> list[list[dict]]:
    """As tabelas da liga: todas nos anos de mata-mata (grupos, fase final, "Final Ranking" de 1970/71); nos outros, a
    primeira da página (as de baixo são a do meio do campeonato, a tabela "pelos resultados" de 1998/99 e a 2ª divisão)."""
    brutas = []
    for x in ler_rsssf.pagina(fim)["tabelas"]:
        if x["fora"]:
            continue
        if x["pos"] == 1 or not brutas:
            brutas.append([])
        brutas[-1].append(x)
    tabs = [[dict(x, clube=_c(x["nome"], fim)) for x in t] for t in (brutas if fim in MATA_MATA else brutas[:1])]
    for t in tabs:
        clubes = [x["clube"] for x in t]
        assert len(set(clubes)) == len(clubes), (fim, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return tabs


def ogol(fim: int) -> list[dict]:
    arq = DADOS / "ogol" / f"{fim}.json"
    if not arq.exists():
        return []
    saida = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((fim, n), {}).get("clube") or _c(n, fim) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=o.get("hora"), rodada=o.get("rodada"),
                           secao=o.get("fase"), mandante_fonte=m))   # o mandante do ogol (autores_fichas.py)
    return saida


def ogol_sem_placar(fim: int) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    arq = DADOS / "ogol" / f"{fim}.json"
    if not arq.exists():
        return []
    return [dict(o, mandante=_c(o["mandante"], fim), visitante=_c(o["visitante"], fim))
            for o in json.loads(arq.read_text(encoding="utf-8"))
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]
