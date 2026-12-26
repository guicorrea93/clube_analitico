"""Jogos e tabelas de cada fonte da liga do Catar, já com o nome de exibição dos clubes (clubes_qat.py).

- rsssf_jogos(fim): jogos da página da RSSSF do ano que são da 1ª divisão (as copas, a 2ª divisão e a repescagem contra
  ela ficam fora; ler_rsssf.py); na rodada de vários dias ("Round 2 [Nov 25,26]"), "entre" leva o 1º e o último dia
  (D-228: o importar.py tira a data do pacote). Fase "Liga", menos o jogo de desempate do título de 1979/80 ("Championship Playoff") e
  o de desempate do rebaixamento de 2010/11 ("Playoff against Relegation", entre os dois últimos);
- rsssf_tabelas(fim): a tabela final da liga (a primeira da página; as de baixo são a repetição, a do meio do
  campeonato e as das copas), com a cidade entre colchetes tirada da observação;
- ogol(fim): jogos do calendário do ogol (2008/09 em diante; só a fase de liga, R1, R2...; sem os jogos sem placar),
  com a hora passada para a do Catar (hora_local, comum-asia/ogol.py);
- qsl_jogos(fim) e qsl_arquivo(fim): o site da liga (qsl.qa, baixar_qsl.py; pendência de fonte de 25/12/2026): os jogos
  de 2010/11 e 2011/12 (data, hora local e estádio de cada jogo; a hora da noite sem o "PM" ganha 12 h) e, de 2008/09 em
  diante, o campeão, a tabela e os artilheiros;
- rsssf_playoff(fim): o rebaixado na repescagem contra a 2ª divisão ("NB: ... relegated" da página; QAT1-001);
- tm_jogos(fim) e tm_gols(fim): o transfermarkt (baixar_tm_gols.py, 2011/12 em diante): o calendário e os autores dos
  gols de cada jogo (pendência de fonte de 25/12/2026).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
from clubes_qat import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "qat-1"
# Hora: o ogol dá a de Brasília (com o horário de verão de antes de 2019); vai no fuso do Catar (hora_local, +5 ou +6 h).
# Conferida em 24/12/2026 com o transfermarkt (data/cache/tm-qat-1/, hora da Europa Central, 2011/12 a 2025/26): dos
# 1.894 jogos casados com hora nas duas fontes, 1.796 (95%) dão a mesma hora em UTC (0 lidos como hora local); os outros
# 98 diferem quase sempre em 1 h, perto da troca do horário de verão. Ex.: 2023/24 Al-Wakrah x Muaither, ogol 12:30,
# transfermarkt 5:30 PM, 18:30 em Doha. A hora padrão do ogol (meia-noite de Lisboa, 20:00 a 22:00 de Brasília em
# 2008/09) cai de madrugada no Catar e fica vazia.
FUSO = "Asia/Qatar"
FASE_DA_SECAO = {"championship playoff": "Desempate do título", "playoff against relegation": "Desempate do rebaixamento"}


def _c(nome: str, fim: int) -> str:
    c = clube(nome, fim)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({fim}; acrescente em clubes_qat.REGRAS)")
    return c


def _penaltis(obs: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ali Daei 10; att: 12,000]" -> (12000, "[Ali Daei 10]")."""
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


def rsssf_jogos(fim: int) -> list[dict]:
    saida = []
    for j in ler_rsssf.pagina(fim)["jogos"]:
        if j["fora"]:
            continue
        m, v = _c(j["mandante"], fim), _c(j["visitante"], fim)
        pm, pv = _penaltis(j["obs"])
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        fase = next((f for k, f in FASE_DA_SECAO.items() if j["secao"].lower().startswith(k)), "Liga")
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", f"qat{fim}", pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])), publico=publico,
                           rodada=int(rod.group(1)) if rod and fase == "Liga" else None, autores=autores,
                           obs_fonte=j["obs"], fase=fase, secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           wo=j.get("wo", False), campo=j.get("campo"), entre=j.get("entre"), later=j.get("later")))
    return saida


def rsssf_playoff(fim: int) -> list[dict]:
    """A repescagem contra a 2ª divisão (QAT1-001): da linha "NB: Shahaniya promoted, Markheya relegated" da seção da
    repescagem, com o jogo dela -> [{"caiu", "subiu", "gm", "gv", "data", "mandante", "visitante"}] (só 2023/24 tem
    rebaixado assim; nas outras a página dá "both remain at former level")."""
    p = ler_rsssf.pagina(fim)
    saida = []
    for n in p["notas"]:
        m = re.match(r"NB:\s*([A-Za-z'. -]+?)\s+promoted,\s*([A-Za-z'. -]+?)\s+relegated\s*$", n["texto"])
        if not (m and n["fora"] and re.search(r"(?i)promotion/relegation playoff|relegation playoff", n["secao"])):
            continue
        subiu, caiu = _c(m.group(1), fim), _c(m.group(2), fim)
        jogo = [j for j in p["jogos"] if j["fora"] and j["secao"] == n["secao"]
                and {_c(j["mandante"], fim), _c(j["visitante"], fim)} == {subiu, caiu}]
        if len(jogo) == 1:
            j = jogo[0]
            saida.append({"caiu": caiu, "subiu": subiu, "mandante": _c(j["mandante"], fim), "visitante": _c(j["visitante"], fim),
                          "gm": j["gm"], "gv": j["gv"], "data": j["data"]})
    return saida


def rsssf_tabelas(fim: int) -> list[list[dict]]:
    """A tabela final da liga: a primeira da página (as de baixo são a repetição dela, a do meio do campeonato e as das
    copas). A cidade entre colchetes ("[Doha-Gharrafa]", "[aka Internal Security Force]") sai da observação."""
    brutas = []
    for x in ler_rsssf.pagina(fim)["tabelas"]:
        if x["fora"]:
            continue
        if x["pos"] == 1 or not brutas:
            brutas.append([])
        brutas[-1].append(x)
    tabs = [[dict(x, clube=_c(x["nome"], fim), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip()) for x in t]
            for t in brutas[:1]]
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
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_local(o["data"], o.get("hora"), FUSO),
                           rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(fim: int) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    arq = DADOS / "ogol" / f"{fim}.json"
    if not arq.exists():
        return []
    return [dict(o, mandante=_c(o["mandante"], fim), visitante=_c(o["visitante"], fim))
            for o in json.loads(arq.read_text(encoding="utf-8"))
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]


def _nome_tm(nome: str) -> str:
    """"Lekhwiya SC" -> "Lekhwiya"; "El-Jaish SC (- 2017)" -> "El-Jaish" (as grafias do transfermarkt)."""
    return re.sub(r"\s+SC$", "", re.sub(r"\s*\([^)]*\)", "", nome)).strip()


def qsl_jogos(fim: int) -> list[dict]:
    """Jogos do site da liga (data/coleta/qat-1/qsl/jogos_<fim>.json), só os de clubes da 1ª divisão (a repescagem
    contra a 2ª, "Week 23 (Play-OFF Match)" de 2010/11, fica fora)."""
    arq = DADOS / "qsl" / f"jogos_{fim}.json"
    if not arq.exists():
        return []
    saida = []
    for x in json.loads(arq.read_text(encoding="utf-8")):
        if "play-off match" in x["rodada"].lower():
            continue
        hora = x["hora"]
        if hora and int(hora[:2]) < 12:   # "08:15", "06:15", "11:00": o site dá a hora da noite sem o "PM" (QAT1-011)
            hora = f"{int(hora[:2]) + 12}:{hora[3:]}"
        est = x.get("estadio") or None
        if est and not est.endswith("Stadium"):   # "Jassim Bin Hamad" -> "Jassim Bin Hamad Stadium" ("Al Khor Stadium")
            est += " Stadium"
        saida.append(dict(x, mandante=_c(x["mandante"], fim), visitante=_c(x["visitante"], fim), hora=hora, estadio=est))
    return saida


def qsl_arquivo(fim: int) -> dict | None:
    arq = DADOS / "qsl" / f"arquivo_{fim}.json"
    if not arq.exists():
        return None
    a = json.loads(arq.read_text(encoding="utf-8"))
    for x in a["tabela"] + a["artilheiros"]:
        x["clube"] = _c(x["clube"], fim)
    return a


def tm_gols(fim: int) -> list[dict]:
    """Jogos das rodadas do transfermarkt com os lances de gol (data/coleta/qat-1/transfermarkt/gols_<fim - 1>.json)."""
    arq = DADOS / "transfermarkt" / f"gols_{fim - 1}.json"
    if not arq.exists():
        return []
    return [dict(t, mandante=_c(_nome_tm(t["m"]), fim), visitante=_c(_nome_tm(t["v"]), fim))
            for t in json.loads(arq.read_text(encoding="utf-8"))]


def tm_jogos(fim: int) -> list[dict]:
    """O calendário do transfermarkt (data/coleta/qat-1/transfermarkt/jogos_<fim - 1>.json)."""
    arq = DADOS / "transfermarkt" / f"jogos_{fim - 1}.json"
    if not arq.exists():
        return []
    return [dict(t, mandante=_c(_nome_tm(t["m"]), fim), visitante=_c(_nome_tm(t["v"]), fim))
            for t in json.loads(arq.read_text(encoding="utf-8")) if t["gm"] is not None]
