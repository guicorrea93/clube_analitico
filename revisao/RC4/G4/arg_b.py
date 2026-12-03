# AR-001 títulos; AR-014/016/017/018/019/020; AR-043/044; D-09c
from base import *
from collections import Counter
S='arg-1'; d=site(S)
c=Counter(x['campeao'] for x in d['ED'] if x['campeao'])
print('campeões distintos',len(c),'Estudiantes',c['Estudiantes'],'Est BA',c['Estudiantes de Buenos Aires'],'Belgrano',c['Belgrano'])
for t in ['1936 Copa de Oro','2026 Apertura','1891']:
    ed,e=site_ed(d,t); print(t,ed, ed_db(S,t))
print([ (r['temporada'],r['campeao'],r['vice'],r['observacao'][:200]) for r in pacote(S,'edicoes') if r['temporada'] in ('1891','2026 Apertura','1936 Copa de Oro')])
def jj(t,f):
    for x in jogos_db(S,t):
        if f(x): print('  ',t,x[:8], (x[8] or '')[:90])
jj('1997/98 Apertura', lambda x: {x[2],x[3]} in ({'River Plate','Rosario Central'},{'San Lorenzo','Huracán'}))
jj('1949', lambda x: x[0]=='1949-09-04' and 'Gimnasia La Plata' in (x[2],x[3]))
jj('1949', lambda x: x[1]!='Fase única')
jj('1975 Metropolitano', lambda x: x[6] or ({x[2],x[3]} in ({'Estudiantes','Huracán'},{'Banfield','River Plate'})))
jj('2016/17', lambda x: {x[2],x[3]} in ({'Lanús','Atlético Tucumán'},{'Lanús','Gimnasia La Plata'},{'Tigre','Atlético Tucumán'},{'Tigre','Gimnasia La Plata'}))
for t,cl in [('1988/89',['Independiente','Boca Juniors','Deportivo Español']),('2016/17',['Lanús','Gimnasia La Plata','Atlético Tucumán','Tigre']),('1975 Metropolitano',['River Plate','Huracán','Estudiantes','Banfield']),('1908',None),('1931 Liga',['Platense','Lanús']),('1965',['Racing Club','Estudiantes','Independiente'])]:
    rows=cls_db(S,t); tab={r[0]:r for r in site_tab(d,t)}
    for r in rows:
        if (cl and r[1] in cl) or (not cl):
            print('  ',t,r[:11],'| SITE',tab.get(r[1]))
ed,e=site_ed(d,'1988/89'); print('1988/89 pv',e['pv'], {k:e.get(k) for k in ('pe','pd','nota')}, ed)
