"""RC5/SA2: fases cuja ordem no fases.csv não segue a data do 1º jogo (atual x 03/12). Uso: python revisao/RC5/SA2/ordem_fases.py slug..."""
import csv, io, subprocess, sys, collections
def ler(slug, arq, base=None):
    if base:
        t = subprocess.run(["git", "show", f"{base}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode()
        return list(csv.DictReader(io.StringIO(t)))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8")))
def fora(slug, base=None):
    fs, ps = ler(slug, "fases.csv", base), ler(slug, "partidas.csv", base)
    ini = collections.defaultdict(lambda: "9999")
    for p in ps:
        if p["data"]:
            k = (p["temporada"], p["fase"]); ini[k] = min(ini[k], p["data"])
    por = collections.defaultdict(list)
    for f in fs:
        por[f["temporada"]].append((int(f["ordem"]), f["fase"]))
    r = set()
    for t, l in por.items():
        l.sort(); ds = [ini[(t, f)] for _, f in l if ini[(t, f)] != "9999"]
        if ds != sorted(ds):
            r.add(t + ": " + " > ".join(f"{f}({ini[(t,f)]})" for _, f in l))
    return r
for s in sys.argv[1:]:
    a, b = fora(s, "fd10782e"), fora(s)
    print("==", s, "fora de ordem: antes", len(a), "agora", len(b), "; novos:")
    for x in sorted(b - a): print("  ", x)
