# RC6 / OC4 - os jogos fecham com a tabela? (D-78/D-139)
# Uso: python revisao/RC6/OC4/fecha_tabela.py <slug> <temporada> [fase-contém]
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, temp = sys.argv[1], sys.argv[2]
filtro = sys.argv[3] if len(sys.argv) > 3 else ""
P = f"data/coleta/{slug}/pacote/"
pa = [p for p in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")) if p["temporada"] == temp
      and filtro in p["fase"]]
t = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
esp = []
for p in pa:
    m, v = p["mandante"], p["visitante"]
    if p["gols_mandante"] == "" or p["gols_visitante"] == "":
        esp.append((p["data"], m, v, p["resultado_especial"], p["observacao"][:80]))
        continue
    gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, gp, gc in ((m, gm, gv), (v, gv, gm)):
        x = t[c]; x[0] += 1; x[4] += gp; x[5] += gc
        x[1 if gp > gc else 2 if gp == gc else 3] += 1
print(f"{slug} {temp} fase~'{filtro}': {len(pa)} jogos; sem placar: {len(esp)}")
for e in esp:
    print("  sem placar:", e)
tab = {}
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    if r["temporada"] == temp:
        tab.setdefault(r["clube"], []).append(r)
cl = {r["clube"]: r for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")) if r["temporada"] == temp}
for c in sorted(set(t) | set(cl) | set(tab)):
    x = t.get(c, [0] * 6)
    linha = f"  {c:32s} jogos {x[0]:2d} {x[1]:2d}-{x[2]:2d}-{x[3]:2d} {x[4]:3d}:{x[5]:3d}"
    if c in cl:
        r = cl[c]
        linha += f" | classif {r['posicao']:>2} {r['jogos']:>2} {r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}:{r['gols_contra']} {r['pontos']}"
    for r in tab.get(c, []):
        linha += f" | pub[{r['fase'][:18]}/{r['grupo'][:10]}] {r['jogos']} {r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}:{r['gols_contra']} {r['pontos']}"
    print(linha)
