# -*- coding: utf-8 -*-
"""RC6/AS28: nomes de fonte (clubes.csv) com um texto dado, base x alvo. Uso: nomes_fonte.py <slug> <base> <alvo> <texto>..."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, b, a, *txt = sys.argv[1:]
for c in (b, a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/clubes.csv"], capture_output=True)
    print("==", c)
    for x in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
        nf = [n for n in x["nomes_fonte"].split("|") if any(t.lower() in n.lower() for t in txt)]
        if nf:
            print("  ", x["clube"], "|", nf)
