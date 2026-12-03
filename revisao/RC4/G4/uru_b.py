# UY-006: classificação final = tabela anual (1994-2025): jogos por clube e topo, pacote x banco x site
from base import *
S='uru-1'
cls={}
for r in pacote(S,'classificacao_final'):
    cls.setdefault(r['temporada'],[]).append(r)
d=site(S)
for t in ['1994','1995','1996','1998','1999','2000','2001','2002','2003','2004','2006/07','2007/08','2008/09','2009/10','2010/11','2011/12','2012/13','2013/14','2014/15','2015/16','2017','2019','2020','2021','2022','2023','2024','2025']:
    p=cls[t]; J=sorted(set(r['jogos'] for r in p))
    db_=cls_db(S,t); tab=site_tab(d,t)
    top=[(r['clube'][:12],r['pontos'],r['ajuste_pontos']) for r in p[:6]]
    dtop=[(x[1][:12],x[8]) for x in db_[:6]]
    stop=[(x[0][:12],x[3]*3+x[4]+x[8]) for x in tab[:6]] if tab else None
    sj=sorted(set(x[2] for x in tab)) if tab else None
    print(t,'Jpac',J,'Jsite',sj,'|',top,'| db=pac?',[a[0] for a in top]==[b[0] for b in dtop],'site',stop)
