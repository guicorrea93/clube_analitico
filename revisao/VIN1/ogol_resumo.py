"""Resumo do cache do ogol da coleta (data/cache/ogol-vin-1/): jogos, datas, fases e clubes por edição."""
import json, glob, os, collections
B = 'data/cache/ogol-vin-1'
ed = {e['id']: e['nome'] for e in json.load(open(f'{B}/edicoes.json', encoding='utf-8'))}
for f in sorted(glob.glob(f'{B}/*.json')):
    n = os.path.basename(f)[:-5]
    if not n.isdigit():
        continue
    d = json.load(open(f, encoding='utf-8'))
    ds = sorted(x['data'] for x in d if x['data'])
    fases = collections.Counter(x['fase'] for x in d)
    cl = sorted(set([x['mandante'] for x in d] + [x['visitante'] for x in d]))
    print(ed.get(int(n)), n, len(d), ds[:1], ds[-1:], dict(fases), len(cl))
    print('   ', cl)
