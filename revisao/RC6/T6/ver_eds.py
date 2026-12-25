"""RC6/T6: mostra, para slug e edições, a lista 'Subiram/Caíram para' e as colunas Chegou/No ano seguinte como o index.html
as desenha (4f43dbc1^ e 4f43dbc1). Só leitura. Uso: python ver_eds.py slug ed1 ed2 ..."""
import json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
def P(rev, slug):
    s = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
slug, eds = sys.argv[1], sys.argv[2:]
for rev in ("4f43dbc1^", "4f43dbc1"):
    D = P(rev, slug); N = D["CONF"].get("nivel"); NV = D["CONF"].get("niveis", {})
    for e in D["EDS"]:
        if eds and e["id"] not in eds: continue
        mv = e.get("mv") or [[None, None]] * len(e["tab"])
        L = []
        for r, m in zip(e["tab"], mv):
            foi = N if (e.get("ac") and m[1] and m[1] < N and r[0] not in e["ac"]) else m[1]
            L.append((r[0], r[1], m[0], foi))
        sub = [(c, p) for c, p, v, f in L if f and f < N]; cai = [(c, p) for c, p, v, f in L if f and f > N]
        vc = [c for c, p, v, f in L if v and v < N]; vs = [c for c, p, v, f in L if v and v > N]
        print(f"[{rev}] {slug} {e['id']} ac={e.get('ac')} | Subiram p/ cima: {sub} | Caíram p/ baixo: {cai} | Caíram da de cima: {vc} | Subiram da de baixo: {vs}")
        if "-v" in sys.argv[0:0] : pass
        print("    linhas:", "; ".join(f"{c}({p}º) veio={v} foi={f}" for c, p, v, f in L))
