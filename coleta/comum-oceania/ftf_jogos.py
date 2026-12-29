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

import csv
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
    gols, legivel = [], True
    for bloco in re.split(r'(?=<div class="d-flex gradient)', crono):
        if "BUT !" not in bloco:
            continue
        # "90'+4&#039;": o acréscimo vem depois do apóstrofo (revisão de 26/12/2026, RC5-248); acima de 20 é erro de digitação
        # da FTF ("56'+93'", "45'+45'"): fica só o minuto
        mi = re.search(r'<p class="text-center h5 m-0">\s*(\d{1,3})\s*(?:\'|&#0?39;)?\s*(?:\+\s*(\d{1,3}))?', bloco)
        mh = re.search(r'<h4 class="fw-normal">(.*?)</h4>', bloco, re.S)
        mp = re.search(r'<p class="m-0 mt-4">(.*?)</p>', bloco, re.S)
        placar = _limpo(mh.group(1)) if mh else ""
        # o placar com "-1" ("AS TEFANA -1 - 1 AS T.TAHITI", erro da FTF) ou o gol que não dá para ler: a cronologia não
        # fecha (RC5-246: antes o gol era pulado e o seguinte, que só desfazia o -1, ia para o outro lado)
        ms = re.search(r"\s(-?\d+)\s*-\s*(-?\d+)\s", f" {placar} ")
        ma = re.match(r"(.*?)\s+marque\b(.*)$", _limpo(mp.group(1))) if mp else None
        if not (mi and ms and ma) or int(ms.group(1)) < 0 or int(ms.group(2)) < 0:
            legivel = False
            break
        ac = int(mi.group(2)) if mi.group(2) and int(mi.group(2)) <= 20 else None
        resto = ma.group(2).lower()
        tipo = "contra" if "contre son camp" in resto else "penalti" if "penalty" in resto or "pénalty" in resto else "normal"
        gols.append([int(mi.group(1)), ac, (int(ms.group(1)), int(ms.group(2))), ma.group(1).strip(), tipo])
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
    if not legivel or (out is not None and (gm is None or ant != (gm, gv))):
        out = None
    # 2ª conferência: o resumo do topo da página lista os autores de cada time ("Équipe 1 - goals"; o gol contra no time que
    # ganhou o gol); o gol que a cronologia dá a um lado e o resumo põe no outro deixa o jogo sem os gols (revisão de 26/12/2026, RC5-246:
    # tah-2 2019/20 Tefana B 3-1 Papara, Aussillous 15' do Papara na cronologia e do Tefana no resumo)
    if out:
        resumo = {}
        for lado, a, b in (("m", "Équipe 1 - goals", "Équipe 2 - goals"), ("v", "Équipe 2 - goals", "</section>")):
            i1 = t.find(a)
            i2 = t.find(b, i1 + 1) if i1 >= 0 else -1
            trecho = t[i1:i2] if i2 > i1 else ""
            # time 1: "Nome<span class="ms-3">15'</span>"; time 2: "<span class="me-3">29'</span>Nome"
            pares = re.findall(r'<p class="m-0">([^<]*?)<span class="ms-3">\s*(\d{1,3})', trecho) + \
                [(b, a) for a, b in re.findall(r'<p class="m-0"><span class="me-3">\s*(\d{1,3})[^<]*</span>([^<]*)</p>', trecho)]
            for jog, mn in pares:
                resumo.setdefault((_limpo(jog), int(mn)), set()).add(lado)
        if resumo and any((jog, mi) in resumo and lado not in resumo[(jog, mi)] for mi, ac, lado, jog, tipo in out):
            out = None
    return {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "data": data, "gols": out}


def _parte(p: str) -> str:
    if not p:
        return p
    if (p.isupper() and len(p) > 1) or any(c.isupper() for c in p[1:]):
        return p.capitalize()           # "TEHAU" -> "Tehau"; "GaËl" -> "Gaël"
    return p[0].upper() + p[1:]         # "Jean-yves" -> "Jean-Yves"


def nome(jog: str) -> str:
    """"Heiarii HUAATUA" -> "Heiarii Huaatua"; "Punua Teriihaoa-hanere TETUAITEROI" -> "Punua Teriihaoa-Hanere Tetuaiteroi";
    sem o "(j)" da FTF ("Alvin (j) TEHAU" -> "Alvin Tehau", como na RSSSF) e com o hífen junto ("Rainui Alexis TZE - YU" ->
    "Rainui Alexis Tze-Yu") (revisão de 26/12/2026, RC5-249). A ficha desativada da FTF ("Ne Pas Utilisé", "Teiki Ne Pas
    Utilisé") não é nome: o gol fica sem autor, "" (revisão de 29/12/2026, RC5-383)."""
    if re.search(r"\bne\s+pas\s+utilis", _chave(jog)):
        return ""
    jog = re.sub(r"\s*-\s*", "-", re.sub(r"\(\s*j\s*\)", " ", jog, flags=re.I)).strip("- ")
    return " ".join("-".join(_parte(p) for p in w.split("-")) for w in jog.split())


def _chave(n: str) -> str:
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", n) if unicodedata.category(c) != "Mn")
    return " ".join(s.lower().replace("-", " ").split())


TAITI = ("tah-1", "tah-2", "tah-copa")
# abreviações da RSSSF que a comparação sem acento, hífen e espaço não pega (revisão de 29/12/2026, RC5-425): o mesmo
# jogador pelo clube e pelos anos
GRAFIAS = {"M.Nui Teata": "Maire Nui Teata"}


def unificar(linhas: list[list], i_jog: int, i_fonte: int, slug: str = "") -> int:
    """Uma grafia só por jogador: o nome que, sem acento, sem hífen e sem espaço, é igual a um da RSSSF (ou de outra fonte
    que não a FTF) fica com a grafia dela ("Stephane Gelima" -> "Stéphane Gélima"; "Jean Claude Chang Koei Chang" ->
    "Jean-Claude Chang Koei Chang"; "Mairenui Teata" -> "Maire Nui Teata") (RC5-249). Revisão de 29/12/2026 (RC5-384): a
    referência é a mesma nas três ligas do Taiti (os nomes da RSSSF dos outros pacotes de TAITI entram também, pelo gols.csv,
    que só a FTF muda), e com duas grafias na RSSSF ("Hiashi Kake" 1, "Hiashi Kaké" 2) fica a mais usada (no empate, a de
    mais acentos e hífens). Devolve quantas linhas mudaram."""
    from collections import Counter, defaultdict
    conta: dict[str, Counter] = defaultdict(Counter)
    for r in linhas:
        if r[i_fonte] != "FTF" and r[i_jog]:
            conta[_chave(r[i_jog]).replace(" ", "")][r[i_jog]] += 1
    for s in TAITI if slug in TAITI else ():
        arq = RAIZ / "data" / "coleta" / s / "pacote" / "gols.csv"
        if s == slug or not arq.exists():
            continue
        with open(arq, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["fonte"] != "FTF" and r["jogador"]:
                    conta[_chave(r["jogador"]).replace(" ", "")][r["jogador"]] += 1
    ref = {k: max(c, key=lambda n: (c[n], sum(not x.isascii() or x == "-" for x in n), n)) for k, c in conta.items()}
    n = 0
    for r in linhas:
        if slug in TAITI and r[i_jog] in GRAFIAS:
            r[i_jog], n = GRAFIAS[r[i_jog]], n + 1
        if r[i_jog] and (o := ref.get(_chave(r[i_jog]).replace(" ", ""))) and o != r[i_jog]:
            r[i_jog], n = o, n + 1
    return n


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
    da FTF ("2016-2017"), que o arquivo do resumo tem no nome. O 4º elemento: {"data": a da FTF, "mesmo_mando": bool}.

    Revisão de 26/12/2026 (RC5-245): casa contra todos os jogos da FTF, também os de cronologia que não fecha (que só
    depois ficam sem os gols), e o de mando trocado só com a data a até 3 dias (antes o Manu-Ura 0-8 Mira de 21/09/2024,
    de cronologia que não fecha, levou os gols do Mira 8-0 Manu-Ura de 21/12)."""
    if gm is None or gv is None:
        return None
    cands = []
    for x in ftf:
        if (usados is not None and x["id"] in usados) or temporada not in x.get("arquivo", ""):
            continue
        cm, cv = clube(x["mandante"], ano), clube(x["visitante"], ano)
        if not cm or not cv or {cm, cv} != {m, v} or cm == cv:
            continue
        mesmo = cm == m
        if ((x["gm"], x["gv"]) if mesmo else (x["gv"], x["gm"])) != (gm, gv):
            continue
        if not mesmo and data and x["data"] and abs(_dias(data, x["data"])) > 3:
            continue
        cands.append((x, mesmo))
    if len(cands) > 1:
        cands = [c for c in cands if c[1]] or cands
    if len(cands) > 1 and data:
        cands = [c for c in cands if c[0]["data"] == data] or cands
    if len(cands) != 1:
        return None
    x, mesmo = cands[0]
    if usados is not None:
        usados.add(x["id"])
    if x.get("gols") is None:
        return None
    lados = {"m": [], "v": []}
    for mi, ac, lado, jog, tipo in x["gols"]:
        lados[lado if mesmo else ("v" if lado == "m" else "m")].append((nome(jog), mi, ac, tipo))
    return x["id"], lados["m"], lados["v"], {"data": x["data"], "mesmo_mando": mesmo}


def seguir_ftf(j, info: dict, obs: list) -> None:
    """O jogo do pacote (da RSSSF) casado com a página da FTF segue a FTF, a organizadora, no mando e na data, com a da
    RSSSF na observação (revisão de 26/12/2026, RC5-251). Mando trocado: j.troca_mando = True (quem grava a linha troca os
    clubes e o placar; os pênaltis já vão trocados). Sem data na RSSSF (ou só o intervalo, D-228): a data da FTF."""
    if not info["mesmo_mando"]:
        j.troca_mando = True
        j.pen_m, j.pen_v = j.pen_v, j.pen_m
        obs.append(f"mando da FTF (página do jogo); a RSSSF dá {j.mandante} x {j.visitante}")
    d = info.get("data")
    if not d or d == j.data:
        return
    if j.data:
        obs.append(f"data da FTF (a RSSSF dá {j.data[8:10]}/{j.data[5:7]}/{j.data[:4]})")
    else:
        k = next((i for i, o in enumerate(obs) if o.startswith("data entre")), None)
        if k is not None:
            # o texto da D-245 (revisão de 29/12/2026)
            obs[k] = obs[k].replace("(a página dá só o intervalo)", "(a página dá só o intervalo; dia da FTF)")
        else:
            obs.append("data da FTF (a RSSSF não dá o dia)")
    j.data = d


def _dias(a: str, b: str) -> int:
    from datetime import date
    return (date.fromisoformat(a) - date.fromisoformat(b)).days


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
