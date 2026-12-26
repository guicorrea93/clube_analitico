"""Revisão UKR1/BLR1: as diferenças pacote x transfermarkt (data com 2+ dias, placar, mando) com a RSSSF como 3ª fonte.
Uso (raiz): python -I revisao/UKR1/desempate_rsssf.py ukr-1|blr-1 -> revisao/<GRUPO>/desempate_rsssf.txt (stdout)
Para cada diferença, procura na página da temporada da RSSSF (data/coleta/<slug>/rsssf/) o jogo do mesmo par com o mesmo
placar (nos dois mandos) e diz com quem a RSSSF concorda."""
import contextlib, csv, difflib, io, re, runpy, sys
from collections import Counter
sys.path.insert(0, 'revisao/UKR1')
import rsssf_jogos
hasattr(sys.stdout, 'reconfigure') and sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    sys.argv = ['x', SLUG]
    g = runpy.run_path('revisao/UKR1/comparar_tm.py')
norm = g['norm']
P = f'data/coleta/{SLUG}/pacote/'
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
nomes = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    ns = {r['clube']}
    for x in r['nomes_fonte'].split('|'):
        p = x.split(':')
        if len(p) >= 2:
            ns.add(p[1])
    nomes[r['clube']] = {norm(n) for n in ns}


def arq(t):
    if SLUG == 'ukr-1':
        a = int(t[:4]) + (1 if '/' in t else 0)
        if t == '1992':
            a = 1992
        return f'oekr{a % 100:02d}.html' if a < 2010 else f'oekr{a}.html'
    if t == '1995':
        return 'witr95b.html'
    a = int(t[:4]) + (1 if '/' in t else 0)
    return f'witr{a % 100:02d}.html' if a < 2010 else f'witr{a}.html'


cache = {}


def jogos(t):
    if t not in cache:
        e = eds[t]
        try:
            cache[t] = rsssf_jogos.ler(f'data/coleta/{SLUG}/rsssf/{arq(t)}', int(e['ano_inicio']), int(e['ano_fim']))
        except FileNotFoundError:
            cache[t] = []
    return cache[t]


def sim(raw, clube):
    r = norm(raw)
    best = 0
    for n in nomes.get(clube, {norm(clube)}):
        s = difflib.SequenceMatcher(None, r, n).ratio()
        if r.split() and n.split() and r.split()[0][:4] == n.split()[0][:4]:
            s += 0.3
            if len(r.split()) > 1 and len(n.split()) > 1 and r.split()[1][:1] == n.split()[1][:1]:
                s += 0.2
        best = max(best, s)
    return best


pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
clubes_t = {}
for j in pj:
    clubes_t.setdefault(j['temporada'], set()).update((j['mandante'], j['visitante']))
memo = {}


def qual(t, raw):
    """o clube da temporada que o nome da RSSSF mais parece (None se fraco)."""
    k = (t, raw)
    if k not in memo:
        sc = sorted(((sim(raw, c), c) for c in clubes_t[t]), reverse=True)
        memo[k] = sc[0][1] if sc and sc[0][0] >= 0.75 and (len(sc) < 2 or sc[0][0] - sc[1][0] > 0.05) else None
    return memo[k]


def acha(t, m, v, gm, gv):
    """jogo da RSSSF com o mesmo par e o mesmo placar; devolve (jogo, mesmo_mando) ou (None, None)."""
    for j in jogos(t):
        a, b = qual(t, j['m']), qual(t, j['v'])
        if (a, b) == (m, v) and str(j['gm']) == str(gm) and str(j['gv']) == str(gv):
            return j, True
        if (a, b) == (v, m) and str(j['gm']) == str(gv) and str(j['gv']) == str(gm):
            return j, False
    return None, None


def dentro(r, ds):
    a, b = g['d'](r['data']), g['d'](r['ult'] or r['data'])
    x = g['d'](ds)
    return (a - x).days <= 1 and (x - b).days <= 1


cont = Counter()
print('== datas: pacote x transfermarkt (2+ dias), com a RSSSF')
for t, j, x, dd in g['difs_data']:
    r, mesmo = acha(t, j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'])
    if not r or not r['data']:
        voto = 'rsssf sem o jogo/sem data'
    elif dentro(r, x['data']):
        voto = 'rsssf = tm'
    elif dentro(r, j['data']):
        voto = 'rsssf = pacote'
    else:
        voto = 'rsssf diferente dos dois'
    cont[voto] += 1
    print(f"{t}\t{j['mandante']} x {j['visitante']} {j['gols_mandante']}-{j['gols_visitante']}\tpacote {j['data']}\ttm {x['data']}\t"
          f"rsssf {r['data'] if r else '-'}{'..' + r['ult'] if r and r['ult'] and r['ult'] != r['data'] else ''}{' (marca na linha)' if r and r['propria'] else ''}\t{voto}\t{j['fonte']}")
print('resumo das datas', dict(cont))
c1 = Counter()
for t, j, x, dd in g['difs_data1']:
    r, mesmo = acha(t, j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'])
    if not r or not r['data'] or (r['ult'] and r['ult'] != r['data']):
        c1[(t[:3] + '0s', 'rsssf sem data única')] += 1
    elif r['data'] == x['data']:
        c1[(t[:3] + '0s', 'rsssf = tm')] += 1
    elif r['data'] == j['data']:
        c1[(t[:3] + '0s', 'rsssf = pacote')] += 1
    else:
        c1[(t[:3] + '0s', 'outra')] += 1
print('\n== datas com 1 dia de diferença, por década:', sorted(c1.items()))
print('\n== placar: pacote x transfermarkt, com a RSSSF')
for t, j, x, a, b in g['difs_placar']:
    ra = acha(t, j['mandante'], j['visitante'], *(a.split('-') if '-' in a else ('', '')))[0]
    rb = acha(t, j['mandante'], j['visitante'], x['gm'], x['gv'])[0]
    print(f"{t}\t{j['data']} {j['mandante']} x {j['visitante']}\tpacote {a}\ttm {b} ({x['data']})\trsssf: "
          f"{'= pacote ' + ra['linha'][:60] if ra else ''}{' | = tm ' + rb['linha'][:60] if rb else ''}{'nada' if not ra and not rb else ''}")
print('\n== mando dos pares (pacote x tm pela data)')
for t, j, x in g['difs_mando']:
    r, mesmo = acha(t, j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'])
    voto = 'rsssf sem o jogo' if r is None else ('rsssf = pacote' if mesmo else 'rsssf = tm')
    print(f"{t}\t{j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}\ttm {x['data']} {x['m']} {x['res']} {x['v']}\t"
          f"{voto}\t{r['linha'][:70] if r else ''} {r['data'] if r else ''}")
