"""RC6/CC12: diff das partidas (78959d9d x atual) pela chave fonte_id (+ ordem, se repetida). Uso: python -I ... <slug>"""
import csv, io, subprocess, sys, collections
REF = "78959d9d"
s = sys.argv[1]
def L(ref=None):
    t = subprocess.run(["git", "show", f"{ref}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8") if ref else open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8").read()
    d, n = {}, collections.Counter()
    for p in csv.DictReader(io.StringIO(t)):
        k = (p["temporada"], p["fonte_id"]); n[k] += 1
        d[k + (n[k],)] = p
    return d
a, r = L(), L(REF)
cnt = collections.Counter()
for k in sorted(set(a) | set(r)):
    x, y = r.get(k), a.get(k)
    if x is None:
        print("NOVO", k[0], y["fonte_id"], y["data"], y["mandante"], y["gols_mandante"], y["gols_visitante"], y["visitante"], y["resultado_especial"], y["observacao"][:110]); cnt[(k[0], "novo")] += 1; continue
    if y is None:
        print("SUMIU", k[0], x["fonte_id"], x["data"], x["mandante"], x["gols_mandante"], x["gols_visitante"], x["visitante"], x["observacao"][:90]); cnt[(k[0], "sumiu")] += 1; continue
    for c in ["data", "mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial", "penaltis_mandante", "penaltis_visitante", "rodada", "fase", "observacao", "gols_texto"]:
        if x[c] != y[c]:
            cnt[(k[0], c)] += 1
            if c != "gols_texto":
                print("MUDOU", k[0], y["fonte_id"], y["mandante"], "x", y["visitante"], c, repr(x[c][:100]), "->", repr(y[c][:130]))
print("RESUMO", sorted(cnt.items()))
