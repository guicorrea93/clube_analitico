"""Jogos e tabelas de cada fonte da liga do Kuwait, já com o nome de exibição dos clubes (clubes_kuw.py). A temporada é
a da lista de campeões da RSSSF ("1961/62", "1999/00").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a repescagem contra a 2ª
  divisão e a 2ª divisão ficam fora; ler_rsssf.py). Os anulados e os abandonados sem o resultado mantido ficam de fora;
  o desempate do título ("Championship Final", 1963/64 e 1971/72; "Championship Playoff", 1980/81 e 2006/07) vai na
  fase "Desempate do título", como na Jordânia;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" e a "Table after first third
  season" têm menos), com as notas entre colchetes (a cidade, "[C]", o confronto direto) tiradas da observação;
- ogol(tp): jogos do calendário do ogol (de 2004/05 em diante; só a liga; sem os sem placar), com a hora passada
  para a do Kuwait (_hora);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
- soccerway(tp): os resultados do Soccerway (soccerway.py; pendências de fonte, 26/12/2026), segunda fonte do mando.
Na rodada de vários dias da RSSSF ("Round 1 [Jan 30,31]"), rsssf_jogos leva em "entre" o 1º e o último dia (D-228:
o importar.py tira a data do pacote; ler_rsssf._intervalo).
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
from clubes_kuw import clube  # noqa: E402
from explicacoes import AWD_SEM_PLACAR, OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "kuw-1"
# clubes com todos os jogos anulados que a página não marca um a um (nenhum na liga do Kuwait)
ANULADOS: dict = {}
DESEMPATE = re.compile(r"(?i)^championship (play-?off|final)")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


# Hora: o ogol dá a de Brasília (com o horário de verão de antes de 2019); vai no fuso do Kuwait (hora_local, +6 h).
# Conferida em 24/12/2026 com o Soccerway (data/cache/sw-kuw-1/2025-2026.html, a página de resultados de 2025/26, com
# a hora de início em UTC): dos 102 jogos casados, os 102 dão a mesma hora em UTC (0 lidos como hora local). Ex.:
# 2025/26 Al-Arabi x Al-Fahaheel (29/06/2026), ogol 14:45, Soccerway 17:45 UTC, 20:45 no Kuwait.
# Só os jogos de 2025/26 têm hora no pacote (2010/11 e 2011/12, também do ogol, vêm sem hora; o resto vem da RSSSF).
FUSO = "Asia/Kuwait"


def _hora(data: str | None, hora: str | None) -> str | None:
    """A hora do ogol (Brasília) na hora local da liga; vazia quando não é hora de jogo (hora_local)."""
    return hora_local(data, hora, FUSO)


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_kuw.REGRAS)")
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


def _setembro_depois_do_verao(tp: str, jogos: list[dict]) -> None:
    """KUW1-004 (revisão de 30/12/2026): a janela fixa da temporada (comum-asia/datas_rsssf.ano_na_temporada) põe setembro
    sempre no 1º ano; em 2019/20 a liga parou pela covid e voltou em agosto de 2020 (rodada 17, "[Aug 30]" e "[Aug 31]"), e
    a rodada 18, "[Sep 3]", é de 2020 (o Soccerway, results 2019-2020, dá os 5 jogos em 03/09/2020). Na ordem da página,
    depois de uma data de janeiro a junho e de uma de julho ou agosto do 2º ano, o setembro a dezembro é do 2º ano. A
    data antiga fica em "data_ordem" (só por dentro: a ordem dos jogos e os ids não mudam)."""
    ini, fim = ler_rsssf.anos(tp)
    if ini == fim or tp in ler_rsssf.ANO_FIXO:
        return
    virou = verao = False
    for j in jogos:
        d = j["data"]
        if not d:
            continue
        ano, mes = int(d[:4]), int(d[5:7])
        if ano == fim and mes <= 6:
            virou = True
        elif virou and ano == fim and mes in (7, 8):
            verao = True
        elif verao and ano == fim - 1 and mes >= 9:
            novo = f"{fim}{d[4:]}"
            j["data_ordem"] = d
            j["data"] = novo
            if j.get("entre"):
                j["entre"] = tuple(f"{fim}{x[4:]}" if x[:4] == str(fim - 1) else x for x in j["entre"])
            j["obs"].append(f"data de {novo[8:]}/{novo[5:7]}/{novo[:4]}: a rodada veio depois da volta de agosto de {fim} "
                            "(a RSSSF dá só o dia e o mês; o Soccerway dá o mesmo dia)")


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
        # o abandonado fica fora, menos o de resultado mantido ("abandoned at 2-0; result stood", 2007/08)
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
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           ambos=j.get("ambos", False), entre=j.get("entre"), incerto=j.get("incerto"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
        duvida = re.search(r"\[(\d+-\d+)\?\]", j["obs"])   # 1998/99: "[0-1?]", outro placar possível
        if duvida:
            saida[-1]["obs"].append(f"a RSSSF põe em dúvida o placar (\"[{duvida.group(1)}?]\"); fica o da lista, que "
                                    "fecha a tabela dela")
        if re.search(r"(?i)remaining \d+'", j["obs"]):   # o resto do jogo abandonado, jogado depois
            # D-259 (29/12/2026): um jogo só, com o placar final, a data do início (a do "abd" da página; a do fim fica
            # por dentro, para a ordem e os ids) e a nota
            ab = next((x for x in reversed(p.get("abandonados", [])) if (x["mandante"], x["visitante"]) ==
                       (j["mandante"], j["visitante"]) and x["data"] and j["data"] and x["data"] < j["data"]), None)
            if ab:
                br = lambda d: f"{d[8:]}/{d[5:7]}/{d[:4]}"
                saida[-1]["data_pacote"] = ab["data"]
                saida[-1]["obs"].append(f"suspenso em {br(ab['data'])} e completado em {br(j['data'])} (RSSSF: "
                                        f"\"{ab['obs']}\", \"{j['obs'].strip(' []')}\"); o placar é o final")
            else:
                saida[-1]["obs"].append(f"jogo abandonado e completado em outro dia (RSSSF: \"{j['obs'].strip(' []')}\"); o "
                                        "placar é o final")
        if re.search(r"(?i)result stood", j["obs"]):
            saida[-1]["obs"].append("abandonado, com o resultado mantido (RSSSF: \"result apparently stood\")")
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    _setembro_depois_do_verao(tp, saida)
    for j in saida:   # o jogo dado sem placar (explicacoes.AWD_SEM_PLACAR, KUW1-013; D-59)
        d = AWD_SEM_PLACAR.get((tp, j["mandante"], j["visitante"]))
        if d and j["awd"]:
            j.update(gm=None, gv=None, vencedor=d[0], campo=d[1], obs_fonte=d[2])
            j["obs"].append(d[3])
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
            saida.append(_novo(x["m"], x["v"], x["gm"], x["gv"], None, "RSSSF", fid,
                               obs_fonte=f"tabela de confrontos: {x['marca']}", secao=x["titulo"],
                               awd=x.get("awd", False), cruzada=True))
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
                           o["data"], "ogol", f"ogol:{o['id']}", hora=_hora(o["data"], o.get("hora")),
                           rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def soccerway(tp: str) -> list[dict]:
    """Os jogos com placar da página de resultados do Soccerway da temporada (soccerway.py; de 2008/09, 2014/15, 2015/16,
    2018/19, 2021/22 e 2022/23, os ~104 últimos jogos de cada uma): segunda fonte do mando no importar.mando_repetido e,
    com o ogol, no importar.trocar_mando (2008/09, KUW1-012)."""
    ini = int(tp[:4])
    arq = DADOS / "soccerway" / f"{ini}-{ini + 1}.json"
    if not arq.exists():
        return []
    return [_novo(_c(x["mandante"], tp), _c(x["visitante"], tp), x["gm"], x["gv"], x["data"], "Soccerway", f"soccerway:{x['id']}")
            for x in json.loads(arq.read_text(encoding="utf-8")) if x["gm"] is not None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
