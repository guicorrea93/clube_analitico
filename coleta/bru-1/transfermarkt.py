"""O transfermarkt da liga do Brunei (competição BSL1), para os autores dos gols de 2025/26 (revisão de 02/01/2027,
BRU1-003: nenhuma das fontes baixadas tinha os autores das temporadas recentes; o transfermarkt tem a súmula dos 66 jogos
de 2025/26, com os gols e os cartões; a de 2024/25 não serve: o transfermarkt tem só 15 artilheiros, 3 gols o maior).

- calendario(tp): os jogos do calendário ("gesamtspielplan", data/coleta/bru-1/transfermarkt/gesamtspielplan_BSL1_AAAA.html,
  AAAA = o ano de início): a rodada ("N.Matchday"), a data, os dois clubes, o placar ("1:3") e o id da súmula.
- sumula(pagina): os gols ("sb-tore") e os cartões ("sb-karten") de uma súmula ("spielbericht"); o mesmo leitor do
  tjk-1, do phi-1 e do tpe-1.
- sumulas(tp): as súmulas lidas (baixar_transfermarkt.py), guardadas só com os gols e os cartões em
  sumulas_BSL1_AAAA.json: {id da súmula: sumula}.

Uso: python coleta/bru-1/transfermarkt.py   (baixa as súmulas que faltam, 1 a cada 2 s, e continua de onde parou)
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bru import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bru-1" / "transfermarkt"
# temporada -> o saison_id do transfermarkt (o ano de início)
SAISON = {"2025/26": 2025}
URL_SUMULA = "https://www.transfermarkt.com/x/index/spielbericht/{}"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}


def calendario(tp: str) -> list[dict]:
    arq = PASTA / f"gesamtspielplan_BSL1_{SAISON.get(tp, 0)}.html"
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
        res = re.search(r'spielbericht/(\d+)">\s*(\d+):(\d+)\s*</a>', m.group(3))
        if not res:
            continue
        times = [html.unescape(t) for t in re.findall(r'<a title="([^"]+)" href="/[^"]+/spielplan/verein/\d+', m.group(3))]
        times = [t for k, t in enumerate(times) if k == 0 or t != times[k - 1]]
        if len(times) != 2 or not all(clube(t, tp) for t in times):
            raise SystemExit(f"transfermarkt {tp}: linha sem os dois clubes ({times})")
        saida.append({"id": res.group(1), "rodada": rodada, "data": data, "mandante": clube(times[0], tp),
                      "visitante": clube(times[1], tp), "gm": int(res.group(2)), "gv": int(res.group(3))})
    return saida


def _minuto(bloco: str) -> tuple[int | None, int | None]:
    """O minuto vem num sprite: "background-position: -Xpx -Ypx" é o minuto 10 * (Y / 36) + X / 36 + 1; o acréscimo,
    quando há, é o texto do sprite ("+3")."""
    m = re.search(r'sb-sprite-uhr-klein" style="background-position:\s*-?(\d+)px\s+-?(\d+)px;">\s*([^<]*?)\s*<', bloco)
    if not m:
        return None, None
    mi = 10 * (int(m.group(2)) // 36) + int(m.group(1)) // 36 + 1
    ac = re.search(r"\+\s*(\d+)", html.unescape(m.group(3)))
    return mi, int(ac.group(1)) if ac else None


def sumula(pagina: str) -> dict:
    """{"placar": "6:1", "gols": [{"lado": "m"|"v" (quem ganhou o gol), "jogador", "minuto", "acrescimo", "tipo"}],
    "cartoes": [{"lado", "jogador", "minuto", "acrescimo", "cor"}]}. O lado do gol sai do placar parcial ("1:0", "1:1"),
    que vale também para o gol contra."""
    saida = {"placar": None, "gols": [], "cartoes": []}
    pl = re.search(r'sb-endstand">\s*(\d+:\d+)', pagina)
    saida["placar"] = pl.group(1) if pl else None
    secoes = {k: re.search(rf'id="sb-{k}">(.*?)</ul>', pagina, re.S) for k in ("tore", "karten")}
    antes = (0, 0)
    for li in re.findall(r'<li class="sb-aktion-(?:heim|gast)">(.*?)</li>', secoes["tore"].group(1) if secoes["tore"] else "", re.S):
        parcial = re.search(r'sb-aktion-spielstand"><b>(\d+):(\d+)</b>', li)
        jog = re.search(r'sb-aktion-aktion">\s*<a title="([^"]+)"', li)
        if not parcial or not jog:
            saida["erro"] = "gol sem placar parcial ou sem o autor"
            return saida
        agora = (int(parcial.group(1)), int(parcial.group(2)))
        lado = "m" if agora == (antes[0] + 1, antes[1]) else "v" if agora == (antes[0], antes[1] + 1) else None
        if lado is None:
            saida["erro"] = f"placar parcial fora de ordem: {antes} -> {agora}"
            return saida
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


def sumulas(tp: str) -> dict[str, dict]:
    arq = PASTA / f"sumulas_BSL1_{SAISON.get(tp, 0)}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}


def _pegar(url: str) -> bytes:
    for t in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return r.read()
        except Exception:   # noqa: BLE001 (429 ou rede: espera e tenta de novo)
            if t == 4:
                raise
            time.sleep(10 * (t + 1))
    return b""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for tp, s in SAISON.items():
        arq = PASTA / f"sumulas_BSL1_{s}.json"
        feitas = sumulas(tp)
        for j in calendario(tp):
            if j["id"] in feitas:
                continue
            feitas[j["id"]] = sumula(_pegar(URL_SUMULA.format(j["id"])).decode("utf-8", errors="replace"))
            arq.write_text(json.dumps(feitas, ensure_ascii=False, indent=0), encoding="utf-8")
            time.sleep(2)
        print(tp, arq.name, len(feitas), "súmulas", sum(len(x["gols"]) for x in feitas.values()), "gols", flush=True)
