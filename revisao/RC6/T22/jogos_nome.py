"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T22/). Antes: RC6/T20 (02/01/2027). Antes: RC6/T19 (30/12/2026): jogos de A para B em painel/dados/<slug>.js pelo NOME dos clubes (jogos + xj com placar; sp sem
placar com o tipo), por edição: o que saiu e o que entrou. Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/jogos_27.py A B slug ..."""
import json, subprocess, sys, collections
A_, B_ = sys.argv[1:3]
def P(rev, s):
    r = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
def J(d):
    c = collections.Counter()
    for e in d['EDS']:
        n = [r[0] for r in e['tab']]
        for g in e['jogos']: c[(e['id'], n[g[1]], n[g[2]], g[3], g[4])] += 1
        for g in e.get('xj', []): c[(e['id'], g[1], g[2], g[3], g[4])] += 1
        for g in e.get('sp', []): c[(e['id'], g[1], g[2], 'sp:' + str(g[3]), None)] += 1
    return c
tot = collections.Counter()
for s in sys.argv[3:]:
    A, B = P(A_, s), P(B_, s)
    if A is None: print(s, 'nova em B'); continue
    a, b = J(A), J(B)
    sa, sb = a - b, b - a
    nA = sum(v for k, v in a.items() if not str(k[3]).startswith('sp')); nB = sum(v for k, v in b.items() if not str(k[3]).startswith('sp'))
    print(f'{s}: com placar {nA} -> {nB}; sp {sum(a.values()) - nA} -> {sum(b.values()) - nB}; saiu {sum(sa.values())} entrou {sum(sb.values())}')
    for k in sorted(sa.elements(), key=str): print('   -', k)
    for k in sorted(sb.elements(), key=str): print('   +', k)
