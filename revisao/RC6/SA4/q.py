"""Consulta rápida ao pacote (só leitura). Uso:
python revisao/RC6/SA4/q.py <slug> <arquivo sem .csv> [campo=valor | campo~regex ...] [--cols a,b] [--base]
--base lê o pacote do commit 773deb0b.
"""
import csv, io, re, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
args = sys.argv[1:]
slug, arq = args[0], args[1]
cols, base, filtros = None, False, []
i = 2
while i < len(args):
    a = args[i]
    if a == "--cols":
        cols = args[i + 1].split(","); i += 2; continue
    if a == "--base":
        base = True; i += 1; continue
    filtros.append(a); i += 1
if base:
    t = subprocess.run(["git", "show", f"773deb0b:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True).stdout.decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(t)))
else:
    rows = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8")))
for r in rows:
    ok = True
    for f in filtros:
        if "~" in f:
            k, v = f.split("~", 1)
            if not re.search(v, r.get(k, "") or ""):
                ok = False
        else:
            k, v = f.split("=", 1)
            if (r.get(k, "") or "") != v:
                ok = False
    if ok:
        print(" | ".join(f"{r[c]}" for c in cols) if cols else " | ".join(f"{k}={v}" for k, v in r.items() if v))
