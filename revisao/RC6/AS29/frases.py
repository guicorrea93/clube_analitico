# -*- coding: utf-8 -*-
"""RC6/AS29: procura nas páginas da RSSSF de uma liga (data/coleta/<slug>/rsssf/*.html) as frases de rebaixamento
(relegat, reprieve, not relegated, remain, withdrew, extended, expelled, excluded, no relegation).
Uso: python -I revisao/RC6/AS29/frases.py <slug>"""
import re, html, sys, glob, os
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
PAD = re.compile(r"(reprieve|not relegated|remain|withdr|extended|expelled|exclu|no relegation|no clubs were relegated|relegation (was )?cancel|stay(ed)? up|spared|readmit|reinstat|disband|dissolv|merged)", re.I)
for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
    t = open(f, encoding="latin-1").read()
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    for ln in t.splitlines():
        if PAD.search(ln):
            print(os.path.basename(f), "|", ln.strip()[:220])
