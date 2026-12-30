# Para cada linha "falta" (e partes sem slug) dos países da CONCACAF/OFC, procura nomes de grupo/fase/edição dos pacotes do país.
from carrega import *
import csv, os, re, collections, unicodedata
BASE='C:/Users/guilhermecorrea/Downloads/Gui/GitHub/clube_analitico/data/coleta'
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]',' ',s)
mine={'CONCACAF','OFC'}
paises={r['pais'] for r in new.values() if cf(r) in mine}
pac=collections.defaultdict(list)
for s in os.listdir(BASE):
    p=s.split('-')[0].upper()
    if p in paises and os.path.isdir(f'{BASE}/{s}/pacote'): pac[p].append(s)
info={}
for p,ss in pac.items():
    for s in ss:
        nomes=collections.defaultdict(set)
        try:
            for r in csv.DictReader(open(f'{BASE}/{s}/pacote/partidas.csv',encoding='utf-8')):
                for k in ('fase','grupo'):
                    if r.get(k): nomes[r[k]].add(r['temporada'])
        except Exception: pass
        try:
            for r in csv.DictReader(open(f'{BASE}/{s}/pacote/edicoes.csv',encoding='utf-8')):
                nomes['ED:'+r['nome_oficial']].add(r['temporada'])
        except Exception: pass
        info[s]=nomes
stop=set('league liga football soccer club division premier first second championship championnat de du la le des cup copa the of and fa national nacional futbol primera segunda torneo campeonato'.split())
out=[]
for i,r in new.items():
    if r['pais'] not in pac: continue
    q=onew.get(i)
    if q and q['coleta']=='temos': continue
    if not q and r['slug']: continue
    toks=set(norm(r['nome']).split())-stop
    toks={t for t in toks if len(t)>3 and not t.isdigit()}
    if not toks: continue
    for s in pac[r['pais']]:
        for n,temps in info[s].items():
            nt=set(norm(n).split())
            if toks<=nt:
                out.append((i, 'LISTA' if q else 'PARTE', r['inicio'], r['fim'], s, n, sorted(temps)[:3], len(temps)))
for o in out: print(*o, sep=' | ')
