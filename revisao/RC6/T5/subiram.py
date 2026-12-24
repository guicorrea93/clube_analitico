"""RC6/T5 (24/12/2026): lista "Subiram para a divisão de cima" (aba Participantes) antes (eec35fa2^) e depois (e733b0dc),
edição a edição, como o index.html calcula (foi = e.ac && mv<N && !ac.includes ? N : mv). Só leitura.
Uso: python revisao/RC6/T5/subiram.py [--todas] slug ..."""
import json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def listas(D):
    N = D["CONF"].get("nivel"); out = {}
    for e in D["EDS"]:
        mv = e.get("mv") or [[None, None]] * len(e["tab"])
        sub, cai = [], []
        for r, m in zip(e["tab"], mv):
            foi = N if (e.get("ac") and m[1] and N and m[1] < N and r[0] not in e["ac"]) else m[1]
            if foi and N and foi < N: sub.append((r[0], r[1], m[1]))
        out[e["id"]] = (sub, e.get("ac"))
    return out
todas = "--todas" in sys.argv
for slug in [a for a in sys.argv[1:] if not a.startswith("--")]:
    A, B = P("eec35fa2^", slug), P("e733b0dc", slug)
    if A is None or B is None or not B["CONF"].get("nivel"): continue
    la, lb = listas(A), listas(B)
    n = 0
    for t in lb:
        sa = [x[0] for x in la.get(t, ([], None))[0]]; sb = [x[0] for x in lb[t][0]]
        if sa != sb or todas:
            n += sa != sb
            print(f"{slug}\t{t}\tac_antes={la.get(t, ([], None))[1]}\tac_depois={lb[t][1]}\tantes={sa}\tdepois={[(c, p, f) for c, p, f in lb[t][0]]}")
    print(f"## {slug}: {n} edições mudaram")
