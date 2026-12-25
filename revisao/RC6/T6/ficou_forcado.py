"""RC6/T6: linhas em que a tela mostra 'ficou' no 'No ano seguinte' porque a edição tem e.ac e o clube não está nele,
mas o mv (o banco) diz que ele jogou a divisão de cima (regra do index.html participantes()). 4f43dbc1 x 4f43dbc1^. Só leitura."""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
fs = subprocess.run(["git", "ls-tree", "--name-only", "4f43dbc1", "painel/dados/"], capture_output=True, text=True).stdout.split()
for f in fs:
    s = f.split("/")[-1][:-3]
    for rev in ("4f43dbc1^", "4f43dbc1"):
        D = P(rev, s)
        if not D or not D["CONF"].get("nivel"): continue
        N = D["CONF"]["nivel"]; L = []
        for e in D["EDS"]:
            if not e.get("ac"): continue
            for r, m in zip(e["tab"], e.get("mv") or []):
                if m[1] and m[1] < N and r[0] not in e["ac"]: L.append(f"{e['id']}:{r[0]}")
        if L: print(f"{s}\t{rev}\t{len(L)}\t{', '.join(L[:8])}")
