"""Baixa as rodadas ("spieltag") da A-League no transfermarkt (AUS1) e grava, de cada jogo, a data, a hora, o placar,
o público e os autores dos gols, em data/coleta/aus-1/transfermarkt/rodadas_<saison_id>.json (saison_id = ano em que a
temporada começa: 2005 é 2005/06; o transfermarkt não tem a NSL).

Pendências de fonte de 25/12/2026 (autores dos gols e público da A-League, que a RSSSF e o ogol não têm). A ideia é a
de coleta/ksa-1/baixar_tm_gols.py e coleta/tha-1/tm_rodadas.py. A página de cada rodada traz, por jogo: os dois clubes,
o placar, a data ("datum/AAAA-MM-DD") e a hora (a da Alemanha, "11:30 AM"), o árbitro, o público (ícone
"Attendance") e o "Course of play": cada gol com o jogador, o minuto ("90+1'"), o tipo (título do ícone: "Goal",
"Penalty goal", "Own goal") e o placar depois do gol ("2:1"), que diz de que lado foi o gol (também no gol contra).
Os cartões amarelos não aparecem na página: os cartões ficam de fora. A página não tem o estádio.

As páginas ficam em data/cache/tm-aus-1/spieltag_<saison_id>_<rodada>.html (fora do git), baixadas com
coleta/comum-asia/baixar.py (2 s entre pedidos). As rodadas são as da fase regular; a fase final é outra competição no
transfermarkt (AUSF, "A-League Men Finals Series"), numa página só (finais_<saison_id>_1.html), com rodada 0 no json. O importar.py só usa o jogo quando os gols do transfermarkt somam o placar do pacote,
lado a lado (importar.dados_tm).

Uso: python coleta/aus-1/baixar_tm.py [saison_id ...]   (sem argumento: 2005 a 2025)
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "tm-aus-1"
PASTA = RAIZ / "data" / "coleta" / "aus-1" / "transfermarkt"
URL = "https://www.transfermarkt.com/a-league-men/spieltag/wettbewerb/AUS1/saison_id/{s}/spieltag/{r}"
URL_F = "https://www.transfermarkt.com/a-league-men-finals-series/spieltag/wettbewerb/AUSF/saison_id/{s}/spieltag/1"


def _texto(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def _lance(tr: str) -> dict | None:
    tr = re.sub(r'<span class="show-for-small">.*?</span>', "", tr, flags=re.S)   # o nome curto (versão do celular)
    tds = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)
    icone = re.search(r'title="Minute (\d+): ([^"]+)"', tr)
    if len(tds) != 5 or not icone:
        return None
    lado = "home" if "profil/spieler" in tds[0] else "away" if "profil/spieler" in tds[4] else None
    jog = re.search(r'title="([^"]*)" href="/[^"]*/profil/spieler/(\d+)"', tds[0] if lado == "home" else tds[4])
    mi = re.match(r"(\d+)(?:\+(\d+))?'", _texto(tds[1] if lado == "home" else tds[3]))
    placar = re.match(r"(\d+):(\d+)$", _texto(tds[2]))
    return {"lado": lado, "jogador": html.unescape(jog.group(1)) if jog else None, "tm_jogador": jog.group(2) if jog else None,
            "minuto": int(mi.group(1)) if mi else None, "acrescimo": int(mi.group(2)) if mi and mi.group(2) else None,
            "tipo": icone.group(2), "placar": [int(placar.group(1)), int(placar.group(2))] if placar else None}


def _hora(s: str) -> str | None:
    """"11:30 AM" -> "11:30"; "7:45 PM" -> "19:45" (a hora da Alemanha, como o transfermarkt mostra)."""
    m = re.search(r"&nbsp;-&nbsp;\s*(\d{1,2}):(\d{2})\s*(AM|PM)", s)
    if not m:
        return None
    h = int(m.group(1)) % 12 + (12 if m.group(3) == "PM" else 0)
    return f"{h:02d}:{m.group(2)}"


def ler(s: str, rodada: int) -> list[dict]:
    jogos = []
    for bloco in s.split('class="table-grosse-schrift"')[1:]:
        bloco = bloco.split('<div class="box"')[0]
        times = re.findall(r'spieltagsansicht-vereinsname">.*?<a title="([^"]+)"', bloco, re.S)
        res = re.search(r'spielbericht/(\d+)"><span class="matchresult[^"]*">(\d+):(\d+)', bloco)
        if len(times) < 4 or not res:
            continue
        data = re.search(r"datum/(\d{4}-\d{2}-\d{2})", bloco)
        pub = re.search(r'icon-zuschauer-zahl"[^>]*>&nbsp;</span>\s*([\d.,]+)', bloco)
        lances = [x for x in (_lance(tr) for tr in re.findall(r'<tr class="no-border spieltagsansicht-aktionen">(.*?)</tr>',
                                                                 bloco, re.S)) if x]
        jogos.append({"rodada": rodada, "data": data.group(1) if data else None, "hora_de": _hora(bloco),
                      "m": html.unescape(times[0]), "v": html.unescape(times[2]), "gm": int(res.group(2)),
                      "gv": int(res.group(3)), "tm_id": res.group(1),
                      "publico": int(re.sub(r"\D", "", pub.group(1))) if pub and re.sub(r"\D", "", pub.group(1)) else None,
                      "lances": lances})
    return jogos


def rodadas(s: str) -> list[int]:
    m = re.search(r'<select name="spieltag".*?</select>', s, re.S)
    return [int(x) for x in re.findall(r'value="(\d+)"', m.group(0))] if m else []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for sid in [int(a) for a in sys.argv[1:]] or range(2005, 2026):
        p1 = pegar(URL.format(s=sid, r=1), CACHE / f"spieltag_{sid}_1.html", espera=2.0).decode("utf-8", "replace")
        jogos = []
        for r in rodadas(p1):
            b = p1 if r == 1 else pegar(URL.format(s=sid, r=r), CACHE / f"spieltag_{sid}_{r}.html", espera=2.0).decode("utf-8", "replace")
            jogos += ler(b, r)
        # a fase final (A-League Men Finals Series, AUSF): uma página só, com todos os jogos (rodada 0 no json)
        pf = pegar(URL_F.format(s=sid), CACHE / f"finais_{sid}_1.html", espera=2.0)
        if pf:
            jogos += ler(pf.decode("utf-8", "replace"), 0)
        (PASTA / f"rodadas_{sid}.json").write_text(json.dumps(jogos, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        gols = sum(j["gm"] + j["gv"] for j in jogos)
        lg = sum(1 for j in jogos for l in j["lances"] if l["placar"])
        print(sid, len(jogos), "jogos", gols, "gols", lg, "gols com autor", sum(1 for j in jogos if j["publico"]), "com público",
              flush=True)
