"""RC5-481: a lista final por liga e edição contra o site de hoje, sem as trocas de nome do BRAMG1-009
(mandante, visitante ou data); separa 'só data' de 'outros clubes'. Saída: ids_lista.txt e ids_lista_prev.csv (id a id)."""
import sys, collections, csv
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR32")
from comum import *
REN = {"Atl. Três Corações": "Atlético Três Corações", "Nacional Atl. Muriaé": "Nacional de Muriaé", "13 De Maio": "13 de Maio"}
R = lambda n: REN.get(n, n)
out = csv.writer(open("revisao/RC6/BR32/ids_lista_prev.csv", "w", encoding="utf-8", newline=""))
out.writerow(["competicao", "partida_id", "base", "no_site", "no_518a58421"])
tot = 0; linhas = []
for slug in LIGAS:
    base = PREV
    a = {p["id"]: p for p in show(base, slug, "partidas.csv")}; b = {p["id"]: p for p in show(ATUAL, slug, "partidas.csv")}
    c = collections.Counter(); so_data = collections.Counter()
    for i in sorted(set(a) & set(b)):
        x, y = a[i], b[i]
        kx = (R(x["mandante"]), R(x["visitante"]), x["data"]); ky = (y["mandante"], y["visitante"], y["data"])
        if kx != ky:
            c[i[:4]] += 1
            if kx[:2] == ky[:2]: so_data[i[:4]] += 1
            out.writerow([slug, i, base, f"{x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']}",
                          f"{y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']}"])
    for i in sorted(set(b) - set(a)):
        y = b[i]; out.writerow([slug, i, base, "(novo)", f"{y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']}"])
    for i in sorted(set(a) - set(b)):
        x = a[i]; out.writerow([slug, i, base, f"{x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']}", "(sumiu)"])
    n = sum(c.values()); tot += n
    nov = len(set(b) - set(a)); sm = len(set(a) - set(b))
    if n or nov or sm:
        print(f"{slug[4:]}: " + ", ".join(f"{k} {v}" + (f" (só data {so_data[k]})" if so_data[k] else "") for k, v in sorted(c.items()))
              + (f"; novos {nov}" if nov else "") + (f"; sumidos {sm}" if sm else "") + f"  [base {base}]")
print("Total:", tot)
