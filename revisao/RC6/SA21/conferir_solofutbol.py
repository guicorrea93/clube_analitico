# SA21 (02/01/2027, 3ª): no ec0e20ca, mando e placar dos jogos ligados ao solofutbol.cl contra a linha citada (cópia do SA20)
import csv, io, re, html, subprocess, unicodedata, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/chi-1/solofutbol/'
MES = dict(ene=1,feb=2,mar=3,abr=4,may=5,jun=6,jul=7,ago=8,sep=9,set=9,oct=10,nov=11,dic=12)
cache = {}
def linhas(parte):
    if parte not in cache:
        t = open(P+parte+'.htm','rb').read().decode('cp1252','replace')
        rs = re.findall(r'<tr\b.*?</tr>', t, flags=re.S|re.I)
        cache[parte] = [[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',c))).strip() for c in re.findall(r'<td\b.*?</td>',r,flags=re.S|re.I)] for r in rs]
    return cache[parte]
def dt(s):
    m = re.match(r'^(\d{1,2})[-/](\d{1,2}|[a-zA-Z]{3})[-/](\d{2,4})$', s)
    if not m: return None
    d, me, a = m.groups(); me = int(me) if me.isdigit() else MES[me.lower()]; a = int(a); a = a+1900 if a<100 else a
    return f'{a:04d}-{me:02d}-{int(d):02d}'
ALIAS={'green cross':'deportes temuco','antofagsta':'antofagasta','conepcion':'concepcion'}
def n0(s): return unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
def n(s):
    x=n0(s); return ALIAS.get(x,x)
def parece(a, b):
    a, b = n(a), n(b)
    ta = set(re.findall(r'[a-z]{3,}', a)) - {'deportes','club','universidad','union','de','del'}
    tb = set(re.findall(r'[a-z]{3,}', b)) - {'deportes','club','universidad','union','de','del'}
    return bool(ta & tb) or a in b or b in a
t = subprocess.run(['git','show','ec0e20ca:data/coleta/chi-1/pacote/partidas.csv'],capture_output=True,check=True).stdout.decode('utf-8')
R = [r for r in csv.DictReader(io.StringIO(t)) if 'solofutbol:' in r['fonte_id']]
c = Counter(); prob = []
for r in R:
    ref = re.search(r'solofutbol:(\S+):(\d+)', r['fonte_id']); parte, ln = ref.group(1), int(ref.group(2))
    L = linhas(parte); a = L[ln-1]; b = L[ln] if ln < len(L) else []
    d = dt(a[0]) if a else None
    if d != r['data']: c['data difere'] += 1; prob.append(('DATA', r['id'], r['data'], a[:4])); continue
    if not (len(b)>3 and b[2] and not b[0]):
        b = next((x for x in L[ln:ln+6] if len(x)>3 and not x[0] and not x[1] and x[2] and x[3].isdigit()), b)
    m, v, gm, gv = a[2], b[2], a[3], b[3]
    if parece(m, r['mandante']) and parece(v, r['visitante']): lado = 'mesmo'; ok = (gm, gv) == (r['gols_mandante'], r['gols_visitante'])
    elif parece(m, r['visitante']) and parece(v, r['mandante']): lado = 'trocado'; ok = (gv, gm) == (r['gols_mandante'], r['gols_visitante'])
    else: lado = '?'; ok = False
    c[lado] += 1; c[(r['temporada'],r['fase'],lado)] += 1
    if not ok: prob.append((lado, r['id'], r['data'], r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante'], '| site', m, gm, gv, v))
print(len(R), dict(c))
for p in prob: print(' ', p)
