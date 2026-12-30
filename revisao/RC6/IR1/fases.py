import csv,collections,sys,re
slug=sys.argv[1]; tpat=re.compile(sys.argv[2]) if len(sys.argv)>2 else None; fpat=re.compile(sys.argv[3],re.I) if len(sys.argv)>3 else None
c=collections.Counter()
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv',encoding='utf-8')):
    t=r['temporada']
    if tpat and not tpat.search(t): continue
    if fpat and not fpat.search(r['fase']+'|'+r['grupo']): continue
    c[(t,r['fase'],r['grupo'])]+=1
for k,v in sorted(c.items()): print(k,v)
