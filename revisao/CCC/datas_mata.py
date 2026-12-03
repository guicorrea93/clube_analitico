"""Jogos de mata-mata com a mesma data do último jogo da fase de liga anterior (data herdada: o título 'First Legs [May 15]' não é lido)."""
import csv, sys
from collections import defaultdict
LIGA=('Primeira fase','Fase única','Segunda fase','Terceira fase','Grupo do rebaixamento')
MATA=('Quartas de final','Semifinal','Final','Disputa do 3º lugar','Oitavas de final')
out=[]
for s in ['jam-1','cuw-1','hai-1','tri-1','sur-1']:
    ed=defaultdict(list)
    for r in csv.DictReader(open(f'data/coleta/{s}/pacote/partidas.csv',encoding='utf-8')): ed[r['temporada']].append(r)
    for t,J in ed.items():
        liga=[r['data'] for r in J if r['fase'] in LIGA and r['data']]
        if not liga: continue
        ult=max(liga)
        mata=[r for r in J if r['fase'] in MATA and r['data']]
        if len(mata)>=2 and sum(1 for r in mata if r['data']==ult)>=2:
            for r in mata:
                if r['data']==ult: out.append((s,t,r['fase'],r['data'],r['mandante'],r['visitante'],r['fonte_id']))
from collections import Counter
print(Counter((o[0],o[1]) for o in out))
w=csv.writer(open(sys.argv[1],'w',encoding='utf-8',newline=''))
w.writerow(['competicao','temporada','fase','data_no_banco','mandante','visitante','fonte_id'])
w.writerows(out)
print(len(out))
