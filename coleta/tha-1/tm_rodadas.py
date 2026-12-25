"""Autores dos gols e público pelas páginas de rodada ("spieltag") do transfermarkt (pendências de fonte, 25/12/2026).

As páginas ficam em data/cache/tm-tha-1/spieltag_<saison_id>_<rodada>.html (fora do git; saison_id = ano em que a
temporada começa: 2012 = 2013, ..., 2018 = 2019, 2020 = 2020/21, ..., 2025 = 2025/26; o transfermarkt não tem a liga
antes de 2013). Baixadas com coleta/comum-asia/baixar.py, uma página por rodada (415 páginas):
https://www.transfermarkt.com/thai-league/spieltag/wettbewerb/THA1/saison_id/<s>/spieltag/<n>.

Cada jogo da página traz: os dois clubes, o placar, a data ("datum/AAAA-MM-DD"), o público (ícone "Attendance") e o
"Course of play": uma linha por lance, com o ícone ("Minute 45: Goal", "Penalty goal", "Own goal", "Red card",
"Second yellow card", "Missed penalty"), o minuto com o acréscimo ("45+1'"), o placar depois do gol ("2:0") e o
jogador. O lado do gol sai do placar depois do lance (o gol contra fica com o clube que ganhou o gol, como no resto do
pacote); o do cartão, da coluna em que o jogador está. Os amarelos não aparecem na página: os cartões ficam de fora.

`python coleta/tha-1/tm_rodadas.py` grava data/coleta/tha-1/transfermarkt/rodadas_<saison_id>.json (vai para o git):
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
CACHE = RAIZ / "data" / "cache" / "tm-tha-1"
SAIDA = RAIZ / "data" / "coleta" / "tha-1" / "transfermarkt"
SAISONS = list(range(2012, 2019)) + list(range(2020, 2026))
TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Own goal": "contra"}


def _lance(tr: str) -> dict | None:
    m = re.search(r'title="Minute \d+: ([^"]+)"', tr)
    if not m:
        return None
    tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
    mi = re.search(r">\s*(\d+)(?:\+(\d+))?'\s*<", tr)
    pl = re.search(r'<a title="([^"]+)" href="[^"]*/profil/spieler/', tr)
    placar = re.search(r'class="zentriert hauptlink">\s*(\d+):(\d+)\s*<', tr)
    lado = "m" if tds and "profil/spieler" in tds[0] else "v"
    return {"tipo": m.group(1), "minuto": int(mi.group(1)) if mi else None,
            "acrescimo": int(mi.group(2)) if mi and mi.group(2) else None,
            "jogador": html.unescape(pl.group(1)) if pl else "", "placar": (int(placar.group(1)), int(placar.group(2)))
            if placar else None, "lado": lado}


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
    main()
