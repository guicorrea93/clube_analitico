"""BR23: linhas da classificação que mudaram de posição contra o site (só leitura).
uso: python -I ordem_x_site.py <dir_base> <dir_novo> <slug>"""
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
base, novo, slug = sys.argv[1:4]
REN = {"Dom Pedro": "Real Brasília"}
def ler(d):
    out = collections.defaultdict(list)
    for r in csv.DictReader(open(f"{d}/{slug}/classificacao_final.csv", encoding="utf-8")):
        out[r["temporada"]].append(r)
    return out
B, N = ler(base), ler(novo)
for t in sorted(N):
    ob = [REN.get(r["clube"], r["clube"]) for r in sorted(B[t], key=lambda r: int(r["posicao"]))]
    on = [r["clube"] for r in sorted(N[t], key=lambda r: int(r["posicao"]))]
    if ob == on: continue
    print(f"{t}  fonte: {N[t][0]['fonte']}")
    for r in sorted(N[t], key=lambda r: int(r["posicao"])):
        i = int(r["posicao"]) - 1
        if i >= len(ob) or ob[i] != r["clube"]:
            print(f"   {r['posicao']:>2} {r['clube']:<28} (site {ob.index(r['clube'])+1 if r['clube'] in ob else '-'}) J{r['jogos']} V{r['vitorias']} E{r['empates']} D{r['derrotas']} {r['gols_pro']}-{r['gols_contra']} P{r['pontos']} {r['situacao']}")
