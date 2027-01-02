# -*- coding: utf-8 -*-
"""RC6/AS23: mostra o texto de uma página da RSSSF guardada pela coleta (data/coleta/<slug>/rsssf/<arq>), com número de
linha; opcional: só as linhas entre <de> e <ate>, ou só as que têm um termo. Uso: python -I pagina.py <slug> <arq> [de ate | termo]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, arq = sys.argv[1:3]
b = open(f"data/coleta/{slug}/rsssf/{arq}", "rb").read()
t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
ls = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").split("\n")
a = sys.argv[3:]
if len(a) == 2 and a[0].isdigit():
    for i in range(int(a[0]), min(int(a[1]), len(ls))):
        print(f"{i:4} {ls[i]}")
elif a:
    for i, l in enumerate(ls):
        if a[0].lower() in l.lower():
            print(f"{i:4} {l}")
else:
    for i, l in enumerate(ls):
        print(f"{i:4} {l}")
