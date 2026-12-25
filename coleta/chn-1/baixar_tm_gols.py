"""Baixa as rodadas ("spieltag") da liga chinesa no transfermarkt (CSL) e tira de cada jogo os autores dos gols, para
data/coleta/chn-1/transfermarkt/gols_<temporada>.json (o saison_id do transfermarkt é o ano anterior: saison_id 2010 é
a temporada de 2011; o de 1993 é a de 1994).

Pendência de fonte de 25/12/2026 (autores de 1994 a 2000 e de 2011 em diante, que a RSSSF não tem). Cópia do
coleta/ksa-1/baixar_tm_gols.py (lote 1): a página de cada rodada traz, por jogo, a data, o placar e o "Course of play",
cada gol com o jogador, o minuto ("90+1'"; "0'" = minuto desconhecido), o tipo (título do ícone: "Goal", "Penalty
goal", "Own-goal") e o placar depois do gol ("2:1"), que diz de que lado foi o gol (também no gol contra). Os cartões
vermelhos aparecem, os amarelos não: ficam fora. De 1994 a 2000 o transfermarkt tem poucos lances (só alguns jogos).

As páginas ficam em data/cache/tm-chn-1/spieltag_<saison_id>_<rodada>.html (fora do git). O importar só usa o jogo
quando os gols do transfermarkt somam o placar do pacote, lado a lado (importar.autores_tm).

Uso: python coleta/chn-1/baixar_tm_gols.py [temporada ...]   (sem argumento: 1994 a 2026)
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
CACHE = RAIZ / "data" / "cache" / "tm-chn-1"
PASTA = RAIZ / "data" / "coleta" / "chn-1" / "transfermarkt"
URL = "https://www.transfermarkt.com/chinese-super-league/spieltag/wettbewerb/CSL/saison_id/{s}/spieltag/{r}"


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


def ler(s: str, rodada: int) -> list[dict]:
    jogos = []
    for bloco in s.split('class="table-grosse-schrift"')[1:]:
        bloco = bloco.split('<div class="box"')[0]
        times = re.findall(r'spieltagsansicht-vereinsname">.*?<a title="([^"]+)"', bloco, re.S)
        res = re.search(r'spielbericht/(\d+)"><span class="matchresult[^"]*">(\d+):(\d+)', bloco)
        if len(times) < 4 or not res:
            continue
        data = re.search(r"datum/(\d{4}-\d{2}-\d{2})", bloco)
        lances = [x for x in (_lance(tr) for tr in re.findall(r'<tr class="no-border spieltagsansicht-aktionen">(.*?)</tr>',
                                                                 bloco, re.S)) if x]
        jogos.append({"rodada": rodada, "data": data.group(1) if data else None, "m": html.unescape(times[0]),
                      "v": html.unescape(times[2]), "gm": int(res.group(2)), "gv": int(res.group(3)), "tm_id": res.group(1),
                      "lances": lances})
    return jogos


def rodadas(s: str) -> list[int]:
    m = re.search(r'<select name="spieltag".*?</select>', s, re.S)
    return [int(x) for x in re.findall(r'value="(\d+)"', m.group(0))] if m else []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for tp in [int(a) for a in sys.argv[1:]] or range(1994, 2027):
        sid = tp - 1
        b1 = pegar(URL.format(s=sid, r=1), CACHE / f"spieltag_{sid}_1.html", espera=2.0)
        if b1 is None:
            print(tp, "sem página", flush=True)
            continue
        p1 = b1.decode("utf-8", "replace")
        jogos = []
        for r in rodadas(p1):
            b = p1 if r == 1 else (pegar(URL.format(s=sid, r=r), CACHE / f"spieltag_{sid}_{r}.html", espera=2.0)
                                   or b"").decode("utf-8", "replace")
            jogos += ler(b, r)
        (PASTA / f"gols_{tp}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        gols = sum(j["gm"] + j["gv"] for j in jogos)
        lg = sum(1 for j in jogos for l in j["lances"] if l["placar"])
        print(tp, len(jogos), "jogos", gols, "gols", lg, "gols com autor", flush=True)
