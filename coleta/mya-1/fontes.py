"""Jogos e tabelas de cada fonte da liga de Mianmar, já com o nome de exibição dos clubes (clubes_mya.py). A temporada
é a da lista de campeões ("2005/06", "2013", "2024/25").

- rsssf_jogos(tp): jogos do trecho da liga na página da RSSSF (ler_rsssf.py). Os anulados ("[annulled]"; 2020: os do
  Chin United e do Zwekapin United, que desistiram na parada da covid-19) ficam de fora; também os jogos de clube que não
  está na tabela final (FORA_DA_TABELA: o "Infantry" de 2002/03) e os de antes da temporada (ANTES: os de junho e julho
  de 2004 na página de 2004/05, "NB: 2004 matches probably not part of season");
- rsssf_tabelas(tp): a tabela final da liga (a última de título "Final Table"; sem ela, a de mais jogos da página; a
  "Halfway Table" fica fora), com as notas entre colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (2010 em diante; só a liga; sem os sem placar), pela temporada do índice
  ogol/edicoes.json (baixar_ogol.ROTULO);
- wiki_tabela(tp), wiki_resultados(tp), wiki_caixas(tp): a tabela, a matriz de resultados e as caixas de jogo ("football
  box", com os autores dos gols) do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_mya import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, RETOMADA, SEM_DATA_RODADA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mya-1"
# nomes dos jogos que não estão na tabela final: os jogos ficam fora (2002/03: o "Infantry" ganha do Construction e do
# Commerce and Trade, mas a tabela tem 14 clubes sem ele, e o Construction já tem o jogo com o Army; jogos de outro
# torneio misturados na lista, ou um time que a RSSSF não identifica)
FORA_DA_TABELA = {"2002/03": {"Infantry"}}
# jogos de antes do começo da temporada que a página põe na liga (2004/05: "NB: 2004 matches probably not part of
# season"; os jogos de junho e julho de 2004, quase todos sem placar; a liga foi de março a maio de 2005)
ANTES = {"2004/05": "2005-01-01"}
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_mya.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def rsssf_jogos(tp: str) -> list[dict]:
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if {j["mandante"], j["visitante"]} & FORA_DA_TABELA.get(tp, set()):
            continue
        if tp in ANTES and j["data"] and j["data"] < ANTES[tp]:
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = ler_rsssf.RODADA.match(j["secao"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid,
                           rodada=int(rod.group(1)) if rod else None, autores=j.get("autores", ""), obs_fonte=j["obs"],
                           secao=j["secao"], awd=j.get("awd", False), campo=j.get("campo")))
    if tp in RETOMADA:   # (vazio aqui)
        pass
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    """As tabelas da página: linhas seguidas do mesmo título, com a posição crescendo."""
    brutas: list[list[dict]] = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        ant = brutas[-1][-1] if brutas else None
        if ant is None or x["secao"] != ant["secao"] or (x["pos"] or 99) <= (ant["pos"] or 0) or x["_linha"] - ant["_linha"] > 3:
            brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]|\([^)]*\)", "", x["obs"]).strip(), obs_bruta=x["obs"])
         for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a última de título "Final Table"; sem ela, a de mais jogos (no empate, a primeira). A do
    meio do turno ("Halfway Table") fica fora."""
    brutas = [t for t in _blocos(tp) if not re.search(r"(?i)halfway", t[0]["secao"])]
    finais = [t for t in brutas if re.search(r"(?i)final", t[0]["secao"])]
    if finais:
        return [_com_clube(finais[-1], tp)]
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada (pela temporada do índice, que corrige os rótulos "2009", "2024" e "2025")."""
    arq = DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return None
    eds = [e for e in json.loads(arq.read_text(encoding="utf-8")) if e["temporada"] == tp]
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
    """A matriz de resultados da Wikipédia; sem ela, os placares das caixas de jogo do artigo, quando cada par de
    mandante e visitante aparece uma vez só."""
    r = wiki.resultados(tp)
    if r:
        return r
    cx = wiki.caixas(tp)
    pares = defaultdict(list)
    for x in cx:
        pares[(x["mandante"], x["visitante"])].append((x["gm"], x["gv"]))
    if cx and all(len(v) == 1 for v in pares.values()):
        return {k: v[0] for k, v in pares.items()}
    return {}


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)
