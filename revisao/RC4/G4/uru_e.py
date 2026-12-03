# UY-017, QU-008, UY-018, UY-019: artilheiros (pacote, banco, site artof)
from base import *
S='uru-1'; d=site(S)
A={}
for r in pacote(S,'artilheiros'): A.setdefault(r['temporada'],[]).append(r)
def mostra(t):
    p=[(r['jogador'],r['clube'],r['gols']) for r in A.get(t,[])]
    db_=[(x[0],x[1],x[2]) for x in art_db(S,t)]
    ed,e=site_ed(d,t)
    print(t,'PAC',p[:3],'| DB',db_[:3],'| SITE artof',e.get('artof') if e else None, 'art', (e.get('art') or [])[:1] if e else None)
for t in ['2013/14','2014/15','2015/16','2017','2018','2019','2020','2021','2022','2023','2024','2025']: mostra(t)
print('--- 1900-1931')
for (t,) in q("select e.temporada from edicao e join competicao c on c.competicao_id=e.competicao_id where c.slug=? and e.ano_inicio<=1931 order by e.ano_inicio",S):
    p=A.get(t,[]); ed,e=site_ed(d,t)
    print(t, len(p), [(r['jogador'],r['gols']) for r in p][:2], 'site', e.get('artof') if e else None, len(art_db(S,t)))
print('--- UY-019')
for t in ['1935','1972','2005/06','1940','1945','2001','2009/10']: mostra(t)
