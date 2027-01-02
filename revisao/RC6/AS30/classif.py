"""Mostra a classificação final de temporadas num commit. Uso: classif.py slug commit temporada[,temporada] [só_marcados]"""
import csv, io, subprocess, sys
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
slug, c, ts = sys.argv[1:4]
so = len(sys.argv) > 4
t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/classificacao_final.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
rows = list(csv.DictReader(io.StringIO(t)))
for temp in ts.split(","):
    print("==", temp)
    for r in sorted([r for r in rows if r["temporada"] == temp], key=lambda r: int(r["posicao"] or 0)):
        if so and not r["situacao"] and not r.get("observacao"):
            continue
        print(f"  {r['posicao']:>2} {r['clube']:<28} J{r['jogos']} P{r['pontos']} aj{r.get('ajuste_pontos','')} [{r['situacao']}] {r.get('observacao','')[:250]}")
