"""Maior bloco de linhas de tabela ('  1.Nome ...') em cada página da RSSSF usada numa edição, x tamanho da classificação."""
import csv, re, sys, glob
from collections import defaultdict
s=sys.argv[1]
P=f'data/coleta/{s}/pacote/'
cl=defaultdict(int); pag={}
for r in csv.DictReader(open(P+'classificacao_final.csv',encoding='utf-8')): cl[r['temporada']]+=1
for r in csv.DictReader(open(P+'partidas.csv',encoding='utf-8')):
    m=re.match(r'rsssf:([^:]+):',r['fonte_id'] or '')
    if m: pag.setdefault(r['temporada'],m.group(1))
for r in csv.DictReader(open(P+'classificacao_final.csv',encoding='utf-8')):
    m=re.search(r'RSSSF \((\w+)\)',r['fonte'] or '')
    if m: pag.setdefault(r['temporada'],m.group(1))
alvo=sys.argv[2:]
for t in alvo:
    p=pag.get(t)
    if not p: print(t,'sem página'); continue
    L=re.sub(r'<[^>]+>','',open(f'data/coleta/{s}/rsssf/{p}.html','rb').read().decode('latin-1')).splitlines()
    blocos=[]; cur=[]; tit=''
    for i,l in enumerate(L):
        if re.match(r'^\s*(\d{1,2}|-)\.\s*\S',l) and not re.match(r'^\s*\d+\.\s*\d+\.',l):
            if not cur: tit=next((L[k].strip() for k in range(i-1,max(i-4,0),-1) if L[k].strip()),'')
            cur.append(l)
        elif re.match(r'^\s*[-\s]{6,}$',l) and cur: continue
        elif re.match(r'^\s+\S',l) and cur and not re.search(r'\d+-\s*\d+',l): continue
        else:
            if cur: blocos.append((len(cur),tit[:45],i)); cur=[]
    if cur: blocos.append((len(cur),tit[:45],len(L)))
    big=sorted(blocos,reverse=True)[:3]
    print(f'{t:9} {p:10} classif={cl[t]:2}  maiores tabelas da página: {big}')
