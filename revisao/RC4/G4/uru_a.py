# UY-001/003/004/005/007/008: campeão, vice e 3º no pacote, banco e site
from base import *
S='uru-1'
ped={r['temporada']:r for r in pacote(S,'edicoes')}
cls={}
for r in pacote(S,'classificacao_final'):
    cls.setdefault(r['temporada'],[]).append(r)
d=site(S)
def linha(t):
    p=ped.get(t); e=ed_db(S,t); ed,es=site_ed(d,t)
    c3p=[r['clube'] for r in cls.get(t,[]) if r['posicao']=='3']
    c3d=[r[1] for r in cls_db(S,t) if r[0]==3]
    print(t,'| PAC',p['campeao'] if p else None,'/',p['vice'] if p else None,'/3º',c3p,'| obs',(p['observacao'][:120] if p else ''),
          '| DB',e[1:3] if e else None,'3º',c3d,'| SITE',(ed['campeao'],ed['vice'],ed['terceiro'],ed.get('nota','')[:80]) if ed else None)
for t in ['1923 FUF','1924 FUF','1926','1923','1924','1948','1947','1954']:
    linha(t)
print('--- vices/3os UY-004/005')
for t in ['1911','1994','1995','1996','1997','1998','2000','2001','2002','2004','2007/08','2008/09','2010/11','2011/12','2013/14','2014/15','2019','2020','2021','2024','2025']:
    linha(t)
# títulos no site
from collections import Counter
c=Counter(x['campeao'] for x in d['ED'] if x['campeao'])
print('titulos site', c.most_common(5), 'Wanderers', c['Montevideo Wanderers'], 'edicoes', len(d['ED']))
print('cartoes', d['TX']['cartoes'][:600])
