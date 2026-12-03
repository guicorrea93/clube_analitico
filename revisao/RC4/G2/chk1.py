"""RC4 G2: checagens SP (bra-sp-1). Só leitura."""
import sys, collections; sys.path.insert(0,'revisao/RC4/G2')
sys.stdout.reconfigure(encoding='utf-8')
from comum import P,B,S,con
p=P('bra-sp-1'); b=B('bra-sp-1'); s=S('bra-sp-1')
def tabs(t, clubes=None, n=None):
    for nm,src in (('P',p['cf'][t]),('B',b['cf'][t])):
        for r in src[:n] if n else src:
            if clubes is None or r['clube'] in clubes:
                print(f"  CF{nm}",r['posicao'],r['clube'],r['jogos'],r['vitorias'],r['empates'],r['derrotas'],r['gols_pro'],r['gols_contra'],'pts',r['pontos'],'aj',r['ajuste_pontos'],r['situacao'])
    se=s['eds'].get(t)
    if se:
        pv=se['e']['pv']
        for r in se['tab'][:n] if n else se['tab']:
            if clubes is None or r[0] in clubes: print('  CFS',r,'pts',pv*r[3]+r[4]+(r[8] or 0))
def njogos(t):
    se=s['eds'].get(t)
    return len(p['pa'][t]), len(b['pa'][t]), (se['e']['j'] if se else None), len(p['cf'][t]), len(b['cf'][t]), (len(se['tab']) if se else None)
print('== SP-004 2026', '2026' in p['ed'], '2026' in b['ed'], '2026' in s['ed'], njogos('2026'))
print('== SP-005 temporadas 1933/1934', [t for t in p['ed'] if t.startswith('193') and t[:4] in('1933','1934')], [t for t in s['ed'] if t[:4] in ('1933','1934')])
print('== SP-006 clubes 1970,72,73,74', [(t,njogos(t)) for t in ('1970','1972','1973','1974')])
print('== SP-008 2024 fases P', sorted({x['fase'] for x in p['pa']['2024']}), 'B', sorted({x['fase'] for x in b['pa']['2024']}), 'S', s['eds']['2024']['e']['grupos'])
for x in p['pa']['2024']:
    if x['fase'] in ('Final','Semifinal'): print('  ',x['data'],x['fase'],x['mandante'],x['gols_mandante'],x['gols_visitante'],x['visitante'])
print('   2025 fases P', sorted({x['fase'] for x in p['pa']['2025']}), 'S', s['eds']['2025']['e']['grupos'])
print('== SP-009 1927 APEA'); t='1927 APEA'
print('  Corinthians x Corinthians', [ (x['data'],x['mandante'],x['visitante']) for x in p['pa'][t] if x['mandante']==x['visitante']])
print('  Palmeiras x Corinthians 21/08', [ (x['data'],x['gols_mandante'],x['gols_visitante']) for x in p['pa'][t] if {x['mandante'],x['visitante']}=={'Palmeiras','Corinthians'}])
print('  Corinthians de SA jogos', sum(1 for x in p['pa'][t] if 'Corinthians de Santo André' in (x['mandante'],x['visitante'])), sum(1 for x in b['pa'][t] if 'Corinthians de Santo André' in (x['mandante'],x['visitante'])))
tabs(t, n=4); print('  jogos', njogos(t))
print('== SP-010 1927 LAF', njogos('1927 LAF')); tabs('1927 LAF')
print('== SP-011 1928 LAF', njogos('1928 LAF'), 'LAF:', [x for x in p['pa']['1928 LAF'] if 'LAF' in (x['mandante'],x['visitante'])], [x for x in b['pa']['1928 LAF'] if x['mandante'] is None or x['visitante'] is None or 'LAF'==x['visitante']])
c=con(); print('  clube LAF no banco', c.execute("select clube_id,nome from clube where nome='LAF'").fetchall())
print('  CUR', s['raw']['CUR']['jogos']['goleada'], s['raw']['CUR']['jogos']['mais_gols'])
print('  1928 LAF site g', s['eds']['1928 LAF']['e']['g'])
print('== SP-012 1942', njogos('1942'))
for x in p['pa']['1942']:
    if {x['mandante'],x['visitante']}=={'Palmeiras','Corinthians'}: print('  P',x['data'],x['mandante'],x['gols_mandante'],x['gols_visitante'],x['visitante'],x['observacao'][:60])
for x in b['pa']['1942']:
    if {x['mandante'],x['visitante']}=={'Palmeiras','Corinthians'}: print('  B',x['data'],x['mandante'],x['gols_mandante'],x['gols_visitante'],x['visitante'])
for x in s['eds']['1942']['jogos']:
    if {x['mandante'],x['visitante']}=={'Palmeiras','Corinthians'}: print('  S',x)
tabs('1942', n=4)
print('== SP-013 1930'); tabs('1930', n=5)
print('== SP-014 1988', njogos('1988'), [x for x in p['pa']['1988'] if x['mandante']==x['visitante']], [r['clube'] for r in b['cf']['1988'] if r['clube'] in('Ponte Preta','Bandeirante-SP')])
print('== SP-016 1908/1909'); tabs('1908',{'Americano-SP','CA Internacional-SP'}); tabs('1909',{'Germânia'})
print('   1905/1910 awd', [(t,sum(1 for x in p['pa'][t] if x['resultado_especial']=='awd'),sum(1 for x in b['pa'][t] if x['resultado_especial']=='awd')) for t in ('1905','1906','1908','1909','1910')])
print('   total jogos', sum(len(v) for v in p['pa'].values()), sum(len(v) for v in b['pa'].values()), sum(e['j'] for e in s['raw']['EDS']))
print('== SP-017'); tabs('1971',n=5); tabs('1984',{'São Paulo','Palmeiras'}); tabs('2008',n=4)
print('== SP-018 1929 LAF'); tabs('1929 LAF')
print('== SP-019 totais')
for t in ['1916 LPF','1920','1921','1928 APEA','1935 APEA','1957','1958','1960','1977','1999','2002','2016']:
    pa=p['pa'][t]; g=sum(int(x['gols_mandante'])+int(x['gols_visitante']) for x in pa if x['gols_mandante']!='' and x['gols_visitante']!='')
    com=sum(1 for x in pa if x['gols_mandante']!='')
    print(' ',t,'jogos P/B/S',njogos(t)[:3],'com placar P',com,'gols P',g,'S',s['eds'][t]['e']['g'],'num_clubes P',p['ed'][t]['num_clubes'],'B',b['ed'][t]['num_clubes'])
