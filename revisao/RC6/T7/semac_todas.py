"""RC6/T7: a regra nova do index.html (RC5-180: semAc) vale para todas as competições, não só as 12 de dados mudados.
Conta, em 933b90a6, as linhas com semAc (e.ac existe, mv[1] < N, clube fora do ac) em cada painel/dados/*.js. Só leitura."""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
fs = subprocess.run(["git", "ls-tree", "--name-only", "933b90a6", "painel/dados/"], capture_output=True, text=True).stdout.split()
for f in fs:
    s = subprocess.run(["git", "show", f"933b90a6:{f}"], capture_output=True).stdout.decode("utf-8")
    D = json.loads(s[s.index("=") + 1:].strip().rstrip(";")); N = D["CONF"].get("nivel")
    c = collections.Counter(); acv = 0
    for e in D["EDS"]:
        if e.get("ac") is None: continue
        if e["ac"] == []: acv += 1
        for r, m in zip(e["tab"], e.get("mv") or []):
            if m[1] and N and m[1] < N and r[0] not in e["ac"]: c[e["id"]] += 1
    if c or acv: print(f.split("/")[-1], sum(c.values()), "ac vazio:", acv, dict(c))
