"""BR21: partida_id que mudaram de jogo, por id (data, clubes, placar, especial), f0a64d701 x 6121ddd97 (e x fa589a5a9)."""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
L = "bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil".split()
def show(c, s):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    return {p["id"]: p for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))}
K = ("data", "mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial")
for base in sys.argv[1:] or ["6121ddd97"]:
    print("### base", base); tot = 0
    for s in L:
        a, b = show(base, s), show("f0a64d701", s)
        mud = Counter(i[:4] for i in set(a) & set(b) if tuple(a[i][k] for k in K) != tuple(b[i][k] for k in K))
        so_nome = Counter(i[:4] for i in set(a) & set(b) if tuple(a[i][k] for k in K) != tuple(b[i][k] for k in K)
                          and tuple(a[i][k] for k in K if k not in ("mandante", "visitante")) == tuple(b[i][k] for k in K if k not in ("mandante", "visitante"))
                          and {a[i]["mandante"], a[i]["visitante"]} != {b[i]["mandante"], b[i]["visitante"]} and False)
        nov = len(set(b) - set(a)); sai = len(set(a) - set(b)); tot += sum(mud.values())
        if mud or nov or sai: print(s, dict(sorted(mud.items())), "novos", nov, "sumidos", sai)
    print("total", tot)
