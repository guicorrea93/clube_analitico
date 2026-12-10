# RC5 / OC: jogos cuja data mudou entre fd10782e e hoje (casados por temporada, fase, mandante, visitante, placar). Só leitura.
import csv, io, subprocess, sys
from collections import defaultdict
LIGAS = sys.argv[1:] or ["fij-1","ncl-1","png-1","sam-1","tah-1","sol-1","van-1","cok-1"]
REN = {"Tauranga City United": "Tauranga City", "Takapuna City": "Takapuna", "Lae FC": "Lae City", "Admiralty Palaiau": "Admiralty Island"}
def ler(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
def k(p): return (p["temporada"], REN.get(p["mandante"],p["mandante"]), REN.get(p["visitante"],p["visitante"]), p["gols_mandante"], p["gols_visitante"])
for s in LIGAS:
    a = defaultdict(list); b = defaultdict(list)
    for p in ler(s,"fd10782e"): a[k(p)].append(p)
    for p in ler(s): b[k(p)].append(p)
    for key in sorted(set(a)|set(b)):
        da = sorted(p["data"] for p in a[key]); db = sorted(p["data"] for p in b[key])
        if da != db:
            for p in b[key] or [{}]:
                print(s, key, da, "->", db, "|", p.get("fonte_id"), "|", p.get("observacao","")[:120])
