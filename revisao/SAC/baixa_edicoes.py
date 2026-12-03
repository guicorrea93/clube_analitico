import sys, json
sys.path.insert(0,"revisao/SAC"); sys.stdout.reconfigure(encoding="utf-8")
from baixar import wiki
res = json.load(open("data/cache/revisao/SAC/existe_es.json",encoding="utf-8"))
for k, v in res.items():
    if v:
        t = wiki("es", v, "ed_es_" + k.replace(" ","_") + ".json")
        print(k, v, len(t) if t else None, flush=True)
