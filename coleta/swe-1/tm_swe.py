"""Calendário do transfermarkt (gesamtspielplan SE1) da Allsvenskan: data, mandante, visitante e placar de cada jogo.

Copiado do leitor comum (coleta/comum-europa/transfermarkt.py) e ajustado: aqui o link do placar vem em dois formatos,
'class="ergebnis-link" id="4876790"' e 'title="Match preview" class="" href=".../spielbericht/4876789"' (o leitor comum
só lê o primeiro e perde um terço dos jogos de 1998). A data vem do link "datum/AAAA-MM-DD" da linha e fica em branco
nos jogos seguintes do mesmo dia.

Uso como biblioteca: calendario(html) -> [{"id", "data", "gm", "gv", "m", "v"}].
"""
from __future__ import annotations

import html as html_m
import re


def calendario(texto: str) -> list[dict]:
    res, data = [], None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", texto, re.S):
        d = re.search(r'class="hide-for-small">[^<]*<a href="[^"]*datum/(\d{4}-\d{2}-\d{2})', tr)
        if d:
            data = d.group(1)
        m = re.search(r'<a [^>]*href="[^"]*/spielbericht/(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr)
        if not m:
            continue
        times = re.findall(r'<a title="([^"]+)" href="[^"]*/spielplan/verein/', tr)   # mandante primeiro, visitante por último
        res.append({"id": m.group(1), "data": data, "gm": int(m.group(2)), "gv": int(m.group(3)),
                    "m": html_m.unescape(times[0]) if times else "", "v": html_m.unescape(times[-1]) if len(times) > 1 else ""})
    return res
