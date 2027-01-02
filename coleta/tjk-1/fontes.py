"""Jogos e tabelas de cada fonte da liga do Tajiquistão, já com o nome de exibição dos clubes (clubes_tjk.py). A
temporada é a da lista de campeões da RSSSF ("2003"). Cópia adaptada do coleta/tkm-1/fontes.py (que veio do vie-1).

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, a copa da federação
  e a 2ª divisão ficam fora; ler_rsssf.py). Os anulados ("[annulled]", 2013) e os abandonados sem placar dado ficam de
  fora; a derrota dada aos dois ("[both teams awarded an 0-3 loss]", 1999) fica sem placar, com derrota_dupla; os
  resultados sem placar ("bt.", "lt.", "drw") entram sem os gols, com "esp" (vit_m, vit_v, emp; regra comum (a) de
  02/01/2027); os "n/p" não são lidos;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; as páginas repetem a tabela no fim), com as notas
  entre colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (de 2011 em diante; só a liga; sem os sem placar), sem a hora (a do ogol
  é a de Brasília e não há fonte da hora local para conferir);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
- transfermarkt(tp), sumulas_tm(tp): o calendário do transfermarkt (TAD1, de 2017 em diante) e as súmulas com os gols e
  os cartões (de 2020 em diante; baixar_transfermarkt.py; pendências de 30/12/2026).
"""
from __future__ import annotations

import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_tjk import clube  # noqa: E402
from explicacoes import DADOS_SEM_LISTA, OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tjk-1"
# a temporada -> o saison_id do transfermarkt (TAD1): o ano antes da temporada ("2020" é o 2019)
TRANSFERMARKT = {"2020": 2019, "2021": 2020, "2023": 2022, "2024": 2023}


def transfermarkt(tp: str) -> list[dict]:
    """Jogos do calendário do transfermarkt ("gesamtspielplan"): a rodada ("N.Matchday"), a data, os dois clubes e o
    placar ("1:3"); sem a hora. Os jogos sem placar ficam de fora."""
    arq = DADOS / "transfermarkt" / f"{TRANSFERMARKT.get(tp, 0)}.html"
    if not arq.exists():
        return []
    s = arq.read_text(encoding="utf-8", errors="replace")
    saida, rodada, data = [], None, None
    for m in re.finditer(r'content-box-headline">\s*(\d+)\.Matchday|datum/(\d{4}-\d{2}-\d{2})"|<tr>(.*?)</tr>', s, re.S):
        if m.group(1):
            rodada = int(m.group(1))
            continue
        if m.group(2):
            data = m.group(2)
            continue
        linha = m.group(3)
        res = re.search(r'spielbericht/(\d+)">\s*(\d+):(\d+)\s*</a>', linha)
        if not res:
            continue
        times = [html.unescape(t) for t in re.findall(r'<a title="([^"]+)" href="/[^"]+/spielplan/verein/\d+', linha)]
        times = [t for k, t in enumerate(times) if k == 0 or t != times[k - 1]]
        if len(times) != 2:
            raise SystemExit(f"transfermarkt {tp}: linha sem os dois clubes ({times})")
        saida.append(_novo(_c(times[0], tp), _c(times[1], tp), int(res.group(2)), int(res.group(3)), data, "transfermarkt",
                           f"transfermarkt:{res.group(1)}", rodada=rodada))
    return saida


# a súmula do transfermarkt ("spielbericht"): os gols ("sb-tore") e os cartões ("sb-karten"), de 2020 em diante (as
# súmulas de 2017 a 2019 vêm sem os lances). O minuto vem num sprite: "background-position: -Xpx -Ypx" é o minuto
# 10 * (Y / 36) + X / 36 + 1; o acréscimo, quando há, é o texto do sprite ("+3"). (O mesmo leitor do phi-1 e do tpe-1.)
def _minuto(bloco: str) -> tuple[int | None, int | None]:
    m = re.search(r'sb-sprite-uhr-klein" style="background-position:\s*-?(\d+)px\s+-?(\d+)px;">\s*([^<]*?)\s*<', bloco)
    if not m:
        return None, None
    mi = 10 * (int(m.group(2)) // 36) + int(m.group(1)) // 36 + 1
    ac = re.search(r"\+\s*(\d+)", html.unescape(m.group(3)))
    return mi, int(ac.group(1)) if ac else None


def sumula_tm(pagina: str) -> dict:
    """{"placar": "6:1", "gols": [{"lado": "m"|"v" (quem ganhou o gol), "jogador", "minuto", "acrescimo", "tipo"}],
    "cartoes": [{"lado", "jogador", "minuto", "acrescimo", "cor"}]} de uma súmula do transfermarkt. O lado do gol sai
    do placar parcial ("1:0", "1:1"), que vale também para o gol contra."""
    saida = {"placar": None, "gols": [], "cartoes": []}
    pl = re.search(r'sb-endstand">\s*(\d+:\d+)', pagina)
    saida["placar"] = pl.group(1) if pl else None
    secoes = {k: re.search(rf'id="sb-{k}">(.*?)</ul>', pagina, re.S) for k in ("tore", "karten")}
    antes = (0, 0)
    for li in re.findall(r'<li class="sb-aktion-(?:heim|gast)">(.*?)</li>', secoes["tore"].group(1) if secoes["tore"] else "", re.S):
        parcial = re.search(r'sb-aktion-spielstand"><b>(\d+):(\d+)</b>', li)
        jog = re.search(r'sb-aktion-aktion">\s*<a title="([^"]+)"', li)
        if not parcial or not jog:
            raise ValueError("gol sem placar parcial ou sem o autor")
        agora = (int(parcial.group(1)), int(parcial.group(2)))
        lado = "m" if agora[0] == antes[0] + 1 and agora[1] == antes[1] else "v" if agora == (antes[0], antes[1] + 1) else None
        if lado is None:
            raise ValueError(f"placar parcial fora de ordem: {antes} -> {agora}")
        antes = agora
        texto = re.sub(r"<[^>]+>", " ", li.split('sb-aktion-aktion">', 1)[1])
        tipo = "contra" if re.search(r"(?i)own[- ]goal", texto) else "penalti" if re.search(r"(?i)penalty", texto) else "normal"
        mi, ac = _minuto(li)
        saida["gols"].append({"lado": lado, "jogador": html.unescape(jog.group(1)), "minuto": mi, "acrescimo": ac,
                              "tipo": tipo})
    for cls, li in re.findall(r'<li class="sb-aktion-(heim|gast)">(.*?)</li>', secoes["karten"].group(1) if secoes["karten"] else "", re.S):
        jog = re.search(r'sb-aktion-aktion">\s*<a title="([^"]+)"', li)
        cor = re.search(r'sb-sprite sb-(gelbrot|gelb|rot)\b', li)
        if not jog or not cor:
            continue
        mi, ac = _minuto(li)
        saida["cartoes"].append({"lado": "m" if cls == "heim" else "v", "jogador": html.unescape(jog.group(1)), "minuto": mi,
                                 "acrescimo": ac, "cor": "amarelo" if cor.group(1) == "gelb" else "vermelho"})
    return saida


def sumulas_tm(tp: str) -> dict[str, dict]:
    """As súmulas do transfermarkt da temporada (baixar_transfermarkt.py): {id do jogo no transfermarkt: sumula_tm}."""
    arq = DADOS / "transfermarkt" / f"sumulas_{TRANSFERMARKT.get(tp, 0)}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}


# clubes com todos os jogos anulados que a página não marca um a um
ANULADOS: dict = {}
DESEMPATE = re.compile(r"(?i)^championship play-?off")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings|stage))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_tjk.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ahmad Radi 3. Att: 5,000]" -> (5000, "[Ahmad Radi 3]")."""
    # o número sem o ponto final ("Att: 500. In Hisor": o ". In Hisor" fica, e autores() corta a cidade)
    m = re.search(r"[;,.]?\s*att\s*:\s*(\d[\d,.]*\d|\d)", autores or "", flags=re.I)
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
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           derrota_dupla=j.get("dupla", False), marca_data=j.get("marca_data") or {},
                           esp=j.get("esp"), marca_resultado=j.get("marca_resultado"),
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
                               awd=x.get("awd", False), cruzada=True,
                               vencedor={"m": x["m"], "v": x["v"]}.get(x.get("vencedor") or ""),
                               sem_placar=x.get("gm") is None))
    # os jogos dados que a página não lista um a um (explicacoes.DADOS_SEM_LISTA; nenhum por ora): um em cada mando contra cada adversário que está na tabela final, sem a data
    d = DADOS_SEM_LISTA.get(tp)
    if d and not todos:
        for x in rsssf_tabelas(tp)[0]:
            if x["clube"] == d["clube"]:
                continue
            for m, v in ((d["clube"], x["clube"]), (x["clube"], d["clube"])):
                gm, gv = (d["contra"], d["pro"]) if v == d["clube"] else (d["pro"], d["contra"])
                saida.append(_novo(m, v, gm, gv, None, "RSSSF", fid, awd=True, obs_fonte=d["nota"],
                                   obs=[d["motivo"]], secao="(jogos dados)"))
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
    """O id da edição do ogol da temporada, pelo rótulo (baixar_ogol.ROTULO; 2014 tem dois ids: o que tem jogos)."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
           if e["rotulo"] == tp and e["jogos"]]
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
        # Sem a hora do ogol (24/12/2026, como a uzb-1, UZB1-020): em 2011 ela vem em blocos (09:00 em agosto, 08:30 em
        # setembro, 07:00 de outubro a dezembro, na hora de Brasília, que muda com o horário de verão do Brasil) e não
        # bate em UTC com nenhum dos 103 jogos casados do Soccerway (que também só tem a hora-padrão: 13:00 na Europa
        # Central nos 107 jogos). O transfermarkt tem só 6 jogos, sem hora. Volta quando houver fonte com a hora local
        # conferida.
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=None, rodada=o.get("rodada"),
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
    """Os jogos das matrizes de resultados da Wikipédia (todas: 2011 tem duas, uma para os turnos 1 e 2 e outra para os
    turnos 3 e 4), sem a data. A casa com link de jogo dado ("Lebap credited with a forfeit") é jogo dado com o placar da
    casa; "Both credited with a forfeit" (2011, FK Aşgabat x Altyn Asyr) é a derrota dada aos dois, sem placar."""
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
