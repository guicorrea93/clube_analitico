"""Mostra a observação (ou outro campo) de edições entre dois commits. Uso: obs.py slug base novo temporada[,temporada] [campo]"""
import csv, io, subprocess, sys
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
slug, cb, cn, ts = sys.argv[1:5]
campo = sys.argv[5] if len(sys.argv) > 5 else "observacao"
def ler(c):
    t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/edicoes.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
    return {r["temporada"]: r for r in csv.DictReader(io.StringIO(t))}
B, N = ler(cb), ler(cn)
for t in ts.split(","):
    print(f"== {t}\n BASE: {B.get(t,{}).get(campo)}\n NOVO: {N.get(t,{}).get(campo)}")
