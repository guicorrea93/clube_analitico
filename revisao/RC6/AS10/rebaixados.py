# AS10 (29/12): RC5-301 - por temporada de 1951 a 1993: quem sai da 1ª divisão no ano seguinte x quem o pacote marca rebaixado.
# Uso: python -I rebaixados.py <dir_pacote>
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
D = sys.argv[1]
rows = list(csv.DictReader(open(f"{D}/classificacao_final.csv", encoding="utf-8", newline="")))
por = collections.defaultdict(list)
for r in rows:
    if r["temporada"][:4].isdigit() and int(r["temporada"][:4]) <= 1994: por[r["temporada"]].append(r)
ts = sorted(por)
for i, t in enumerate(ts):
    prox = ts[i + 1] if i + 1 < len(ts) else None
    cl = [(int(r["posicao"]) if r["posicao"].isdigit() else 99, r["clube"], r["situacao"]) for r in por[t]]
    cl.sort()
    nomes = {c for _, c, _ in cl}
    seg = {r["clube"] for r in por[prox]} if prox else set()
    saem = [f"{p}.{c}" for p, c, s in cl if prox and c not in seg]
    reb = [f"{p}.{c}" for p, c, s in cl if s == "rebaixado"]
    outros = sorted({s for _, _, s in cl if s and s not in ("rebaixado",)})
    print(f"{t} ({len(cl)} cl.) -> {prox}: saem {len(saem)}: {', '.join(saem)}")
    print(f"      rebaixado {len(reb)}: {', '.join(reb)}  | outras situações: {outros}")
    for _, c, s in cl:
        if s == "rebaixado" and c in seg: print("      !! marcado rebaixado e está no ano seguinte:", c)
