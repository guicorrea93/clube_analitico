"""RC6/T9 (de RC6/T8/diff_tudo.py): o que mudou em painel/dados/*.js de a52259da para 82cbcee8. Por competição:
(a) rótulos do seletor (t||ano · nome de cada EDS) que mudaram e rótulos repetidos depois; (b) valores de mv (veio, foi)
que mudaram; (c) anos da dica (3º e 4º de mv) que entraram; (d) o resto (caminhos JSON fora de mv e de 't').
Só leitura. Saídas: revisao/RC6/T9/diff_tudo.txt (resumo) e diff_mv.txt (cada valor de mv que mudou)."""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
A_, B_ = "a52259da", "82cbcee8"
REC = set("crc-1 sur-1 pan-1 usa-1 pur-1 hai-1 mex-1 jam-1 tri-1 cuw-1 hon-1 dom-1 guy-1 nca-1 nzl-1 nzl-2 nzl-copa tga-1 fij-1 fij-2 cok-1 tah-1 tah-2 tah-copa ncl-1 van-2 civ-1 lby-1 egy-1 mar-1 alg-1 tun-1 rsa-1 nga-1 gha-1 cmr-1 tan-1 ang-1 cod-1 sdn-1 mli-1".split())
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def dif(a, b, path, out, prof=0):
    if a == b: return
    if isinstance(a, dict) and isinstance(b, dict) and prof < 4:
        for k in sorted(set(a) | set(b)): dif(a.get(k), b.get(k), path + [str(k)], out, prof + 1)
    elif isinstance(a, list) and isinstance(b, list) and prof < 4 and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): dif(x, y, path + ["*"], out, prof + 1)
    else: out["/".join(path)] += 1
slugs = sorted({f.split("/")[-1][:-3] for rev in (A_, B_) for f in subprocess.run(["git", "ls-tree", "--name-only", rev, "painel/dados/"], capture_output=True, text=True).stdout.split()})
res = open("revisao/RC6/T9/diff_tudo.txt", "w", encoding="utf-8"); det = open("revisao/RC6/T9/diff_mv.txt", "w", encoding="utf-8")
so_ano = []
for s in slugs:
    A, B = P(A_, s), P(B_, s)
    if A is None or B is None: res.write(f"{s}\tsó em {'B' if A is None else 'A'}\n"); continue
    if A == B: continue
    rot = lambda D: [f"{e.get('t') or e['ano']} · {e.get('nome')}" for e in D["EDS"]]
    ra, rb = rot(A), rot(B)
    sel = [(e["id"], x, y) for e, x, y in zip(B["EDS"], ra, rb) if x != y] if len(ra) == len(rb) else [("(nº de edições)", len(ra), len(rb))]
    rep = [k for k, n in collections.Counter(rb).items() if n > 1]
    mvv, anos = collections.Counter(), 0
    ea = {e["id"]: e for e in A["EDS"]}
    for e in B["EDS"]:
        a = ea.get(e["id"])
        if a is None: continue
        ta = {r[0]: (m, r[1]) for r, m in zip(a["tab"], a.get("mv") or [])}
        for r, m in zip(e["tab"], e.get("mv") or []):
            if r[0] not in ta: continue
            mo = ta[r[0]][0]
            for i, nm in ((0, "veio"), (1, "foi")):
                if mo[i] != m[i]:
                    mvv[f"{nm}:{mo[i]}->{m[i]}"] += 1
                    det.write(f"{s}\t{e['id']}\t{nm}\t{r[0]}\t({r[1]}º)\t{mo[i]}\t->\t{m[i]}\t{m[2:] or ''}\n")
            if len(m) > 2 and m[2:] != mo[2:]: anos += 1
    for D in (A, B):
        for k in ("EDS", "ED", "EDP"):
            for e in D.get(k, []): e.pop("mv", None); e.pop("t", None)
    o = collections.Counter(); dif(A, B, [], o)
    tipo = "RECARGA" if s in REC else ""
    if not sel and not mvv and not o: so_ano.append(s)
    res.write(f"{s}\t{tipo}\tseletor:{len(sel)} {sel[:6]}\trepetidos:{rep}\tmv:{dict(mvv)}\tanos_dica:{anos}\tresto:{dict(o) if o else '-'}\n")
res.write(f"\nsó anos da dica ({len(so_ano)}): {' '.join(so_ano)}\n")
print(len(so_ano), "só dica")
