"""AS31: campeão, vice (edicoes), 1º a 3º (posição numérica) e rebaixados, base x novo, por liga."""
import csv, io, subprocess, sys
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(c, s, a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
def resumo(c, s):
    E = {e["temporada"]: (e["campeao"], e["vice"]) for e in ler(c, s, "edicoes")}
    P, R = {}, {}
    for r in ler(c, s, "classificacao_final"):
        t = r["temporada"]
        if r["posicao"] and int(r["posicao"]) <= 3: P.setdefault(t, {})[int(r["posicao"])] = r["clube"]
        if r["situacao"] == "rebaixado": R.setdefault(t, set()).add(r["clube"])
    return E, P, R
for arg in sys.argv[1:]:
    s, b, n = arg.split("@")
    Eb, Pb, Rb = resumo(b, s); En, Pn, Rn = resumo(n, s)
    print(f"# {s} {b} -> {n}")
    for t in sorted(set(Eb) | set(En)):
        if Eb.get(t) != En.get(t): print("  campeão/vice", t, Eb.get(t), "->", En.get(t))
        if Pb.get(t) != Pn.get(t): print("  1º-3º", t, Pb.get(t), "->", Pn.get(t))
        rb, rn = Rb.get(t, set()), Rn.get(t, set())
        if rb != rn: print("  rebaixados", t, "saem", sorted(rb - rn), "entram", sorted(rn - rb))
