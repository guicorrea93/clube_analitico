import csv,sys,os,re,unicodedata,collections
S=sys.argv[1]
def n(s):
    s=unicodedata.normalize('NFKD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9 ]',' ',s)
O=list(csv.DictReader(open(S+'/e7eb_ordem-de-importancia.csv',encoding='utf-8'),delimiter=';'))
C={r['id']:r for r in csv.DictReader(open(S+'/e7eb_competicoes.csv',encoding='utf-8'),delimiter=';')}
U=[r for r in O if r['conf']=='UEFA']
# pacotes por pais
pk_by_pais=collections.defaultdict(list)
for r in C.values():
    if r['slug'] and os.path.exists(f"data/coleta/{r['slug']}/pacote/partidas.csv"):
        pk_by_pais[r['pais']].append(r['slug'])
extra={'SRB':['yug-1'],'CRO':['yug-1'],'SVN':['yug-1'],'BIH':['yug-1'],'MKD':['yug-1'],'MNE':['yug-1'],'RUS':['urs-1'],'UKR':['urs-1'],'CZE':['tch-1'],'SVK':['tch-1'],'GER':['gdr-1']}
texts={}
def T(slug):
    if slug in texts: return texts[slug]
    s=collections.defaultdict(set)
    for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv',encoding='utf-8')):
        for k in ('fase','grupo'):
            if r[k]: s[n(r[k])].add(r['temporada'])
    p=f'data/coleta/{slug}/pacote/edicoes.csv'
    if os.path.exists(p):
        for r in csv.DictReader(open(p,encoding='utf-8')):
            for k in ('nome_oficial','formato'):
                if r.get(k): s[n(r[k])].add(r['temporada'])
    texts[slug]=s; return s
stop=set('liga league cup copa division divisao championship campeonato kupa kup pokal the de da do of i ii a b first second premier football fudbalska nogometna prva druga futbol'.split())
for r in U:
    if r['coleta']!='falta': continue
    p=r['pais']; slugs=set(pk_by_pais.get(p,[])+extra.get(p,[]))
    nm=n(re.sub(r'\(.*?\)','',r['nome'])).split()
    key=[w for w in nm if w not in stop and len(w)>3]
    if not key: continue
    for sl in slugs:
        if not os.path.exists(f'data/coleta/{sl}/pacote/partidas.csv'): continue
        hits=[(t,sorted(v)[:3],len(v)) for t,v in T(sl).items() if all(w in t for w in key)]
        if hits: print(r['camada'],r['id'],r['inicio'],r['fim'],'->',sl,hits[:3])
