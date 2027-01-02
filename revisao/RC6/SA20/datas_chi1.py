# SA20 (02/01/2027): as 791 datas da chi-1 (bcba5894 x 29166d9b6), só leitura
import csv, io, subprocess, sys
from collections import Counter, defaultdict
def ler(c, arq, slug='chi-1'):
    t = subprocess.run(['git','show',f'{c}:data/coleta/{slug}/pacote/{arq}.csv'],capture_output=True,check=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))
N, B = ler('bcba5894','partidas'), ler('29166d9b6','partidas')
ib = {r['id']:r for r in B}
print('colunas', list(N[0].keys()))
tipo = Counter(); ano = Counter(); fid = Counter()
mud = []
for r in N:
    o = ib[r['id']]
    if r['data']!=o['data']:
        tipo['vazio->data' if not o['data'] else ('data->vazio' if not r['data'] else 'data->outra')] += 1
        ano[r['temporada']] += 1; mud.append(r)
        fid[(o['fonte_id'][:25], r['fonte_id'][:40])] += 1
    for k in r:
        if k not in ('data','fonte_id') and r[k]!=o.get(k): print('  OUTRO CAMPO', r['id'], k, o.get(k), '->', r[k])
print(tipo); print(sorted(ano.items()))
for k,v in fid.most_common(8): print('  fonte_id', k, v)
# datas fora da janela e antes/depois da temporada
for r in mud:
    y = int(r['temporada'][:4]); d = r['data']
    if not (f'{y}-01-01' <= d <= f'{y+1}-03-31'): print('  FORA DA JANELA', r['id'], d, r['mandante'], r['visitante'])
# clube com 2 jogos no mesmo dia (novos)
def dois(rows):
    c = defaultdict(list)
    for r in rows:
        if r['data']:
            c[(r['data'], r['mandante'])].append(r['id']); c[(r['data'], r['visitante'])].append(r['id'])
    return {k:v for k,v in c.items() if len(v)>1}
db, dn = dois(B), dois(N)
novos = {k:v for k,v in dn.items() if k not in db}
print('clube com 2 jogos no dia: base', len(db), 'novo', len(dn), 'novos', len(novos))
for k,v in list(novos.items())[:30]: print('  ', k, v)
# ordem das datas por rodada: a data cresce com a rodada?
por = defaultdict(list)
for r in N:
    if r['temporada'] in ('1967','1969','1970') and r['data']: por[(r['temporada'], r['fase'], r.get('rodada',''))].append(r['data'])
prev = {}
for (t,f,rd) in sorted(por, key=lambda k:(k[0],k[1],int(k[2]) if k[2].isdigit() else 999)):
    ds = sorted(set(por[(t,f,rd)]))
    if len(ds)>3 or (ds[-1] > ds[0] and (int(ds[-1][8:])-int(ds[0][8:]))%31 > 7): print('  rodada espalhada', t, f, rd, ds)
for t in ('1967','1969','1970'):
    tot = [r for r in N if r['temporada']==t]; com = [r for r in tot if r['data']]
    print(t, 'com data', len(com), 'de', len(tot), Counter(r['fase'] for r in tot if not r['data']))
