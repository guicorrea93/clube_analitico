"""Autores dos gols e público pelas páginas de rodada ("spieltag") do transfermarkt (pendências de fonte, 25/12/2026).

As páginas ficam em data/cache/tm-mas-1/spieltag_<saison_id>_<rodada>.html (fora do git). saison_id: 2015 = 2016, ...,
2022 = 2023 (a temporada de um ano é a do ano seguinte ao saison_id), 2024 = 2024/25 e 2025 = 2025/26 (importar.saison_tm).
O "Course of play" só existe de 2016 (saison 2015, em parte) em diante; antes a página só tem o placar. Baixadas com
coleta/comum-asia/baixar.py, uma página por rodada:
https://www.transfermarkt.com/malaysia-super-league/spieltag/wettbewerb/MYS1/saison_id/<s>/spieltag/<n>.

Cada jogo da página traz: os dois clubes, o placar, a data ("datum/AAAA-MM-DD"), o público (ícone "Attendance") e o
"Course of play": uma linha por lance, com o ícone ("Minute 45: Goal", "Penalty goal", "Own goal", "Red card",
"Second yellow card", "Missed penalty"), o minuto com o acréscimo ("45+1'"), o placar depois do gol ("2:0") e o
jogador. O lado do gol sai do placar depois do lance (o gol contra fica com o clube que ganhou o gol, como no resto do
pacote). Os amarelos não aparecem na página: os cartões ficam de fora. Leitor copiado da Tailândia
(coleta/tha-1/tm_rodadas.py).

calendario(s) lê a página "gesamtspielplan" (data/cache/tm-mas-1/<saison_id>.html), baixada à parte: saison 2004
(2005) e 2011 (2012).

`python coleta/mas-1/tm_rodadas.py baixar [saison_id ...]` baixa as páginas (sem argumento: 2015 a 2025);
`python coleta/mas-1/tm_rodadas.py` grava data/coleta/mas-1/transfermarkt/rodadas_<saison_id>.json (vai para o git):
[{"rodada", "data", "m", "v", "gm", "gv", "publico", "id", "gols": [[lado, jogador, minuto, acrescimo, tipo]]}].
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "tm-mas-1"
SAIDA = RAIZ / "data" / "coleta" / "mas-1" / "transfermarkt"
SAISONS = list(range(2015, 2023)) + [2024, 2025]
URL = "https://www.transfermarkt.com/malaysia-super-league/spieltag/wettbewerb/MYS1/saison_id/{s}/spieltag/{r}"
TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Own goal": "contra"}


def _lance(tr: str) -> dict | None:
    m = re.search(r'title="Minute \d+: ([^"]+)"', tr)
    if not m:
        return None
    mi = re.search(r">\s*(\d+)(?:\+(\d+))?'\s*<", tr)
    pl = re.search(r'<a title="([^"]+)" href="[^"]*/profil/spieler/', tr)
    placar = re.search(r'class="zentriert hauptlink">\s*(\d+):(\d+)\s*<', tr)
    return {"tipo": m.group(1), "minuto": int(mi.group(1)) if mi else None,
            "acrescimo": int(mi.group(2)) if mi and mi.group(2) else None,
            "jogador": html.unescape(pl.group(1)) if pl else "", "placar": (int(placar.group(1)), int(placar.group(2)))
            if placar else None}


def ler(texto: str, rodada: int) -> list[dict]:
    jogos = []
    for bloco in texto.split('<tr class="table-grosse-schrift">')[1:]:
        cab = bloco.split("</tr>", 1)[0]
        times = re.findall(r'<a title="([^"]+)" href="[^"]*/spielplan/verein/', cab)
        res = re.search(r'/spielbericht/(\d+)"><span class="matchresult[^"]*">\s*(\d+):(\d+)\s*<', cab)
        if len(times) < 2 or not res:
            continue
        fim = bloco.find('<div class="box"')   # o bloco do jogo acaba na caixa do próximo
        corpo = bloco if fim < 0 else bloco[:fim]
        d = re.search(r"datum/(\d{4}-\d{2}-\d{2})", corpo)
        pub = re.search(r'icon-zuschauer-zahl"[^>]*>&nbsp;</span>\s*([\d.]+)', corpo)
        gols, placar = [], (0, 0)
        for tr in re.findall(r'<tr class="no-border spieltagsansicht-aktionen">(.*?)</tr>', corpo, re.S):
            x = _lance(tr)
            if not x or x["tipo"] not in TIPO or not x["placar"]:
                continue
            lado = "m" if x["placar"][0] > placar[0] else "v"
            placar = x["placar"]
            gols.append([lado, x["jogador"], x["minuto"], x["acrescimo"], TIPO[x["tipo"]]])
        jogos.append({"rodada": rodada, "data": d.group(1) if d else None, "m": html.unescape(times[0]),
                      "v": html.unescape(times[-1]), "gm": int(res.group(2)), "gv": int(res.group(3)),
                      "publico": int(pub.group(1).replace(".", "")) if pub else None, "id": res.group(1),
                      "gols": gols})
    return jogos


def calendario(s: int) -> list[dict]:
    """[{data, m, v, gm, gv, rodada}] da página "gesamtspielplan" (data/cache/tm-mas-1/<saison_id>.html; o formato antigo,
    de 2003 a 2012; leitor copiado da revisão, revisao/MAS1/tm.py). Usada em 2005 (saison 2004, conferência do mando) e
    2012 (saison 2011, a data dos jogos)."""
    arq = CACHE / f"{s}.html"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8", errors="replace")
    saida = []
    for bloco in re.split(r'<div class="content-box-headline">', t)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        mr = re.match(r"(\d+)\.Matchday", m.group(1).strip() if m else "")
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'href="/[^"]*/index/spielbericht/\d+">\s*(\d+):(\d+)\s*</a>', tr)
            if casa and fora and res:
                saida.append({"data": data, "m": html.unescape(casa[0]), "v": html.unescape(fora[0]), "gm": int(res.group(1)),
                              "gv": int(res.group(2)), "rodada": int(mr.group(1)) if mr else None})
    return saida


def rodadas(texto: str) -> list[int]:
    m = re.search(r'<select name="spieltag".*?</select>', texto, re.S)
    return [int(x) for x in re.findall(r'value="(\d+)"', m.group(0))] if m else []


def baixar(saisons: list[int]) -> None:
    sys.path.insert(0, str(AQUI.parent / "comum-asia"))
    from baixar import pegar
    for s in saisons:
        p1 = pegar(URL.format(s=s, r=1), CACHE / f"spieltag_{s}_1.html", espera=2.5).decode("utf-8", "replace")
        rs = rodadas(p1)
        for r in rs[1:]:
            pegar(URL.format(s=s, r=r), CACHE / f"spieltag_{s}_{r}.html", espera=2.5)
        print(s, len(rs), "rodadas", flush=True)


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    for s in SAISONS:
        js = []
        for arq in sorted(CACHE.glob(f"spieltag_{s}_*.html")):
            js += ler(arq.read_text(encoding="utf-8", errors="replace"), int(arq.stem.rsplit("_", 1)[1]))
        fecham = sum(1 for j in js if len(j["gols"]) == j["gm"] + j["gv"]
                     and sum(1 for g in j["gols"] if g[0] == "m") == j["gm"])
        (SAIDA / f"rodadas_{s}.json").write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")),
                                                 encoding="utf-8")
        print(s, len(js), "jogos;", fecham, "com os gols somando o placar")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["baixar"]:
        baixar([int(a) for a in sys.argv[2:]] or SAISONS)
    else:
        main()
