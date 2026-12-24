"""Jogos e tabelas de cada fonte da liga de Hong Kong, já com o nome de exibição dos clubes (clubes_hkg.py). A temporada
é a da lista de campeões, sempre com dois anos ("1908/09", "1999/00").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª divisão, o "Season
  Playoff" das vagas da Ásia e os amistosos ficam fora; ler_rsssf.py). Os anulados ("[annulled]"; 2009/10: os do Tuen
  Mun Progoal, desclassificado, ANULADOS) e os abandonados sem o resultado mantido (os "abd" com "replay") ficam de fora;
  o desempate do título (1921/22, 1928/29 e 1933/34, DESEMPATES) vai para a fase "Desempate do título"; a tabela de
  confrontos completa as rodadas (1963/64, sem data; 1995/96 a 1999/2000, com a data de cada jogo);
- rsssf_tabelas(tp): a tabela final da liga (a de título "Final Table", a última; sem ela, a de mais jogos da página: a
  "Halfway Table", a "Table at suspension" e a "Table upon resumption" ficam fora), com as notas entre colchetes tiradas
  da observação;
- ogol(tp): jogos do calendário do ogol (2008/09, 2009/10 e de 2011/12 em diante; só a liga; sem os sem placar);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_hkg import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, RETOMADA, SEM_DATA_RODADA  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "hkg-1"
# Hora: o ogol dá a de Brasília (com o horário de verão de antes de 2019); vai no fuso de Hong Kong (hora_local, +10 ou
# +11 h). Conferida em 24/12/2026 com as caixas de jogo do artigo da Wikipédia de 2011/12 (hora em GMT+8): os 37 jogos
# do pacote com hora (todos de 2011/12) dão a mesma hora (0 lidos como hora local). Ex.: 2011/12 South China x Kitchee,
# 18/12/2011, ogol 07:30, Wikipédia 17:30. Ficam entre 14:30 e 20:00.
FUSO = "Asia/Hong_Kong"
# clubes com todos os jogos anulados que a página não marca um a um (2009/10: "Tuen Mun Progoal disqualified; all
# results annulled"; a página marca só parte dos jogos com "[annulled]")
ANULADOS = {"2009/10": {"Tuen Mun Progoal"}}
DESEMPATE = re.compile(r"(?i)^(championship play-?off|play-?off$)")
# as temporadas com desempate do título na página ("Playoff [Apr 22]", 1921/22; "Championship Playoff [Apr 27]" e o
# "Replay", 1928/29; 1933/34)
DESEMPATES = {"1921/22", "1928/29", "1933/34"}
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_hkg.REGRAS)")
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
        desempate = tp in DESEMPATES and bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           ambos=bool(re.search(r"(?i)loss to both", j["obs"])),
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
        if desempate and re.search(r"(?i)replay", j["secao"]):
            saida[-1]["obs"].append("segundo jogo do desempate (RSSSF: \"Replay\"), sem a data")
        if re.search(r"(?i)abandoned", j["obs"]) and re.search(r"(?i)result (apparently )?stood", j["obs"]):
            saida[-1]["obs"].append(f"abandonado, com o resultado mantido (RSSSF: \"{j['obs'].strip('[] ')}\")")
        if j.get("intervalo") and not j["data"]:   # 1998/99: só o intervalo dos dias da rodada
            saida[-1]["obs"].append(f"sem a data do jogo: a RSSSF dá só os dias da rodada ([{j['intervalo']}])")
    if tp in RETOMADA:   # a retomada no ano seguinte (2019/20, covid-19): de julho a dezembro, o ano final
        rod0 = RETOMADA[tp][0]
        for j in saida:
            if j["data"] and (j["rodada"] or 0) >= rod0 and int(j["data"][5:7]) >= 7:
                j["data"] = f"{int(j['data'][:4]) + 1}{j['data'][4:]}"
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
            saida.append(_novo(x["m"], x["v"], x["gm"], x["gv"], x.get("data"), "RSSSF", fid,
                               obs_fonte=f"tabela de confrontos: {x['marca']}", secao=x["titulo"],
                               awd=x.get("awd", False), cruzada=True, ia=x.get("ia"), ib=x.get("ib")))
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
    """A tabela final da liga: a última de título "Final Table" (ou "Reported", "Table at abandonment"); sem ela, a de
    mais jogos (no empate, a primeira). A do meio do turno, a da parada e a da volta (2019/20) ficam fora."""
    brutas = [t for t in _blocos(tp) if not re.search(r"(?i)halfway|suspension|resumption", t[0]["secao"])]
    finais = [t for t in brutas if re.search(r"(?i)final|reported|abandonment", t[0]["secao"])]
    if finais:
        return [_com_clube(finais[-1], tp)]
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2018/19")."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == tp]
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
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_local(o["data"], o.get("hora"), FUSO),
                           rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    """A matriz de resultados da Wikipédia; sem ela, os placares das caixas de jogo do artigo, quando cada par de
    mandante e visitante aparece uma vez só (2011/12)."""
    r = wiki.resultados(tp)
    if r:
        return r
    cx = wiki.caixas(tp)
    pares = defaultdict(list)
    for x in cx:
        pares[(x["mandante"], x["visitante"])].append((x["gm"], x["gv"]))
    if tp >= "2004/05" and cx and all(len(v) == 1 for v in pares.values()):
        return {k: v[0] for k, v in pares.items()}
    return {}


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)
