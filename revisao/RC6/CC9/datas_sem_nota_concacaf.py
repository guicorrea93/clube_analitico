"""RC6/CC9: nas ligas da CONCACAF, jogos (mesmo fonte_id) que tinham data em 56be6d25^ e ficaram sem data e sem a nota
'data entre'/'data provável' em 56be6d25. Só leitura (git show)."""
import csv, io, subprocess, glob, os, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
tot = 0
for f in sorted(glob.glob("coleta/comum-concacaf/documentacao/*-1.md")):
    s = os.path.basename(f)[:-3]
    p = f"data/coleta/{s}/pacote/partidas.csv"
    if not os.path.exists(p):
        continue
    o = subprocess.run(["git", "show", f"56be6d25^:{p}"], capture_output=True)
    if o.returncode:
        continue
    a = {j["fonte_id"]: j for j in csv.DictReader(io.StringIO(o.stdout.decode("utf-8"))) if j["fonte_id"]}
    c = Counter()
    for j in csv.DictReader(open(p, encoding="utf-8")):
        x = a.get(j["fonte_id"])
        if x and x["data"] and not j["data"] and "data entre" not in j["observacao"] and "data provável" not in j["observacao"]:
            c[j["resultado_especial"] or "-"] += 1
    if c:
        print(s, dict(c)); tot += sum(c.values())
print("total", tot)
