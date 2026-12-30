# -*- coding: utf-8 -*-
"""IT1: lista as edições de um pacote (data/coleta/<slug>/pacote/edicoes.csv) com o número de jogos
(partidas.csv) por temporada, e as fases/grupos que casam um filtro opcional.
Uso: python edicoes_pacote.py <slug> [de] [ate] [filtro_fase]   (só leitura)"""
import csv, sys, collections, os
slug = sys.argv[1]
de = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else 0
ate = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] else 9999
filtro = sys.argv[4].lower() if len(sys.argv) > 4 else ''
base = os.path.join('data', 'coleta', slug, 'pacote')
jogos = collections.Counter(); fases = collections.defaultdict(collections.Counter)
p = os.path.join(base, 'partidas.csv')
if os.path.exists(p):
    for r in csv.DictReader(open(p, encoding='utf-8')):
        jogos[r['temporada']] += 1
        fases[r['temporada']][(r['fase'] + ' | ' + r['grupo']).strip(' |')] += 1
for r in csv.DictReader(open(os.path.join(base, 'edicoes.csv'), encoding='utf-8')):
    try: a = int(r['ano_inicio'])
    except ValueError: a = -1
    if de <= a <= ate:
        fs = fases.get(r['temporada'], {})
        if filtro:
            fs = {k: v for k, v in fs.items() if filtro in k.lower()}
        print('%s | %s-%s | %s | jogos=%d | %s | %s' % (r['temporada'], r['ano_inicio'], r['ano_fim'], r['nome_oficial'],
              jogos.get(r['temporada'], 0), r['campeao'], '; '.join('%s:%d' % kv for kv in sorted(fs.items()))[:300]))
