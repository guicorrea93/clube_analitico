"""Hora de início dos jogos pelo calendário do transfermarkt (D-251, 26/12/2026: a hora do site da liga só onde o
transfermarkt dá a mesma).

As páginas "gesamtspielplan" ficam em data/cache/tm-uzb-1/<saison_id>.html (saison_id = ano da temporada - 1; fora do
git, as mesmas de coleta/comum-asia/transfermarkt.py); este script tira a data, a hora e o placar de cada jogo para
data/coleta/uzb-1/transfermarkt/hora_<saison_id>.json, que vai para o git. A hora da página é a da Europa Central (o
transfermarkt mostra no fuso de Berlim, com horário de verão); vai também em UTC ("utc"). Linha sem data e sem hora é
do mesmo dia e da mesma hora da linha de cima (é assim que a página escreve). A conferência é a da revisão
(revisao/RC6/AS7/hora_pfl_tm.py): 1.312 jogos com a mesma hora no site da liga e no transfermarkt, de 2018 a 2026.

Uso: python coleta/uzb-1/extrair_tm_hora.py
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent.parent
CACHE = RAIZ / "data" / "cache" / "tm-uzb-1"
SAIDA = RAIZ / "data" / "coleta" / "uzb-1" / "transfermarkt"
CET = ZoneInfo("Europe/Berlin")


def ler(caminho: Path) -> list[dict]:
    s = caminho.read_text(encoding="utf-8", errors="replace")
    out = []
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        mr = re.match(r"(\d+)\.Matchday", m.group(1).strip() if m else "")
        rodada = int(mr.group(1)) if mr else None
        data = hora = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            mh = re.search(r'<td class="zentriert hide-for-small">\s*(\d{1,2}):(\d\d) (AM|PM)\s*</td>', tr)
            if mh:
                hora = f"{int(mh.group(1)) % 12 + (12 if mh.group(3) == 'PM' else 0):02d}:{mh.group(2)}"
            elif md:   # dia novo sem hora: sem hora
                hora = None
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            if not (casa and fora and res):
                continue
            mm = re.match(r"(\d+):(\d+)", res.group(1).strip())
            utc = None
            if data and hora:
                h, mi = map(int, hora.split(":"))
                d = dt.date.fromisoformat(data)
                utc = dt.datetime(d.year, d.month, d.day, h, mi, tzinfo=CET).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
            out.append({"data": data, "hora": hora, "utc": utc, "m": html.unescape(casa[0]), "v": html.unescape(fora[0]),
                        "rodada": rodada, "gm": int(mm.group(1)) if mm else None, "gv": int(mm.group(2)) if mm else None})
    return out


def main() -> None:
    for saison in range(2017, 2026):   # temporadas de 2018 a 2026 (as do site da liga com hora)
        arq = CACHE / f"{saison}.html"
        if not arq.exists():
            print(saison, "sem a página")
            continue
        jogos = ler(arq)
        (SAIDA / f"hora_{saison}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(saison, len(jogos), "jogos,", sum(1 for j in jogos if j["utc"]), "com hora")


if __name__ == "__main__":
    main()
