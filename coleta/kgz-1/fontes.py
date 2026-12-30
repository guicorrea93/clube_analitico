"""Jogos e tabelas de cada fonte da liga do Quirguistão, já com o nome de exibição dos clubes (clubes_kgz.py). A
temporada é a da lista de campeões da RSSSF ("1992" a "2026"). Cópia adaptada do coleta/tkm-1/fontes.py.

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, a 2ª divisão e a
  repescagem ficam fora; ler_rsssf.py), com os da tabela de confrontos (1992 a 1996) que as rodadas não têm (todos,
  nesses anos: sem a data). Os anulados ("[annulled]", e os dos clubes em ANULADOS) e os abandonados sem placar dado
  ficam de fora; o W.O. da tabela de confrontos ("+:-") fica sem placar, com o vencedor; o resultado sem placar ("bt",
  "lt", "drw") também, com o vencedor ou o empate; a derrota dada aos dois ("-/-", "-:-") fica sem placar;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com as notas
  entre colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (de 2010 a 2013 e de 2016 em diante; só a liga; sem os sem placar);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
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
from clubes_kgz import clube  # noqa: E402
from explicacoes import DADOS_SEM_LISTA, DERROTA_DUPLA, OGOL_CORRIGE, SEM_DATA_RODADA, WO_SEM_GOLS  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "kgz-1"
# clubes com todos os jogos anulados que a página não marca um a um: temporada -> clubes
ANULADOS: dict = {
    "2001": {"Shakhtyor Kyzyl-Kiya"},   # "After the first match, Semetey withdrew, their record annuled"
    "2007": {"Alga Bishkek"},   # o Aviator-AAL: "withdrew; all matches apparently annulled"
    "2020": {"Lider-Chempion"},   # "withdrew on Jun 22, having played one match" (fora da tabela)
}
# o jogo extra do título (jogo de ouro, play-off), fora da tabela
DESEMPATE = re.compile(r'(?i)^(golden (game|match)|championship play-?off\s*(\("golden match"\))?\s*$)')
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings|stage))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_kgz.REGRAS)")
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
        # o abandonado fica fora, menos o de resultado mantido ("abandoned at 3-0; result stood", 2008/09)
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        if not todos and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        desempate = bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        venc = {"m": m, "v": v}.get(j.get("vencedor") or "")
        if j.get("awd") and j["gm"] is None and not venc and not j.get("dupla"):
            raise SystemExit(f"jogo dado sem placar e sem vencedor: {j['linha']!r} ({tp}; explicacoes.CONSERTA_TEXTO)")
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico, vencedor=venc,
                           emp=j.get("vencedor") == "e", derrota_dupla=bool(j.get("dupla")), marca=j.get("marca"),
                           wo=bool(j.get("wo")),
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           marca_data=j.get("marca_data") or {},
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    # a tabela de confrontos completa as rodadas: (1) o mesmo mando e o mesmo placar é o mesmo jogo; (2) o jogo das
    # rodadas sem par na tabela que tem lá o mando e o placar invertidos é o mesmo jogo com o mando trocado na lista das
    # rodadas (1999/00): fica o mando da tabela; (3) o mesmo mando com outro placar é o mesmo jogo, fica o placar das
    # rodadas e a divergência na observação; (4) o que sobra da tabela de confrontos entra sem a data
    cruz = []
    for tab in p["cruzadas"]:
        pares = {(x["mandante"], x["visitante"]) for x in tab}
        # tabela de turno único (só a metade de cima): a ordem da linha não diz o mando; vale o das rodadas
        triangular = not any((v, m) in pares for m, v in pares)
        for x in tab:
            m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
            if x.get("wo") and x.get("bloco") in WO_SEM_GOLS.get(tp, ()):   # a tabela final não conta os gols do W.O.: só o vencedor
                x = dict(x, gm=None, gv=None, vencedor="m" if x["marca"] == "+:-" else "v")
            if (tp, m, v) in DERROTA_DUPLA:   # o W.O. que foi a derrota dos dois (explicacoes.DERROTA_DUPLA)
                x = dict(x, gm=None, gv=None, vencedor=None, dupla=True, wo=False, motivo=DERROTA_DUPLA[(tp, m, v)])
            cruz.append(dict(x, m=m, v=v, triangular=triangular, usado=False))
    livres = [j for j in saida if j["fase"] == "Liga"]   # o desempate do título não está na tabela de confrontos
    usados = set()

    def casa(cond):
        for x in cruz:
            if x["usado"]:
                continue
            for j in livres:
                if id(j) not in usados and cond(j, x):
                    usados.add(id(j))
                    x["usado"] = True
                    yield j, x
                    break

    for j, x in casa(lambda j, x: (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (x["m"], x["v"], x["gm"], x["gv"])):
        j["na_cruzada"] = True
    for j, x in casa(lambda j, x: (j["visitante"], j["mandante"], j["gv"], j["gm"]) == (x["m"], x["v"], x["gm"], x["gv"])):
        j["na_cruzada"] = True
        if not x["triangular"]:
            j["obs"].append(f"mando da tabela de confrontos da RSSSF ({x['m']} {x['gm']}-{x['gv']} {x['v']}; a lista da "
                            f"rodada dá {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']})")
            j.update(mandante=x["m"], visitante=x["v"], gm=x["gm"], gv=x["gv"])
    for j, x in casa(lambda j, x: (j["mandante"], j["visitante"]) == (x["m"], x["v"]) or
                     (x["triangular"] and (j["visitante"], j["mandante"]) == (x["m"], x["v"]))):
        j["na_cruzada"] = True
        mesmo = (j["mandante"], j["visitante"]) == (x["m"], x["v"])
        placar = (x["gm"], x["gv"]) if mesmo else (x["gv"], x["gm"])
        j["obs"].append(f"a tabela de confrontos da RSSSF dá {placar[0]}-{placar[1]}")
    # (3b) o par repetido com o mesmo mando nas rodadas (1999/00: "Round 28") e o jogo do outro mando na tabela de
    # confrontos, com outro placar: o mesmo jogo, com o mando e o placar da tabela (a que fecha a tabela final)
    for j, x in casa(lambda j, x: not j.get("na_cruzada") and (j["visitante"], j["mandante"]) == (x["m"], x["v"])
                     and not x["triangular"]):
        j["na_cruzada"] = True
        j["obs"].append(f"mando e placar da tabela de confrontos da RSSSF ({x['m']} {x['gm']}-{x['gv']} {x['v']}; a lista "
                        f"da rodada dá {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']})")
        j.update(mandante=x["m"], visitante=x["v"], gm=x["gm"], gv=x["gv"])
    for x in cruz:
        if not x["usado"]:
            saida.append(_novo(x["m"], x["v"], x["gm"], x["gv"], None, "RSSSF", fid,
                               obs_fonte=f"tabela de confrontos: {x['marca']}", secao=x["titulo"],
                               awd=x.get("awd", False), cruzada=True, wo=bool(x.get("wo")), marca=x["marca"],
                               vencedor={"m": x["m"], "v": x["v"]}.get(x.get("vencedor") or ""),
                               derrota_dupla=bool(x.get("dupla")), sem_placar=x.get("gm") is None,
                               obs=[x["motivo"]] if x.get("motivo") else []))
    # os jogos dados que a página não lista um a um (explicacoes.DADOS_SEM_LISTA: 2005, os do Al Fagir), sem a data
    d = DADOS_SEM_LISTA.get(tp)
    if d and not todos:
        for m, v, gm, gv in d["jogos"]:
            saida.append(_novo(m, v, gm, gv, None, "RSSSF", fid, awd=True, obs_fonte=d["nota"], obs=[d["motivo"]],
                               secao="(jogos dados)"))
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        # tabela nova quando a posição volta (o empatado sem número repete a posição do de cima: a mesma tabela)
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:   # o "-." fica na tabela de cima
            brutas[-1].append(x)
            continue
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


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira)."""
    brutas = _blocos(tp)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pela temporada do índice (baixar_ogol.temporada: "1991/92" -> "1992")."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
           if e["temporada"] == tp and e["jogos"]]
    return eds[0]["id"] if eds else None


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
    return wiki.resultados(tp)


def wiki_jogos(tp: str) -> list[dict]:
    """Os jogos das matrizes de resultados da Wikipédia, sem a data (herdado do tkm-1; aqui não é usado: a RSSSF tem os
    jogos de todas as temporadas com matriz). A casa com link de jogo dado ("X credited with a forfeit") é jogo dado com o
    placar da casa; "Both credited with a forfeit" é a derrota dada aos dois, sem placar."""
    xs = wiki.resultados_lista(tp)
    duas = any(x[4] == 2 for x in xs)
    saida = []
    for m, v, gm, gv, n, nota in xs:
        obs = [f"da matriz de resultados da Wikipédia (sem a data; matriz {n}: turnos {2 * n - 1} e {2 * n})" if duas else
               "da matriz de resultados da Wikipédia (sem a data)"]
        dupla = bool(re.match(r"(?i)both", nota))
        saida.append(_novo(m, v, None if dupla else gm, None if dupla else gv, None, "Wikipédia",
                           f"wikipedia:{tp}:matriz{n}", obs=obs, awd=bool(nota), obs_fonte=nota, derrota_dupla=dupla))
    return saida
