"""Jogos e tabelas de cada fonte da PFL, já com o nome de exibição dos clubes (clubes_phi.py). A temporada é a da lista
de campeões da RSSSF ("2017", "2022/23").

- rsssf_jogos(tp, p): os jogos do trecho da PFL na página da RSSSF (ler_rsssf.py; as copas, a Philippine Premier League
  de 2019 e a Final Series de 2024/25 ficam fora). O abandonado fica de fora e o "[replay]" entra, com a nota do
  abandonado; o não jogado com o placar presumido pela RSSSF (2019) entra como dado, com a nota;
- rsssf_tabelas(tp, p): as tabelas do trecho, em blocos (a última é a final), com as notas entre colchetes tiradas da
  observação;
- ogol(tp): jogos do calendário do ogol, com placar. O rótulo do seletor do ogol não é sempre a temporada da RSSSF
  ("2023" é a 2022/23 e "2026" é a 2025/26: OGOL_ROTULO); as edições de 2010 a 2016 do ogol são a UFL (fora);
- wiki_tabela(tp), wiki_tabelas(tp), wiki_resultados(tp): as tabelas e as matrizes de resultados do artigo da temporada
  na Wikipédia (wiki.py);
- transfermarkt(tp): jogos do calendário do transfermarkt (PFL1; baixar_transfermarkt.py), com a rodada e a data, só
  para conferir (pendências de 30/12/2026).
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_phi import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "phi-1"
# o rótulo do seletor do ogol -> a temporada da RSSSF (pelas datas dos jogos: o "2026" vai de 30/08/2025 a 30/05/2026)
OGOL_ROTULO = {"2023": "2022/23", "2026": "2025/26"}
# a temporada -> o saison_id do transfermarkt (o ano antes do fim da temporada: "2017" é o 2016, "2022/23" o 2022)
TRANSFERMARKT = {"2017": 2016, "2018": 2017, "2019": 2018, "2020": 2019, "2022/23": 2022, "2024": 2023, "2024/25": 2024,
                 "2025/26": 2025}


def transfermarkt(tp: str) -> list[dict]:
    """Jogos do calendário do transfermarkt ("gesamtspielplan"): a rodada ("N.Matchday"), a data, os dois clubes e o
    placar ("1:3"); sem a hora. Os jogos sem placar (adiados, não jogados) ficam de fora."""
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
# 10 * (Y / 36) + X / 36 + 1; o acréscimo, quando há, é o texto do sprite ("+3").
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


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_phi.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def _local(local: str | None) -> tuple[str | None, str]:
    """O estádio e a cidade que a RSSSF põe na data ("Rizal Memorial Stadium, Manila City"; "Biñan Football Stadium,
    Biñan, Laguna") ou no jogo ("[at Panaad Park and Stadium, Bacolod City]"): (estádio, cidade)."""
    if not local:
        return None, ""
    partes = [x.strip() for x in local.split(",")]
    cidade = partes[1] if len(partes) > 1 else ""
    cidade = {"Manila City": "Manila", "Bacolod City": "Bacolod"}.get(cidade, cidade)
    return partes[0], cidade


def rsssf_jogos(tp: str, p: dict | None = None) -> list[dict]:
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        estadio, cidade = _local(j.get("local"))
        x = _novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                  autores=j.get("autores", ""), obs_fonte=j["obs"], secao=j["secao"], bloco=j["bloco"],
                  awd=j.get("awd", False), campo=j.get("campo"), prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"])),
                  estadio=estadio, cidade=cidade)
        if j.get("nota_data"):
            x["obs"].append(j["nota_data"])
        if j.get("presumido"):
            x["obs"].append(f"não jogado: a RSSSF presume o {j['gm']}-{j['gv']} (\"{j['obs']}\"; não houve tabela oficial "
                            "depois de agosto de 2019), e a tabela da RSSSF e a da Wikipédia contam assim")
        if re.search(r"(?i)\breplay\b", j["obs"]):
            ab = next((a for a in p.get("abandonados", []) if (_c(a["mandante"], tp), _c(a["visitante"], tp)) == (m, v)), None)
            x["obs"].append("jogo de novo" + (f": o de {ab['data']} foi abandonado (RSSSF: \"{ab['obs']}\")" if ab else ""))
        if re.search(r"(?i)suspended|hosted", j["obs"]):   # 2024/25: "[match suspended at 0-0 in 15' ...]"
            if re.search(r"(?i)suspended.*finished the same (night|day)", j["obs"]) and j["data"]:
                # D-259 (recado da revisão de 30/12/2026): um jogo só, a data do início e a nota padrão
                d = j["data"]
                x["obs"].append(f"suspenso em {d[8:]}/{d[5:7]}/{d[:4]} e completado em {d[8:]}/{d[5:7]}/{d[:4]}")
            x["obs"].append("RSSSF: " + j["obs"].strip("[] "))
        saida.append(x)
    return saida


def _blocos(tabelas: list[dict]) -> list[list[dict]]:
    """As tabelas em blocos: um bloco novo quando a posição volta para trás ou a seção muda."""
    brutas: list[list[dict]] = []
    for x in tabelas:
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:   # o "-." fica na tabela de cima
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) <= ant or x["secao"] != brutas[-1][-1]["secao"]:
            brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str, p: dict | None = None) -> list[list[dict]]:
    p = p or ler_rsssf.pagina(tp)
    return [_com_clube(b, tp) for b in _blocos(p["tabelas"])]


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2018"; OGOL_ROTULO para as que o ogol rotula diferente)."""
    arq = DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return None
    eds = [e for e in json.loads(arq.read_text(encoding="utf-8")) if OGOL_ROTULO.get(e["rotulo"], e["rotulo"]) == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    """Os jogos com placar (todas as fases: "C" e "R1"... da liga, "SF" e "F" do mata-mata de 2017, "POff" e "POut" da
    segunda fase de 2025/26)."""
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], list[tuple[int, int]]]:
    return wiki.resultados(tp)
