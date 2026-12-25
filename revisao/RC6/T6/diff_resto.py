"""RC6/T6: painel/dados/*.js de 4f43dbc1^ x 4f43dbc1, tirando os campos de movimento (EDS[].mv e EDS[].ac): o que mais
mudou em cada competição (chaves de 1º e 2º nível). Só leitura."""
import json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
fs = subprocess.run(["git", "diff", "--name-only", "4f43dbc1^", "4f43dbc1", "--", "painel/dados/"], capture_output=True, text=True).stdout.split()
def dif(a, b, path, out, prof=0):
    if a == b: return
    if isinstance(a, dict) and isinstance(b, dict) and prof < 3:
        for k in sorted(set(a) | set(b)):
            dif(a.get(k), b.get(k), path + [str(k)], out, prof + 1)
    elif isinstance(a, list) and isinstance(b, list) and prof < 3 and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): dif(x, y, path + ["*"], out, prof + 1)
    else: out.add("/".join(path))
for f in fs:
    s = f.split("/")[-1][:-3]; A, B = P("4f43dbc1^", s), P("4f43dbc1", s)
    if A is None or B is None: print(s, "só num lado"); continue
    for D in (A, B):
        for e in D.get("EDS", []): e.pop("mv", None); e.pop("ac", None)
    out = set(); dif(A, B, [], out)
    print(s, sorted(out) if out else "SÓ mv/ac")
