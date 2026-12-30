"""RC6/T19 (30/12/2026): "de onde veio/para onde foi" (EDS/*/mv) das venezuelanas de liga (ven-1, ven-2, ven-3) em REF: cada [veio, foi]
diferente de 0 tem de ter o clube na liga daquele nível na edição vizinha (ano até 1 antes / depois); e o 0 não pode ter o clube numa
liga venezuelana vizinha. Só leitura. Uso: python -I -X utf8 revisao/RC6/T19/mv_ven.py REF"""
import json, subprocess, sys, collections
REF = sys.argv[1]
def P(s):
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
L = {1: P('ven-1'), 2: P('ven-2'), 3: P('ven-3')}
pres = collections.defaultdict(set)   # (nivel, ano) -> clubes
eds = collections.defaultdict(list)
for n, d in L.items():
    for e in d['EDS']:
        pres[(n, e['ano'])] |= {r[0] for r in e['tab']}; eds[n].append(e['ano'])
anos = sorted({a for (_, a) in pres})
def onde(c, a): return {n for n in (1, 2, 3) if c in pres[(n, a)]}
res = collections.Counter(); ex = collections.defaultdict(list)
for n, d in L.items():
    for e in d['EDS']:
        a = e['ano']
        i = anos.index(a); ant = anos[i - 1] if i else None; seg = anos[i + 1] if i + 1 < len(anos) else None
        for r, m in zip(e['tab'], e.get('mv') or []):
            c = r[0]; v, f = m[0], m[1]
            for lado, x, b in (('veio', v, ant), ('foi', f, seg)):
                if x is None or b is None: continue
                real = onde(c, b)
                ok = (x in real) if x else not real
                res[(n, lado, ok)] += 1
                if not ok: ex[(n, lado)].append((e['id'], c, x, b, sorted(real)))
print(dict(res))
for k, v in ex.items(): print(k, len(v), v[:8])
