"""RC6/CC10: confere, jogo a jogo pelo id do ogol, os jogos importados do ogol (cay-1 2011/12, guf-1 2024/25).
Uso: python revisao/RC6/CC10/ogol_x_pacote.py <slug> <temporada> <json do cache>"""
import csv, json, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug, t, arq = sys.argv[1:4]
og = {x["id"]: x for x in json.load(open(arq, encoding="utf-8"))}
js = [j for j in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if j["temporada"] == t]
usados = set(); dif = 0; nomes = Counter()
for j in js:
    oid = j["fonte_id"].split("ogol:")[-1]
    o = og.get(oid)
    if not o:
        print("sem ogol:", j["id"], j["fonte_id"]); dif += 1; continue
    usados.add(oid)
    nomes[(o["mandante"], j["mandante"])] += 1; nomes[(o["visitante"], j["visitante"])] += 1
    if (j["data"], str(o["gols_mandante"]), str(o["gols_visitante"]), str(o["rodada"])) != (o["data"], j["gols_mandante"], j["gols_visitante"], j["rodada"]):
        print("difere:", j["id"], j["data"], j["mandante"], j["gols_mandante"], j["gols_visitante"], j["visitante"], "rod", j["rodada"], "| ogol", o["data"], o["mandante"], o["resultado"], o["visitante"], "rod", o["rodada"]); dif += 1
fora = [o for k, o in og.items() if k not in usados]
print(f"{slug} {t}: pacote {len(js)}, ogol {len(og)}, casados {len(usados)}, diferentes {dif}, ogol fora do pacote {len(fora)}")
for o in fora:
    print("  fora:", o["data"], o["rodada"], o["mandante"], o["resultado"], o["visitante"])
print("nomes ogol -> pacote:")
for (a, b), n in sorted(nomes.items()):
    print(f"  {a} -> {b} ({n})")
dup = Counter((j["data"], j["mandante"], j["visitante"]) for j in js)
print("repetidos:", [k for k, v in dup.items() if v > 1])
