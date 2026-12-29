"""RC6/T13 (29/12/2026): "de onde veio / para onde foi" (EDS.mv) de A para B, por clube (casando pelo nome do clube na
tabela, não pelo índice). Conta os tipos de mudança (None->n, 0->n, n->0, n->m...) e lista as que não são "ganho de
informação" (None->x ou 0->n>0). Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/mv_mudou.py A B slug..."""
import json, subprocess, sys, collections
A_, B_ = sys.argv[1:3]
def P(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode("utf-8"); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
for s in sys.argv[3:]:
    A, B = P(A_, s), P(B_, s); tipos = collections.Counter(); ruins = []
    ia = {e['id']: e for e in A['EDS']}
    for e in B['EDS']:
        a = ia.get(e['id'])
        if not a: continue
        ma = {r[0]: m for r, m in zip(a['tab'], a.get('mv') or [])}
        for r, m in zip(e['tab'], e.get('mv') or []):
            o = ma.get(r[0])
            if o is None: continue
            for k, lado in ((0, 'veio'), (1, 'foi')):
                x, y = o[k], m[k]
                if x == y: continue
                t = f'{lado} {x}->{y}'; tipos[t] += 1
                if not (x is None or (x == 0 and y and y > 0)): ruins.append((e['id'], r[0], r[1], t, o, m))
    print(s, dict(tipos)); [print('   ', *x) for x in ruins[:12]]
    if len(ruins) > 12: print('    ...', len(ruins))
