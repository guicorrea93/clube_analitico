"""Baixa o arquivo do site da liga (qsl.qa, "Doha Bank Stars League Archive", 2008/09 em diante) para
data/coleta/qat-1/qsl/:
- arquivo_<fim>.json: de cada temporada, o campeão, a tabela final e os 20 primeiros artilheiros (a página
  doha-bank-stars-league-archive?id=<id da temporada>);
- jogos_<fim>.json: os jogos rodada a rodada (o pedido que a página faz, POST em /en/doha-bank-stars-league-filter com
  season e round): nº do jogo, data, hora local, mandante, placar, visitante, estádio, rodada. Só nas temporadas de
  JOGOS (as que a RSSSF não tem jogo a jogo).
<fim> = ano em que a temporada termina. Páginas em data/cache/qsl-qat-1/ (fora do git).

Pendência de fonte de 25/12/2026: 2ª fonte dos jogos de 2010/11 e 2011/12 (data do Al-Sadd x Al-Sailiya de 2010/11) e
os artilheiros oficiais. O "Match Summary" (um PDF por jogo, com os autores) não foi baixado: são 132 por temporada.

Uso: python coleta/qat-1/baixar_qsl.py
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import UA, pegar  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "qsl-qat-1"
PASTA = RAIZ / "data" / "coleta" / "qat-1" / "qsl"
BASE = "https://www.qsl.qa/en/"
JOGOS = (2011, 2012)


def _t(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def temporadas(pagina: str) -> dict[int, str]:
    """{fim: id} do seletor "Select Season" ('<option value="1055">2010/2011</option>')."""
    sel = re.search(r'js-qnb-archive-season-filtter">(.*?)</select>', pagina, re.S).group(1)
    return {int(b): i for i, a, b in re.findall(r'value="(\d+)">\s*(\d{4})/(\d{4})', sel)}


def rodadas(pagina: str) -> list[tuple[str, str]]:
    sel = re.search(r'js-qnb-archive-round">(.*?)</select>', pagina, re.S)
    return [(i, _t(n)) for i, n in re.findall(r'value="(\d+)">([^<]*)<', sel.group(1))] if sel else []


def jogos(h: str, rodada: str) -> list[dict]:
    saida = []
    for tr in re.findall(r"<tr>(.*?)</tr>", h, re.S):
        d = re.search(r'table__date__round">\s*<span>(\d+)</span>\s*<p>\s*(\d\d)/(\d\d)/(\d\d)\s*(?:<br>\s*(\d\d:\d\d))?', tr)
        times = re.findall(r'table__result__team">.*?<span>([^<]+)</span>', tr, re.S)
        pl = re.search(r'table__result__points">\s*(\d+)\s*-\s*(\d+)', tr)
        est = re.search(r'order-stadium">.*?<span[^>]*>([^<]*)</span>', tr, re.S)
        if d and len(times) == 2:
            saida.append({"n": int(d.group(1)), "data": f"20{d.group(4)}-{d.group(3)}-{d.group(2)}", "hora": d.group(5),
                          "mandante": _t(times[0]), "visitante": _t(times[1]),
                          "gm": int(pl.group(1)) if pl else None, "gv": int(pl.group(2)) if pl else None,
                          "estadio": _t(est.group(1)) if est else "", "rodada": rodada})
    return saida


def arquivo(pagina: str) -> dict:
    x = _t(re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", pagina))
    campeao = re.search(r"Winner - (.+?) Top Scorer", x)
    tab = re.search(r"Standings Pos\. Club Matches Win Lose Draw GF GA GD Points (.*?)(?: Top Scorers|$)", x)
    linhas = re.findall(r"(\d\d) (.+?) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (-?\d+) (\d+)(?= \d\d |\s|$)", tab.group(1)) if tab else []
    i = pagina.find("Top Scorers</h2>")
    corpo = pagina[i:pagina.find("</tbody>", i)] if i >= 0 else ""
    art = []
    for tr in re.findall(r"<tr>(.*?)</tr>", corpo, re.S):
        tds = [_t(td) for td in re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) == 5 and tds[4].isdigit():
            art.append({"pos": int(tds[0]), "jogador": tds[1], "clube": tds[2], "gols": int(tds[4])})
    return {"campeao": campeao.group(1) if campeao else None,
            "tabela": [{"pos": int(p), "clube": c, "jogos": int(j), "v": int(v), "d": int(d), "e": int(e), "gp": int(gp),
                        "gc": int(gc), "pontos": int(pt)} for p, c, j, v, d, e, gp, gc, _, pt in linhas],
            "artilheiros": art}


def post(season: str, rodada: str, destino: Path) -> dict:
    if destino.exists():
        return json.loads(destino.read_text(encoding="utf-8"))
    dados = urllib.parse.urlencode({"season": season, "round": rodada}).encode()
    req = urllib.request.Request(BASE + "doha-bank-stars-league-filter", data=dados,
                                 headers=dict(UA, **{"X-Requested-With": "XMLHttpRequest"}))
    time.sleep(2.0)
    with urllib.request.urlopen(req, timeout=45) as r:
        b = r.read()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(b)
    return json.loads(b)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    p0 = pegar(BASE + "doha-bank-stars-league-archive", CACHE / "doha-bank-stars-league-archive.html").decode("utf-8")
    for fim, sid in sorted(temporadas(p0).items()):
        p = pegar(BASE + f"doha-bank-stars-league-archive?id={sid}", CACHE / f"archive_{sid}.html", espera=2.0).decode("utf-8")
        a = arquivo(p)
        (PASTA / f"arquivo_{fim}.json").write_text(json.dumps(a, ensure_ascii=False, indent=0), encoding="utf-8")
        msg = f"{fim} id {sid}: campeão {a['campeao']}, tabela {len(a['tabela'])} clubes"
        if fim in JOGOS:
            js = []
            for rid, nome in rodadas(p):
                js += jogos(post(sid, rid, CACHE / f"semana_{sid}_{rid}.json")["html"], nome)
            (PASTA / f"jogos_{fim}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
            msg += f", {len(js)} jogos"
        print(msg, flush=True)
