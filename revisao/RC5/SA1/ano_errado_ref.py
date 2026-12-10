"""RC5/SA1: a mesma conta do revisao/SAB/datas_ano_errado.py, no pacote atual e no de fd10782e (git show)."""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
def conta(slug, ref=None):
    def ler(a):
        if ref:
            return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True).stdout.decode("utf-8"))))
        return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{a}.csv", encoding="utf-8")))
    ed = {r["temporada"]: r for r in ler("edicoes")}
    c = collections.Counter()
    for r in ler("partidas"):
        e = ed[r["temporada"]]; a0, a1 = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
        fim = f"{a1+1}-02-28" if a0 == a1 else f"{a1}-08-31"
        if r["data"] and (r["data"] > fim or r["data"] < f"{a0}-01-01"):
            c[r["temporada"]] += 1
    return c
for s in sys.argv[1:]:
    a, b = conta(s), conta(s, "fd10782e")
    print(f"== {s}: {sum(b.values())} -> {sum(a.values())}")
    for t in sorted(set(a) | set(b)):
        if a[t] != b[t]:
            print(f"  {t}: {b[t]} -> {a[t]}")
