import csv, glob, collections, sys, os
sys.stdout.reconfigure(encoding="utf-8")
c = collections.Counter(); t = collections.Counter()
for f in glob.glob("data/coleta/*/pacote/partidas.csv"):
    s = os.path.normpath(f).split(os.sep)[-3]
    for p in csv.DictReader(open(f, encoding="utf-8")):
        if "data entre" in p["observacao"]:
            t[s] += 1
            if p["data"]: c[s] += 1
af = {k: v for k, v in t.items()}
print("com data:", sum(c.values()), c.most_common())
print("total 'data entre' (todas as coletas):", sum(t.values()))
