"""Diferença (por trechos separados por '; ') da observação das edições entre dois commits. Uso: obsdiff.py slug base novo"""
import csv, io, subprocess, sys
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
slug, cb, cn = sys.argv[1:4]
def ler(c):
    t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/edicoes.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
    return {r["temporada"]: r for r in csv.DictReader(io.StringIO(t))}
B, N = ler(cb), ler(cn)
for t in sorted(N):
    a, b = B.get(t, {}).get("observacao", ""), N[t].get("observacao", "")
    if a != b:
        sa, sb = a.split("; "), b.split("; ")
        print(f"== {t}")
        for x in sa:
            if x not in sb: print("   - " + x[:300])
        for x in sb:
            if x not in sa: print("   + " + x[:300])
