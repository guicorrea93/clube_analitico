"""D-228: para cada jogo que perdeu a data (base 06582ab0 x atual), mostra o cabeçalho da rodada na página da fonte.
python datas_perdidas.py <base_dir> <atual_dir> <slug> [max_por_temporada]"""
import csv, sys, os, re, glob
from collections import defaultdict
B, A, slug = sys.argv[1:4]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
K = lambda r: (r['temporada'], r['mandante'], r['visitante'], r['gols_mandante'], r['gols_visitante'])
ib = {}
for r in csv.DictReader(open(os.path.join(B, slug, 'partidas.csv'), encoding='utf-8')):
    ib.setdefault(K(r), r)
cache = {}
def pagina(nome):
    if nome in cache: return cache[nome]
    acha = glob.glob(f'data/coleta/*/rsssf/{nome}.html') + glob.glob(f'data/coleta/{slug}/wikipedia/{nome}.txt') + glob.glob(f'data/coleta/*/wikipedia/{nome}.txt')
    cache[nome] = open(acha[0], encoding='utf-8', errors='replace').read().split('\n') if acha else None
    return cache[nome]
vistos = defaultdict(int); tot = defaultdict(int); semint = []
for r in csv.DictReader(open(os.path.join(A, slug, 'partidas.csv'), encoding='utf-8')):
    b = ib.get(K(r))
    if not b or not b['data'] or r['data']:
        continue
    tot[r['temporada']] += 1
    if 'data entre' not in r['observacao']:
        semint.append((r['id'], b['data'], r['mandante'], r['visitante'], r['observacao'][:100]))
    if vistos[r['temporada']] >= mx: continue
    vistos[r['temporada']] += 1
    m = re.match(r'(rsssf|wikipedia):([^:]+):(\d+)', r['fonte_id'])
    cab = ''
    if m:
        L = pagina(m.group(2))
        if L:
            n = int(m.group(3))
            for k in range(n - 1, max(0, n - 60), -1):
                if re.search(r'\[[A-Z][a-z]{2}[^\]]*\]|Round|Fecha|fecha', L[k]):
                    cab = f'l.{k+1}: ' + L[k].strip()[:110]; break
            lin = L[n-1].strip()[:80] if n-1 < len(L) else ''
            cab += f' || l.{n}: {lin}'
    print(r['temporada'], r['id'], 'base', b['data'], r['mandante'], 'x', r['visitante'], '|', r['observacao'][:70], '|', cab)
print('por temporada:', dict(tot))
print('perderam a data SEM nota "data entre":', len(semint))
for x in semint: print('  ', x)
