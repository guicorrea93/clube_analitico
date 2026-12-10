# RC5 / OC: tabela calculada dos jogos regionais da NZ (2022-2025) x tabela publicada da RSSSF (tabelas_publicadas.csv), hoje e com
# os 4 placares antigos (pacote de 03/12). python -I revisao/RC5/OC/tabelas_nz_regionais.py
import csv, io, subprocess
from collections import defaultdict
def ler(arq, rev=None):
    c = f"data/coleta/nzl-1/pacote/{arq}.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
pub = defaultdict(dict)
for r in ler("tabelas_publicadas"):
    if r["temporada"] >= "2022" and r["fase"] == "Fase regional":
        pub[(r["temporada"], r["grupo"])][r["clube"]] = tuple(int(r[k]) for k in ("jogos","vitorias","empates","derrotas","gols_pro","gols_contra"))
for rev in (None, "fd10782e"):
    calc = defaultdict(lambda: defaultdict(lambda: [0]*6))
    for p in ler("partidas", rev):
        if p["temporada"] >= "2022" and p["fase"] == "Fase regional" and p["gols_mandante"] != "":
            a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
            for c, g, s in ((p["mandante"], a, b), (p["visitante"], b, a)):
                t = calc[(p["temporada"], p["grupo"])][c]
                t[0]+=1; t[1]+=g>s; t[2]+=g==s; t[3]+=g<s; t[4]+=g; t[5]+=s
    print("=== pacote", rev or "atual")
    for k in sorted(pub):
        dif = [(c, v, tuple(calc[k].get(c, [0]*6))) for c, v in pub[k].items() if tuple(calc[k].get(c, [0]*6)) != v]
        print(k, "fecha" if not dif else f"{len(dif)} clubes diferentes: {dif}")
