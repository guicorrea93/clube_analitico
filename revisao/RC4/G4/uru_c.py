# UY-010, UY-011, UY-012, UY-013, UY-015, QU-006, UY-014: tabelas e jogos
from base import *
S='uru-1'; d=site(S)
cls={}
for r in pacote(S,'classificacao_final'): cls.setdefault(r['temporada'],[]).append(r)
P=pacote(S,'partidas')
def cl(t,clubes):
    for r in cls[t]:
        if r['clube'] in clubes: print('  PAC',t,r['posicao'],r['clube'],r['jogos'],r['vitorias'],r['empates'],r['derrotas'],r['gols_pro'],r['gols_contra'],r['pontos'],r['fonte'][:40],r['observacao'][:100])
    for x in cls_db(S,t):
        if x[1] in clubes: print('  DB ',t,x)
    for x in site_tab(d,t):
        if x[0] in clubes: print('  SITE',t,x)
print('UY-010 1908'); cl('1908',{'Bristol','Intrépido'})
for p in P:
    if p['temporada']=='1908' and {'Bristol','Intrépido'}=={p['mandante'],p['visitante']}: print('  jogo',p['data'],p['mandante'],p['visitante'],p['gols_mandante'],p['gols_visitante'],p['resultado_especial'],p['observacao'][:80])
print([x for x in jogos_db(S,'1908') if 'Bristol' in (x[2],x[3]) and 'Intrépido' in (x[2],x[3])])
print([x for x in site_jogos(d,'1908') if 'Bristol' in (x[1],x[2]) and 'Intrépido' in (x[1],x[2])])
print('UY-011 1951'); cl('1951',{'Nacional','Danubio','Central Español','Cerro','Peñarol'})
print('UY-012'); 
for t,cs in [('1913',{'Peñarol','Central Español'}),('1917',{'Peñarol'}),('1919',{'Universal'}),('1920',{'Peñarol'}),('1955',{'Sud América','Liverpool de Montevideo'}),('1991',{'Defensor Sporting','Bella Vista','Huracán Buceo'})]:
    cl(t,cs)
print('UY-013 Supercopa')
sup=[('2018','Peñarol','Nacional'),('2019','Nacional','Liverpool de Montevideo'),('2020','Nacional','Montevideo Wanderers'),('2021','Peñarol','Plaza Colonia'),('2022','Nacional','Liverpool de Montevideo'),('2023','Liverpool de Montevideo','Defensor Sporting'),('2024','Peñarol','Nacional'),('2025','Nacional','Peñarol')]
for t,m,v in sup:
    pf=[(p['data'],p['fase'],p['gols_mandante'],p['gols_visitante']) for p in P if p['temporada']==t and p['fase'] in ('Final','Supercopa') and {m,v}=={p['mandante'],p['visitante']}]
    dbf=[(x[0],x[1],x[4],x[5]) for x in jogos_db(S,t) if x[1] in ('Final','Supercopa') and {m,v}=={x[2],x[3]}]
    sf=[x for x in site_jogos(d,t) if x[0] in ('Final','Supercopa') and {m,v}=={x[1],x[2]}]
    print(' ',t,m,v,'PAC',pf,'DB',dbf,'SITE',sf, 'grupos', site_ed(d,t)[1]['grupos'])
print('UY-015 2020')
ds=sorted(p['data'] for p in P if p['temporada']=='2020' and p['fase']=='Apertura'); print('  apertura pac',ds[0],ds[-1],len(ds))
ds=sorted(x[0] for x in jogos_db(S,'2020') if x[1]=='Apertura'); print('  apertura db',ds[0],ds[-1],len(ds))
for f in ('Final do Apertura','Intermedio','Final do Intermedio','Clausura','Semifinal','Final'):
    ds=sorted(x[0] for x in jogos_db(S,'2020') if x[1]==f)
    if ds: print('  ',f,ds[0],ds[-1],len(ds))
print('QU-006 2005/06 rodadas 13/14 do Clausura')
for p in P:
    if p['temporada']=='2005/06' and p['fonte_id'].startswith('rsssf:uru06:') and 835<=int(p['fonte_id'].split(':')[-1])<=870:
        print('  ',p['data'],p['rodada'],p['fase'],p['mandante'],p['visitante'],p['fonte_id'])
