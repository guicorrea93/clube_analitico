"""RC6/T12: RC5-376. Nas competições do seletor de REF, as edições sem pontuação (EDS.pv vazio) com jogos (EDS.j > 0), e
se os dados ainda trazem algo para os cartões de mandante/visitante (não trazem: o cartão é montado no index.html). Grava
SAIDA/rotas_sem_pontos.txt (slug#campeonato/<aba>/<id>, resumo com '!' para guardar o texto; nas copas só o resumo). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T12/sem_pontuacao.py SAIDA REF"""
import json, subprocess, sys, re, os
S, REF = sys.argv[1:3]
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
out = []; conta = {}
for s in sel:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    D = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for e in D['EDS']:
        if e.get('pv') in (None, 0, '') and (e.get('j') or 0) > 0:
            conta[s] = conta.get(s, 0) + 1
            out += [f"{s}#campeonato/resumo/{e['id']}!"] + ([] if s.endswith('-copa') else [f"{s}#campeonato/{a}/{e['id']}" for a in ('classificacao', 'jogos', 'duelo')])
open(os.path.join(S, 'rotas_sem_pontos.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(sum(conta.values()), 'edições em', len(conta), conta)
