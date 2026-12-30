"""Diferença linha a linha (por id) de partidas.csv e gols.csv e de outros arquivos do pacote entre fa589a5a9 e f0a64d701.
Uso: python revisao/RC6/BR24/dif_linhas.py"""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
A, B = "fa589a5a9", "f0a64d701"
SLUGS = ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]
def ler(rev, slug, arq):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None
for s in SLUGS:
    r = subprocess.run(["git", "diff", "--stat", A, B, "--", f"data/coleta/{s}/"], capture_output=True)
    print("####", s, r.stdout.decode("utf-8").strip().replace("\n", " | "))
    pa = {p["id"]: p for p in csv.DictReader(io.StringIO(ler(A, s, "partidas.csv")))}
    pb = {p["id"]: p for p in csv.DictReader(io.StringIO(ler(B, s, "partidas.csv")))}
    cont = collections.Counter()
    for i in pb:
        if i in pa and pa[i] != pb[i]:
            difs = [c for c in pb[i] if pa[i].get(c) != pb[i].get(c)]
            cont[tuple(difs)] += 1
            if difs != ["fase"]:
                print("  partida", i, pb[i]["mandante"], "x", pb[i]["visitante"], {c: (pa[i][c], pb[i][c]) for c in difs})
    print("  partidas mudadas por campos:", dict(cont))
    ga = list(csv.DictReader(io.StringIO(ler(A, s, "gols.csv")))); gb = list(csv.DictReader(io.StringIO(ler(B, s, "gols.csv"))))
    ka = collections.Counter(tuple(g.values()) for g in ga); kb = collections.Counter(tuple(g.values()) for g in gb)
    for x in (ka - kb): print("  gol SAIU", x)
    for x in (kb - ka): print("  gol ENTROU", x)
    for arq in ("edicoes.csv", "artilheiros.csv", "clubes.csv", "fases.csv", "tabelas_publicadas.csv"):
        ta, tb = ler(A, s, arq), ler(B, s, arq)
        if ta != tb:
            la, lb = set((ta or "").splitlines()), set((tb or "").splitlines())
            print(f"  {arq}: -{len(la-lb)} +{len(lb-la)}")
            if arq != "edicoes.csv":
                for x in sorted(la - lb)[:8]: print("    -", x[:200])
                for x in sorted(lb - la)[:8]: print("    +", x[:200])
