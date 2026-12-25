"""RC6/CC10: soma os jogos de uma edição do pacote e compara com a classificação do pacote.
Uso: python revisao/RC6/CC10/soma_tabela.py <slug> <temporada>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, t = sys.argv[1], sys.argv[2]
P = f"data/coleta/{slug}/pacote/"
js = [j for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")) if j["temporada"] == t]
s = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
datas = sorted(j["data"] for j in js if j["data"])
fontes = defaultdict(int)
for j in js:
    fontes[j["fonte"]] += 1
    if j["resultado_especial"] in ("n/p", "anulado") or j["gols_mandante"] == "":
        continue
    a, b = int(j["gols_mandante"]), int(j["gols_visitante"])
    for c, gp, gc in ((j["mandante"], a, b), (j["visitante"], b, a)):
        x = s[c]; x[0] += 1; x[4] += gp; x[5] += gc
        x[1 if gp > gc else 2 if gp == gc else 3] += 1
print(t, "jogos", len(js), "fontes", dict(fontes), "datas", datas[:1], datas[-1:], "sem data", sum(1 for j in js if not j["data"]))
for c in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    if c["temporada"] != t:
        continue
    tab = [c["jogos"], c["vitorias"], c["empates"], c["derrotas"], c["gols_pro"], c["gols_contra"]]
    soma = s.get(c["clube"], [0] * 6)
    ok = "OK" if [str(v) for v in soma] == tab else "DIF"
    print(f"  {c['posicao']:>2} {c['clube'][:28]:28} tabela {tab} soma {soma} {ok}")
