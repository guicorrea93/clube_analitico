"""Para cada edição com clube que jogou e está fora da classificação: o clube aparece em alguma tabela publicada do pacote?"""
import csv, sys
from collections import defaultdict
for s in sys.argv[1:]:
    P=f'data/coleta/{s}/pacote/'
    cl=defaultdict(set); jg=defaultdict(set); tb=defaultdict(lambda: defaultdict(set))
    for r in csv.DictReader(open(P+'classificacao_final.csv',encoding='utf-8')): cl[r['temporada']].add(r['clube'])
    for r in csv.DictReader(open(P+'partidas.csv',encoding='utf-8')):
        if r['fase'].startswith('Desempate'): continue
        jg[r['temporada']].update([r['mandante'],r['visitante']])
    for r in csv.DictReader(open(P+'tabelas_publicadas.csv',encoding='utf-8')):
        tb[r['temporada']][(r['fase'],r['grupo'],r['fonte'])].add(r['clube'])
    for t in jg:
        fora=jg[t]-cl[t]
        if not fora: continue
        achou={c:[f'{k[0]}/{k[1]}/{k[2][-22:]}({len(v)})' for k,v in tb[t].items() if c in v] for c in fora}
        em_tab=[c for c in fora if achou[c]]
        maior=max((len(v) for v in tb[t].values()),default=0)
        print(s,t,f'classif={len(cl[t])} maior_tabela={maior}','fora:',len(fora),'| em tabela publicada:',', '.join(f'{c} {achou[c][:1]}' for c in em_tab) or '-')
