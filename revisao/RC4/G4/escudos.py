# UY-021, UY-022, AR-035, PY-016: clubes com/sem escudo pelo mapa ESCUDOS do painel/index.html
from base import *
import re, json, os
t=open(os.path.join(RAIZ,'painel','index.html'),encoding='utf-8').read()
m=re.search(r'const ESCUDOS = (\{.*?\});',t)
ESC=json.loads(m.group(1))
for S in ['uru-1','arg-1','par-1']:
    d=site(S); clubes=list(d['PART'])
    sem=[c for c in clubes if c not in ESC]
    print(S,'clubes',len(clubes),'com escudo',len(clubes)-len(sem),'sem',len(sem))
    print('  sem:',sorted(sem, key=lambda c:-len(d['PART'][c]))[:60])
for c in ['Deportivo Colonia','Independencia','River Plate de Montevideo','Huracán Buceo','12 de Octubre','Gimnasia de Jujuy','San Martín de Mendoza','Cipolletti','Presidente Hayes','Sport Colombia','Olimpia']:
    print(c, ESC.get(c))
