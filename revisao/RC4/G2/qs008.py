import sys,re; sys.path.insert(0,'revisao/RC4/G2')
from comum import P,B
p=P('bra-sp-1'); b=B('bra-sp-1')
rx=re.compile(r"  DATA (\d{4}) pacote (\S+) (.+?) x (.+?) \| FPF (\S+)")
ok=okb=0; ruins=[]
for l in open('revisao/QS/fpf_comparar_saida.txt',encoding='utf-8'):
    m=rx.match(l)
    if not m: continue
    t,dold,ma,vi,dn=m.groups()
    xs=[x for x in p['pa'][t] if x['mandante']==ma and x['visitante']==vi and x['data'] in (dold,dn)]
    xb=[x for x in b['pa'][t] if x['mandante']==ma and x['visitante']==vi and x['data'] in (dold,dn)]
    if any(x['data']==dn for x in xs): ok+=1
    else: ruins.append((t,ma,vi,dold,dn,[x['data'] for x in xs]))
    if any(x['data']==dn for x in xb): okb+=1
print('pacote com data FPF',ok,'banco',okb,'faltam',ruins)
