"""partida_id que mudaram de jogo: base (argv1) contra f0a64d701, por edição, em 3 definições
(A: mandante/visitante; B: A + data; C: conjunto de clubes + data). Uso: python revisao/RC6/BR22/ids_mudados.py <base> <slug>"""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
base, slug = sys.argv[1], sys.argv[2]
def ler(r):
    return {p["id"]: p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{r}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")))}
a, b = ler(base), ler("f0a64d701")
for nome, f in [("A mand/vis", lambda p: (p["mandante"], p["visitante"])), ("B mand/vis/data", lambda p: (p["mandante"], p["visitante"], p["data"])),
                ("C clubes/data", lambda p: (frozenset((p["mandante"], p["visitante"])), p["data"]))]:
    c = collections.Counter(i[:4] for i in a if i in b and f(a[i]) != f(b[i]))
    print(nome, sum(c.values()), dict(sorted(c.items())))
print("sumidos", sorted(set(a) - set(b)), "novos", sorted(set(b) - set(a)))
