"""BR23: partida_id que mudaram de jogo, sumiram ou são novos contra a base (só leitura). uso: python -I ids.py <base> <novo> <slug>"""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
b, n, s = sys.argv[1:4]
REN = {"Dom Pedro": "Real Brasília"}
def ler(d):
    return {r["id"]: (r["temporada"], REN.get(r["mandante"], r["mandante"]), REN.get(r["visitante"], r["visitante"]), r["gols_mandante"], r["gols_visitante"], r["data"])
            for r in csv.DictReader(open(f"{d}/{s}/partidas.csv", encoding="utf-8"))}
B, N = ler(b), ler(n)
troca = [i for i in N if i in B and B[i][:3] != N[i][:3]]
print(s, "mudam de jogo:", len(troca), troca, "| sumidos:", [i for i in B if i not in N], "| novos:", [i for i in N if i not in B])
for i in troca: print("  ", i, B[i], "->", N[i])
