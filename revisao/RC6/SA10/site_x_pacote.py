"""Campeão, vice e 3º do site (dados/<slug>.js, ED) x pacote atual. python site_x_pacote.py <site.js> <pacote_dir>"""
import json, sys, csv, os, re
js, P = sys.argv[1:3]
t = open(js, encoding='utf-8').read()
d = json.loads(t[t.index('{'):t.rstrip().rstrip(';').rindex('}') + 1])
ed = {}
for e in d['ED']:
    k = (str(e['ano']) + (' ' + e['comp'] if e.get('comp') else '')).strip()
    ed[k] = e
pe = {r['temporada']: r for r in csv.DictReader(open(os.path.join(P, 'edicoes.csv'), encoding='utf-8'))}
cl = {}
for r in csv.DictReader(open(os.path.join(P, 'classificacao_final.csv'), encoding='utf-8')):
    if r['posicao'] == '3': cl[r['temporada']] = r['clube']
def norm(x): return x.replace('/', '-')
idx = {}
for k in ed: idx[norm(k)] = k
n = 0
for t_, r in pe.items():
    k = idx.get(norm(t_))
    if not k:
        # tenta pelo ano + comp
        cands = [x for x in ed if norm(x).startswith(norm(t_)[:4]) and norm(t_)[5:].lower() in norm(x).lower()]
        k = cands[0] if len(cands) == 1 else None
    if not k:
        print('SEM NO SITE', t_); continue
    e = ed[k]
    for a, b, nome in ((e.get('campeao') or '', r['campeao'], 'campeao'), (e.get('vice') or '', r['vice'], 'vice'), (e.get('terceiro') or '', cl.get(t_, ''), '3º')):
        if a != b:
            n += 1; print(f'{t_} {nome}: site {a!r} x pacote {b!r}')
print('diferenças:', n, '| edições no site:', len(ed), 'no pacote:', len(pe))
print('chaves ED:', list(d.keys()))
