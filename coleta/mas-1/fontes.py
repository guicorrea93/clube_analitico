"""Jogos e tabelas de cada fonte da liga malaia, já com o nome de exibição dos clubes (clubes_mas.py). A temporada é a
escrita ("1982", "2005/06").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª e a 3ª divisão e a
  repescagem ficam fora; ler_rsssf.py). A liga nunca teve mata-mata: quartas, semifinais e final na página são da
  Malaysia Cup (até 1988 a liga era a fase de classificação dela) e ficam fora; em 1989 só os "Known Results" (o
  começo da página são os campeonatos estaduais). Os abandonados sem placar dado e os anulados ficam de fora. O jogo
  de rodada com vários dias ("[Apr 5,6]") leva os dois em "entre" e a data do 1º dia, que só serve por dentro (D-228:
  vai ao pacote sem data);
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página), com as notas entre colchetes tiradas da
  observação;
- ogol(tp): jogos do calendário do ogol (2009, 2010 e 2013 a 2024/25; só a fase de liga, R1, R2...; sem os sem
  placar; a hora no horário da Malásia, MAS1-016). A edição do ogol de cada temporada sai do ano do primeiro jogo; com
  duas (há dois "2019"), a de mais jogos;
- dimos_jogos(tp): os jogos da fase de liga do arquivo malaysiafootball-dimos, 1986 a 1992 (ler_dimos.py; D-98);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

BRASILIA = ZoneInfo("America/Sao_Paulo")
MALASIA = ZoneInfo("Asia/Kuala_Lumpur")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_dimos  # noqa: E402
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_mas import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mas-1"
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|final round|play-?off|"
                       r"1/8|championship match)")
BLOCO_DA_LIGA = {"1989": re.compile(r"(?i)known results")}   # o começo da página de 1989 são os campeonatos estaduais


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_mas.REGRAS)")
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
    for j in ler_rsssf.pagina(tp)["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"]):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd"):   # abandonado sem placar dado: sem resultado
            continue
        if MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"]):   # mata-mata da Malaysia Cup
            continue
        if tp in BLOCO_DA_LIGA and not BLOCO_DA_LIGA[tp].search(j["bloco"]):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        pm, pv = _penaltis(j["obs"])
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)(?:round|week)\s+(\d+)", j["secao"])
        fase = "Liga"
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", ler_rsssf.ARQUIVO[tp][:-5], pm=pm, pv=pv,
                           prorrogacao=bool(re.search(r"(?i)aet|asdet|extra", j["obs"])), publico=publico,
                           rodada=int(rod.group(1)) if rod and fase == "Liga" else None, autores=autores,
                           obs_fonte=j["obs"], fase=fase, secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           wo=j.get("wo", False), campo=j.get("campo"), entre=j.get("entre")))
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
    melhor = max(brutas, key=lambda t: (bool(re.search(r"(?i)final|standings", t[0]["secao"])), sum(x["jogos"] or 0 for x in t),
                                         len(t), -brutas.index(t))) if brutas else None
    tabs = [[dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip()) for x in t]
            for t in ([melhor] if melhor else [])]
    for t in tabs:
        clubes = [x["clube"] for x in t]
        assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return tabs


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada: a que tem o primeiro jogo no ano em que a temporada começa (com duas, a de
    mais jogos)."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
           if e["primeira"] and int(e["primeira"][:4]) == int(tp[:4])]
    return max(eds, key=lambda e: e["jogos"])["id"] if eds else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def hora_local(data: str | None, hora: str | None) -> str | None:
    """A hora do ogol (ogol.com.br, no horário de Brasília, com o horário de verão até 2019) no horário da Malásia
    (UTC+8). Revisão de 16/12/2026 (MAS1-016): o jogo da noite em Kuala Lumpur (21:00) aparece às 10:00 no ogol; o
    transfermarkt dá o JDT x Terengganu de 24/02/2023 às 14:00 da Europa central (13:00 UTC = 21:00 em Kuala Lumpur).
    Quando a conta muda o dia, a hora fica vazia (é hora sem sentido no ogol, como 20:00 de Brasília)."""
    if not data or not hora:
        return None
    local = datetime.fromisoformat(f"{data}T{hora}").replace(tzinfo=BRASILIA).astimezone(MALASIA)
    return local.strftime("%H:%M") if local.date().isoformat() == data else None


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not re.match(r"^R\d+$", o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        h = hora_local(o["data"], o.get("hora"))
        # parecer da revisão de 26/12/2026 (RC5-218): a hora do ogol que cai no dia seguinte na Malásia sai, com a nota
        obs = [f"sem hora: a do ogol ({o['hora']} de Brasília) cai no dia seguinte na Malásia (MAS1-016)"] if o.get("hora") and not h else []
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=h,
                           rodada=o.get("rodada"), secao=o.get("fase"), obs=obs))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if re.match(r"^R\d+$", o.get("fase") or "") and o.get("gols_mandante") is None]


def dimos_jogos(tp: str) -> list[dict]:
    """Jogos da fase de liga do arquivo malaysiafootball-dimos (1986 a 1992; ler_dimos.py), com o nome de exibição."""
    if not tp.isdigit() or int(tp) not in ler_dimos.URL:
        return []
    return [_novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "arquivo dimos",
                  ler_dimos.URL[int(tp)].rsplit("/", 1)[-1][:-5], obs_fonte=j["linha"])
            for j in ler_dimos.jogos(int(tp))]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
