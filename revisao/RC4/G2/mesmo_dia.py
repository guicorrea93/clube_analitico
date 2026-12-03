import sys, collections; sys.path.insert(0,'revisao/RC4/G2')
from comum import P
slug=sys.argv[1]
p=P(slug)
tot=0; por=collections.Counter(); ex=[]
for t,lst in p['pa'].items():
    c=collections.Counter()
    for x in lst:
        if not x['data'] or x['data'].startswith('0000'): continue
        c[(x['data'],x['mandante'])]+=1; c[(x['data'],x['visitante'])]+=1
    for (d,cl),n in c.items():
        if n>1: tot+=1; por[t]+=1; ex.append((t,d,cl,n))
print('casos',tot); print(sorted(por.items()))
for e in ex[:200]: print(e)
