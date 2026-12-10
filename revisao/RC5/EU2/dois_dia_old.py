# conta clube com 2 jogos no mesmo dia no pacote de 03/12 x atual
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, sys, collections
def rows(slug, old):
    if old:
        t = subprocess.run(["git","show",f"fd10782e:data/coleta/{slug}/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8")
    else:
        t = open(f"data/coleta/{slug}/pacote/partidas.csv",encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
for slug in sys.argv[1:]:
    for old in (True, False):
        c = collections.Counter()
        for p in rows(slug, old):
            if p["data"]:
                c[(p["data"],p["mandante"])]+=1; c[(p["data"],p["visitante"])]+=1
        x = sorted(k for k,n in c.items() if n>1)
        print(slug, "antes" if old else "agora", len(x), x[:30])
