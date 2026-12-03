# UY-014: datas das decisões (fases que não são liga) no banco; e clube com 2 jogos no mesmo dia
from base import *
import collections
S='uru-1'
LIGA={'Apertura','Clausura','Intermedio','Fase única','Clasificatorio','Torneo Clasificatorio','Liguilla','Primeira fase','Segunda fase'}
eds=['1994','1996','1997','1999','2000','2001','2002','2003','2004','2005','2005/06','2007/08','2008/09','2009/10','2013/14','2014/15','2015/16','2017','2018','2019','2020','2021','2022','2023','2025']
for t in eds:
    js=jogos_db(S,t)
    dec=[(x[0],x[1],x[2][:10],x[3][:10],x[4],x[5]) for x in js if x[1] not in LIGA]
    print(t, dec)
# varredura: clube 2+ jogos no mesmo dia (todas as edições)
tot=0; lst=[]
for (t,) in q("select e.temporada from edicao e join competicao c on c.competicao_id=e.competicao_id where c.slug=?",S):
    c=collections.Counter()
    for x in jogos_db(S,t):
        if x[0]:
            c[(x[0],x[2])]+=1; c[(x[0],x[3])]+=1
    rep=[k for k,v in c.items() if v>1]
    if rep: lst.append((t,len(rep),sorted(rep)[:3]))
print('edições com clube em 2 jogos no mesmo dia:',len(lst))
for x in lst: print(' ',x)
