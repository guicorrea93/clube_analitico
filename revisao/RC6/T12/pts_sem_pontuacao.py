"""RC6/T12: achado novo. Edições sem pontuação (EDS.pv vazio) em que o index.html de REF mostra a coluna Pts (semPts falso:
sem mata e sem várias fases, ou com po): o cabeçalho tem a dica 'vitória = null pontos' e cada linha sem r[10] mostra
ptsE = null*V + 1*E + 0*D (null vira 0 no JS). Conta por competição e dá exemplos. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T12/pts_sem_pontuacao.py REF"""
import json, subprocess, sys, re, collections
REF = sys.argv[1]
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
c = collections.Counter(); ex = []
for s in sel:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    D = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for e in D['EDS']:
        if e.get('pv') not in (None, '') or not e.get('tab'): continue
        if e.get('mata') or (len(e.get('disputa') or []) > 1 and not e.get('po')): continue
        linhas = [r for r in e['tab'] if r[1] is not None and not (len(r) > 10 and r[10])]
        c[s] += 1
        if linhas and len(ex) < 400: ex.append((s, e['ano'], e.get('t'), len(linhas), [(r[0], (r[4] or 0) + (r[8] if len(r) > 8 and r[8] else 0)) for r in linhas[:3]]))
print(sum(c.values()), 'edições em', len(c), dict(c)); print(sum(1 for x in ex), 'com linha numérica'); [print(*x, sep='\t') for x in ex[:15]]
