"""RC6/T6: o que mudou em "Chegou" (veio) e "No ano seguinte" (foi, já com a regra do e.ac do index.html) e em e.ac,
de 4f43dbc1^ para 4f43dbc1, em todas as painel/dados/*.js. Só leitura. Saída: revisao/RC6/T6/diff_mv.txt (detalhe)."""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
A_, B_ = "4f43dbc1^", "4f43dbc1"
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def vis(D):
    N = D["CONF"].get("nivel"); out = {}
    for e in D["EDS"]:
        mv = e.get("mv") or [[None, None]] * len(e["tab"])
        for r, m in zip(e["tab"], mv):
            foi = N if (e.get("ac") and m[1] and N and m[1] < N and r[0] not in e["ac"]) else m[1]
            out[(e["id"], r[0])] = (m[0], foi, r[1])
        out[(e["id"], "__ac")] = tuple(e.get("ac") or []) if e.get("ac") is not None else None
    return out, N
slugs = sorted(set(subprocess.run(["git", "ls-tree", "--name-only", A_, "painel/dados/"], capture_output=True, text=True).stdout.split()) |
               set(subprocess.run(["git", "ls-tree", "--name-only", B_, "painel/dados/"], capture_output=True, text=True).stdout.split()))
det = open("revisao/RC6/T6/diff_mv.txt", "w", encoding="utf-8"); cont = collections.Counter(); tipos = collections.defaultdict(collections.Counter)
for f in slugs:
    s = f.split("/")[-1][:-3]
    A, B = P(A_, s), P(B_, s)
    if A is None or B is None: print("só num lado:", s); continue
    (va, N), (vb, _) = vis(A), vis(B)
    for k in vb:
        if k[1] == "__ac":
            if va.get(k) != vb[k]: det.write(f"{s}\t{k[0]}\tAC\t{va.get(k)}\t->\t{vb[k]}\n"); cont[s] += 1; tipos[s]["ac"] += 1
            continue
        a = va.get(k)
        if a is None: tipos[s]["linha_nova"] += 1; continue
        b = vb[k]
        for i, nm in ((0, "veio"), (1, "foi")):
            if a[i] != b[i]:
                det.write(f"{s}\t{k[0]}\t{nm}\t{k[1]}\t({b[2]}º)\t{a[i]}\t->\t{b[i]}\n"); cont[s] += 1
                tipos[s][f"{nm}:{a[i]}->{b[i]}" if a[i] in (None, 0) or b[i] in (None, 0) else f"{nm}:nivel->nivel"] += 1
    for k in va:
        if k not in vb and k[1] != "__ac": tipos[s]["linha_sumiu"] += 1
print(len(cont), "competições com mudança em veio/foi/ac")
for s in sorted(cont): print(s, cont[s], dict(tipos[s]))
