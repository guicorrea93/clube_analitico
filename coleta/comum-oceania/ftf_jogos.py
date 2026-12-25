"""Páginas de jogo da FTF (tps.ftf.pf/games/<id>/, aberto sem login): os gols da cronologia, com o minuto, o autor e o lado
(revisão de 25/12/2026: os autores dos gols do Taiti, tah-1, tah-2 e tah-copa, de 2015/16 em diante).

A página do jogo traz, na aba "Chronologie", cada gol ("BUT !") com o minuto, o placar depois do gol ("AS O.M 2 - 0 AS
EXCELSIOR") e o autor ("Orai PIOKOE marque !"; "... marque contre son camp !" = gol contra). O lado de cada gol sai da
mudança do placar; o gol contra fica com o time que ganhou o gol (como nos outros pacotes), com o nome de quem o fez.

As páginas (~80 KB cada) ficam no cache, data/cache/ftf-tah/<id>.html (fora do git); o resumo dos jogos de cada calendário
vai para data/coleta/<slug>/ftf/gols_<arquivo>.json, que os importadores leem:
[{id, mandante, visitante, gm, gv, data, gols: [[minuto, acréscimo, "m"/"v", jogador, tipo]]}], tipo normal/contra/penalti.

Uso (pelos baixadores): resumir(calendário .html, destino .json) baixa o que falta e grava o resumo.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from baixar import pegar

RAIZ = Path(__file__).resolve().parent.parent.parent
CACHE = RAIZ / "data" / "cache" / "ftf-tah"
BASE = "https://tps.ftf.pf/games/"
MESES = {"janvier": 1, "février": 2, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8,
         "aout": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12, "decembre": 12}


def _limpo(s: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def ids_do_calendario(arq: Path) -> list[str]:
    return list(dict.fromkeys(re.findall(r"/games/(\d+)/", arq.read_text(encoding="utf-8", errors="ignore"))))


def ler_jogo(arq: Path) -> dict | None:
    t = arq.read_text(encoding="utf-8", errors="ignore")
    mt = re.search(r"<title>(.*?)</title>", t, re.S)
    titulo = _limpo(mt.group(1)) if mt else ""
    # "COUPE DE POLYNESIE - T1: AS O.M - AS EXCELSIOR"
    mm = re.search(r":\s*(.+?)\s+-\s+(.+?)\s*$", titulo)
    if not mm:
        return None
    m, v = mm.group(1).strip(), mm.group(2).strip()
    md = re.search(r"(\d{1,2})\s+(janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[ûu]t|septembre|octobre|novembre|"
                   r"d[ée]cembre)\s+(\d{4})", _limpo(t), re.I)
    data = f"{md.group(3)}-{MESES[md.group(2).lower()]:02d}-{int(md.group(1)):02d}" if md else None
    i = t.find('id="nav-timeline"')
    crono = t[i:] if i >= 0 else ""
    gols = []
    for bloco in re.split(r'(?=<div class="d-flex gradient)', crono):
        if "BUT !" not in bloco:
            continue
        mi = re.search(r'<p class="text-center h5 m-0">\s*(\d{1,3})(?:\s*\+\s*(\d{1,2}))?\'', bloco)
        mh = re.search(r'<h4 class="fw-normal">(.*?)</h4>', bloco, re.S)
        mp = re.search(r'<p class="m-0 mt-4">(.*?)</p>', bloco, re.S)
        if not (mi and mh and mp):
            continue
        placar = _limpo(mh.group(1))
        ms = re.search(r"\s(\d+)\s*-\s*(\d+)\s", f" {placar} ")
        autor = _limpo(mp.group(1))
        ma = re.match(r"(.*?)\s+marque\b(.*)$", autor)
        if not ms or not ma:
            continue
        resto = ma.group(2).lower()
        tipo = "contra" if "contre son camp" in resto else "penalti" if "penalty" in resto or "pénalty" in resto else "normal"
        gols.append([int(mi.group(1)), int(mi.group(2)) if mi.group(2) else None, (int(ms.group(1)), int(ms.group(2))),
                     ma.group(1).strip(), tipo])
    # o placar do jogo: o do topo da página ("<!-- Score -->"); sem ele (jogo não disputado), o jogo fica sem placar
    msc = re.search(r"<!-- Score -->.*?<h1[^>]*>\s*(\d+)\s*<span[^>]*>\s*-\s*</span>\s*(\d+)", t, re.S)
    gm, gv = (int(msc.group(1)), int(msc.group(2))) if msc else (None, None)
    # o lado de cada gol: a mudança do placar (a cronologia vem do último para o primeiro). A cronologia que não fecha com o
    # placar (gol faltando, placar fora de ordem) fica sem os gols ("gols": None)
    gols.sort(key=lambda g: (sum(g[2]), g[0], g[1] or 0))
    out, ant = [], (0, 0)
    for mi, ac, (a, b), jog, tipo in gols:
        lado = "m" if (a, b) == (ant[0] + 1, ant[1]) else "v" if (a, b) == (ant[0], ant[1] + 1) else None
        if lado is None:
            out = None
            break
        out.append([mi, ac, lado, jog, tipo])
        ant = (a, b)
    if out is not None and (gm is None or ant != (gm, gv)):
        out = None
    return {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "data": data, "gols": out}


def nome(jog: str) -> str:
    """"Heiarii HUAATUA" -> "Heiarii Huaatua"; "Punua Teriihaoa-hanere TETUAITEROI" -> "... Tetuaiteroi"."""
    return " ".join("-".join(p.capitalize() if p.isupper() and len(p) > 1 else p for p in w.split("-")) for w in jog.split())


def carregar(pasta: Path) -> list[dict]:
    """Os resumos (gols_*.json) de uma pasta, com o nome do arquivo."""
    out = []
    for arq in sorted(pasta.glob("gols_*.json")):
        out += [{**x, "arquivo": arq.stem} for x in json.loads(arq.read_text(encoding="utf-8"))]
    return out


def casar(ftf: list[dict], clube, ano: int, m: str, v: str, gm: int | None, gv: int | None, data: str | None = None,
          usados: set | None = None, temporada: str = ""):
    """Os gols da FTF de um jogo do pacote: o jogo da FTF com o mesmo par de clubes (clube(nome, ano) traduz os nomes da FTF)
    e o mesmo placar; se há mais de um (ida e volta), o do mesmo mando e, depois, o da mesma data. Devolve
    (id, [(jogador, minuto, acréscimo, tipo)] do mandante, [...] do visitante) ou None. usados: ids já casados; temporada: a
    da FTF ("2016-2017"), que o arquivo do resumo tem no nome."""
    if gm is None or gv is None:
        return None
    cands = []
    for x in ftf:
        if x.get("gols") is None or (usados is not None and x["id"] in usados) or temporada not in x.get("arquivo", ""):
            continue
        cm, cv = clube(x["mandante"], ano), clube(x["visitante"], ano)
        if not cm or not cv or {cm, cv} != {m, v} or cm == cv:
            continue
        mesmo = cm == m
        if ((x["gm"], x["gv"]) if mesmo else (x["gv"], x["gm"])) != (gm, gv):
            continue
        cands.append((x, mesmo))
    if len(cands) > 1:
        cands = [c for c in cands if c[1]] or cands
    if len(cands) > 1 and data:
        cands = [c for c in cands if c[0]["data"] == data] or cands
    if len(cands) != 1:
        return None
    x, mesmo = cands[0]
    lados = {"m": [], "v": []}
    for mi, ac, lado, jog, tipo in x["gols"]:
        lados[lado if mesmo else ("v" if lado == "m" else "m")].append((nome(jog), mi, ac, tipo))
    if usados is not None:
        usados.add(x["id"])
    return x["id"], lados["m"], lados["v"]


def resumir(calendario: Path, destino: Path) -> tuple[int, int]:
    """Baixa as páginas dos jogos do calendário que faltam no cache e grava o resumo. Devolve (jogos, jogos com gols)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    out = []
    for gid in ids_do_calendario(calendario):
        arq = CACHE / f"{gid}.html"
        try:
            if pegar(f"{BASE}{gid}/", arq, espera=1.5, tentativas=3) is None:
                continue
        except Exception as e:  # noqa: BLE001 - página com erro do site (500): o jogo fica sem os gols da FTF
            print("   erro no jogo", gid, e, flush=True)
            continue
        j = ler_jogo(arq)
        if j:
            out.append({"id": gid, **j})
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    return len(out), sum(1 for j in out if j["gols"])
