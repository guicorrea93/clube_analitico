"""RC6 / CC15: dma-1 2012/13, mando do pacote x mando do ogol (cache da coleta, 65759.json) e pares com o mesmo mando 2 vezes.
Só leitura. Uso (raiz): python -I revisao/RC6/CC15/mando_ogol.py [ref]
"""
import csv
import io
import json
import subprocess
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
REF = sys.argv[1] if len(sys.argv) > 1 else None
if REF:
    txt = subprocess.run(["git", "show", f"{REF}:data/coleta/dma-1/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    part = list(csv.DictReader(io.StringIO(txt)))
else:
    part = list(csv.DictReader(open("data/coleta/dma-1/pacote/partidas.csv", encoding="utf-8")))
part = [r for r in part if r["temporada"] == "2012/13"]
og = json.load(open("data/cache/ogol-dma-1/65759.json", encoding="utf-8"))
NOMES = {"GB Dublanc": "Dublanc FC", "Centre Bath Estate FC": "Bath Estate FC", "Sagicor South East Utd": "South East FC",
         "Northern Bombers": "Portsmouth Bombers", "Ric Kensbro": "Kensborough United", "Sam Martin": "Pointe Michel FC",
         "Aicons": "Aicons FC", "Wacky Rollers": "Wacky Rollers"}


def n(x):
    for k, v in NOMES.items():
        if x == k:
            return v
    return x if x != "KFC Harlem United" else "Harlem United"


print("nomes ogol:", sorted({j["mandante"] for j in og}))
ogp = Counter((n(j["mandante"]), n(j["visitante"])) for j in og)
print("ogol: pares com o mesmo mando 2x:", [k for k, v in ogp.items() if v > 1])
c = Counter((r["mandante"], r["visitante"]) for r in part)
print("pacote: pares com o mesmo mando 2x:", len([k for k, v in c.items() if v > 1]))
# casar por par e placar e data mais próxima
from datetime import date
iguais = trocados = sem = 0
for r in part:
    par = {r["mandante"], r["visitante"]}
    cand = [j for j in og if {n(j["mandante"]), n(j["visitante"])} == par]
    if not cand or not r["data"]:
        sem += 1
        continue
    d = date.fromisoformat(r["data"])
    j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - d).days))
    if n(j["mandante"]) == r["mandante"]:
        iguais += 1
    else:
        trocados += 1
        print("  diferente do ogol:", r["data"], r["mandante"], "x", r["visitante"], "| ogol", j["data"], j["mandante"], "x", j["visitante"])
print(f"mando igual ao ogol: {iguais}; diferente: {trocados}; sem par/data: {sem}")
