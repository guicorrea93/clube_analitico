"""RC5/SA1: campeão em 1º e vice em 2º na classificacao_final (pacote atual x fd10782e)."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, sys
COMPS = ["arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1"]
def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8")))
def checa(slug, ref=None):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", ref)}
    pos = {}
    for c in ler(slug, "classificacao_final", ref):
        pos.setdefault(c["temporada"], {})[c["posicao"]] = c["clube"]
    out = []
    for t, e in ed.items():
        p = pos.get(t, {})
        if not p:
            continue
        camp = e["campeao"].split(" e ")[0] if e["campeao"] else ""
        if camp and p.get("1") != camp:
            out.append(f"{t}: campeão {e['campeao']} mas 1º = {p.get('1')}")
        if e["vice"] and p.get("2") != e["vice"] and p.get("1") != e["vice"]:
            out.append(f"{t}: vice {e['vice']} mas 2º = {p.get('2')}")
    return out
for s in COMPS:
    a, r = checa(s), checa(s, "fd10782e")
    print("==", s)
    for x in a:
        print("  ", x, "" if x in r else "  <== NOVO")
    for x in r:
        if x not in a:
            print("   [resolvido desde 03/12]", x)
