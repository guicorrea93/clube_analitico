"""RC6/T7 (cópia do T6, refs trocadas): o que mudou em "Chegou" (veio) e "No ano seguinte" (foi) e em e.ac, de 933b90a6^
para 933b90a6, em todas as painel/dados/*.js. A: regra antiga do index.html (foi forçado a N quando e.ac e não está no
ac); B: regra nova (foi = mv, com marca SEMAC quando e.ac e mv<N e não está no ac). Também: o que mais mudou além de
mv/ac. Só leitura. Saída: revisao/RC6/T7/diff_mv.txt."""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
A_, B_ = "933b90a6^", "933b90a6"
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def vis(D, novo):
    N = D["CONF"].get("nivel"); out = {}
    for e in D["EDS"]:
        mv = e.get("mv") or [[None, None]] * len(e["tab"])
        for r, m in zip(e["tab"], mv):
            sem = bool(e.get("ac") is not None and e.get("ac") != None and m[1] and N and m[1] < N and r[0] not in e["ac"]) if e.get("ac") is not None else False
            if novo: foi = f"SEMAC:{m[1]}" if (e.get("ac") is not None and m[1] and N and m[1] < N and r[0] not in e["ac"]) else m[1]
            else: foi = N if (e.get("ac") is not None and m[1] and N and m[1] < N and r[0] not in e["ac"]) else m[1]
            out[(e["id"], r[0])] = (m[0], foi, r[1])
        out[(e["id"], "__ac")] = tuple(e.get("ac")) if e.get("ac") is not None else None
    return out, N
def dif(a, b, path, out, prof=0):
    if a == b: return
    if isinstance(a, dict) and isinstance(b, dict) and prof < 3:
        for k in sorted(set(a) | set(b)): dif(a.get(k), b.get(k), path + [str(k)], out, prof + 1)
    elif isinstance(a, list) and isinstance(b, list) and prof < 3 and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): dif(x, y, path + ["*"], out, prof + 1)
    else: out.add("/".join(path))
slugs = sorted(set(subprocess.run(["git", "ls-tree", "--name-only", A_, "painel/dados/"], capture_output=True, text=True).stdout.split()) |
               set(subprocess.run(["git", "ls-tree", "--name-only", B_, "painel/dados/"], capture_output=True, text=True).stdout.split()))
det = open("revisao/RC6/T7/diff_mv.txt", "w", encoding="utf-8"); cont = collections.Counter(); tipos = collections.defaultdict(collections.Counter)
resto = {}
for f in slugs:
    s = f.split("/")[-1][:-3]
    A, B = P(A_, s), P(B_, s)
    if A is None or B is None: print("só num lado:", s); continue
    if A == B: continue
    (va, N), (vb, _) = vis(A, False), vis(B, True)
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
                tipos[s][f"{nm}:{a[i]}->{b[i]}"] += 1
    # mv cru (sem regra da tela)
    cru = sum(1 for ea, eb in zip(A["EDS"], B["EDS"]) for ma, mb in zip(ea.get("mv") or [], eb.get("mv") or []) if ma != mb)
    for D in (A, B):
        for e in D.get("EDS", []): e.pop("mv", None); e.pop("ac", None)
    o = set(); dif(A, B, [], o); resto[s] = sorted(o)
    print(s, "tela:", cont[s], dict(tipos[s]), "| mv cru mudou:", cru, "| além de mv/ac:", resto[s] or "nada")
