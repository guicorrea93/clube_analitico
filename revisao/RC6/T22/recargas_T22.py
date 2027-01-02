"""RC6/T22 (02/01/2027; de RC6/T21/recargas_T21.py, sem mudança de regra; A d312a28a5, B 19c20a345). Antes: RC6/T21 (02/01/2027; novo, junta podio_mudou e posicoes_mudaram do T20): para as recarregadas, de A para B em painel/dados:
campeão, vice, 3º, co (ED, fora a nota); rebaixados (rb) e acesso (ac); edições com a ordem da classificação mudada (posição
e clube) e, à parte, as com só os números mudados (J V E D GP GC pontos ajuste); e o resto das chaves de EDS que mudaram.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/recargas_T21.py A B slug ..."""
import json, subprocess, sys
A_, B_ = sys.argv[1:3]
def P(rev, s):
    t = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
for s in sys.argv[3:]:
    A, B = P(A_, s), P(B_, s)
    ka = {(e['ano'], e.get('t')): e for e in A['ED']}; kb = {(e['ano'], e.get('t')): e for e in B['ED']}
    if set(ka) != set(kb): print(s, 'EDIÇÕES', sorted(set(ka) - set(kb), key=str), '->', sorted(set(kb) - set(ka), key=str))
    pod = [(k, c, ka[k].get(c), kb[k].get(c)) for k in sorted(set(ka) & set(kb), key=str) for c in sorted(set(ka[k]) | set(kb[k])) if c != 'nota' and ka[k].get(c) != kb[k].get(c)]
    ea = {e['id']: e for e in A['EDS']}; eb = {e['id']: e for e in B['EDS']}
    pos, num, rb, outros = [], [], [], {}
    for k, b in eb.items():
        a = ea.get(k)
        if a is None: continue
        if [(r[0], r[1]) for r in a['tab']] != [(r[0], r[1]) for r in b['tab']]:
            pos.append((k, [(r[1], r[0]) for r in a['tab'] if (r[0], r[1]) not in {(x[0], x[1]) for x in b['tab']}], '->', [(r[1], r[0]) for r in b['tab'] if (r[0], r[1]) not in {(x[0], x[1]) for x in a['tab']}]))
        elif a['tab'] != b['tab']:
            num.append((k, [(x, y) for x, y in zip(a['tab'], b['tab']) if x != y][:3]))
        for c in ('rb', 'ac'):
            if a.get(c) != b.get(c): rb.append((k, c, a.get(c), b.get(c)))
        for c in set(a) | set(b):
            if c not in ('tab', 'rb', 'ac') and a.get(c) != b.get(c): outros.setdefault(c, []).append(k)
    print(f'== {s}: pódio/ED mudou {len(pod)} | rb/ac {len(rb)}'); [print('   ED', *x) for x in pod]; [print('   RB', *x) for x in rb]
    print('   posições mudaram:', [p[0] for p in pos]); [print('     ', *p) for p in pos]
    print('   só números:', [n[0] for n in num]); [print('     ', n[0], json.dumps(n[1], ensure_ascii=False)[:600]) for n in num]
    print('   outras chaves de EDS:', {c: v[:12] for c, v in outros.items()})
