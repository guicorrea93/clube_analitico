# SA21: os 244 jogos da chi-1 com o mando trocado pelo solofutbol (ec0e20ca): o estádio da linha do solofutbol é o do novo mandante?
import csv, io, re, html, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/chi-1/solofutbol/'
cache = {}
def linhas(parte):
    if parte not in cache:
        t = open(P + parte + '.htm', 'rb').read().decode('cp1252', 'replace')
        rs = re.findall(r'<tr\b.*?</tr>', t, flags=re.S | re.I)
        cache[parte] = [[re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip() for c in re.findall(r'<td\b.*?</td>', r, flags=re.S | re.I)] for r in rs]
    return cache[parte]
R = list(csv.DictReader(io.StringIO(subprocess.run(['git', 'show', 'ec0e20ca:data/coleta/chi-1/pacote/partidas.csv'], capture_output=True, check=True).stdout.decode('utf-8'))))
lig = [r for r in R if 'solofutbol:' in r['fonte_id']]
# casa de cada clube por temporada: estádio mais comum quando é o mandante do pacote
est = {}
casa = defaultdict(Counter)
for r in lig:
    m = re.search(r'solofutbol:(\S+):(\d+)', r['fonte_id']); L = linhas(m.group(1)); a = L[int(m.group(2)) - 1]
    est[r['id']] = a[1] if len(a) > 1 else ''
    casa[(r['temporada'], r['mandante'])][est[r['id']]] += 1
inv = [r for r in lig if r['observacao'].startswith('mando pelo solofutbol') or 'mando pelo solofutbol' in r['observacao']]
c = Counter(); fora = []
for r in inv:
    e = est[r['id']]
    home = casa[(r['temporada'], r['mandante'])].most_common(1)[0][0]
    homev = casa[(r['temporada'], r['visitante'])].most_common(1)[0][0] if casa[(r['temporada'], r['visitante'])] else ''
    if e == home and e != homev: c['estádio do novo mandante'] += 1
    elif e == home == homev: c['estádio dos dois (mesma casa)'] += 1
    else: c['outro'] += 1; fora.append((r['id'], r['fase'], r['mandante'], r['visitante'], e, 'casa m', home, 'casa v', homev))
print('jogos trocados', len(inv), dict(c))
for f in fora: print(' ', f)
