"""RC6/OC3 (24/12/2026): varreduras simples do brief no pacote (clube x ele mesmo, jogo repetido, clube com 2 jogos no
mesmo dia, vice sem campeão (D-31), data fora da temporada, nome só com dígitos ou caractere quebrado, ano 0000).
Só leitura. Uso: python -I revisao/RC6/OC3/varreduras_simples.py <pasta_pacote> [<pasta_pacote> ...]"""
import csv, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
for P in sys.argv[1:]:
    J = list(csv.DictReader(open(P + '/partidas.csv', encoding='utf-8')))
    E = {e['temporada']: e for e in csv.DictReader(open(P + '/edicoes.csv', encoding='utf-8'))}
    r = Counter()
    ex = {}
    def a(k, t):
        r[k] += 1; ex.setdefault(k, t)
    for j in J:
        if j['mandante'] == j['visitante']: a('clube x ele mesmo', j['id'])
        for x in (j['mandante'], j['visitante']):
            if re.fullmatch(r'[\d\s]+', x) or '\ufffd' in x or 'Ã' in x: a('nome quebrado', x)
        if j['data'].startswith('0000'): a('ano 0000', j['id'])
        e = E[j['temporada']]
        if j['data'] and not (int(e['ano_inicio']) <= int(j['data'][:4]) <= int(e['ano_fim'] or e['ano_inicio'])):
            a('data fora da temporada', j['id'] + ' ' + j['data'])
    d = Counter((j['temporada'], j['fase'], j['data'], j['mandante'], j['visitante']) for j in J if j['data'])
    for k, n in d.items():
        if n > 1: a('jogo repetido (mesmo dia, mesmos clubes)', str(k))
    dia = Counter((j['data'], x) for j in J if j['data'] for x in (j['mandante'], j['visitante']))
    for k, n in dia.items():
        if n > 1: a('clube com 2 jogos no mesmo dia', str(k))
    for t, e in E.items():
        if e['vice'] and not e['campeao']: a('vice sem campeão (D-31)', t)
        if (e['ano_inicio'] or '').startswith('0000'): a('ano 0000', t)
    print(P, dict(r) or 'nada', ex)
