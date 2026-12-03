# PY-005..PY-012, PY-020, PY-021, PY-025, PY-027, PY-029: jogos, fases, datas, situação
from base import *
import collections, re
S='par-1'; d=site(S)
P=pacote(S,'partidas')
def fases(t):
    js=jogos_db(S,t); c=collections.Counter(x[1] for x in js)
    return dict(c), len(js)
for t in ['1962','1963','1964','1965','1966']:
    f,n=fases(t); ed,e=site_ed(d,t)
    print('PY-005',t,n,f,'| site j',e['j'],'grupos',e['grupos'],'| Ovetense?',any('Ovetense' in (x[2],x[3]) for x in jogos_db(S,t)))
for t in ['1964','1965']:
    print('   ',t,[(r[1],r[2],r[8]) for r in cls_db(S,t)][:4])
for t in ['1961','1963']:
    print('PY-006',t,[(x[0],x[1],x[2],x[3],x[4],x[5]) for x in jogos_db(S,t) if x[1]!='Fase única' and x[1]!='Primeira fase'])
for t in ['2000','2004','2005']:
    f,n=fases(t); print('PY-007',t,n,f,'| Fernando?',[x[:4] for x in jogos_db(S,t) if 'Fernando de la Mora' in (x[2],x[3])][:2], '2 de Mayo?', [x[:4] for x in jogos_db(S,t) if '2 de Mayo' in (x[2],x[3])][:2])
for t in ['1981','1996','1997','1998','1999','2003']:
    f,n=fases(t); print('PY-008',t,f)
print('PY-009')
def dec(t,flt=lambda x: True):
    for x in jogos_db(S,t):
        if x[1] not in ('Fase única','Primeira fase','Apertura','Clausura','Segunda fase') and flt(x): print('   ',t,x[0],x[1],x[2],x[3],x[4],x[5])
for t in ['1967','1981','2000','2007','2015 Clausura','2020 Clausura']: dec(t)
lst=[]
for (t,) in q("select e.temporada from edicao e join competicao c on c.competicao_id=e.competicao_id where c.slug=?",S):
    c=collections.Counter()
    for x in jogos_db(S,t):
        if x[0]: c[(x[0],x[2])]+=1; c[(x[0],x[3])]+=1
    rep=[k for k,v in c.items() if v>1]
    if rep: lst.append((t,len(rep),sorted(rep)[:2]))
print('  clube 2+ jogos no mesmo dia:',len(lst),'edições',sum(x[1] for x in lst),'casos'); [print('    ',x) for x in lst]
print('PY-010',[x[:8] for x in jogos_db(S,'1960') if {x[2],x[3]}=={'Atlético Tembetary','Libertad'}], [(r[1],r[8]) for r in cls_db(S,'1960') if r[1] in ('Libertad','Atlético Tembetary')])
print('PY-011',[(r[1],r[10]) for r in cls_db(S,'1967') if r[10]])
print('PY-012')
for t in ['1994','2010 Clausura','2015 Clausura','2019 Clausura','2024 Clausura','2025 Clausura','2008 Clausura','2017 Clausura']:
    print('   ',t,[(r[1],r[10]) for r in cls_db(S,t) if r[10] and r[10] not in ('campeao','vice')])
ed,e=site_ed(d,'2024 Clausura'); print('   site mv 2024C',[(e['tab'][i][0],m) for i,m in enumerate(e['mv']) if m and m[1] not in (1,None)])
print('PY-020',[x for x in jogos_db(S,'2007') if x[0]=='2007-04-08' and 'Nacional de Asunción' in (x[2],x[3])][:1])
pid=q("select p.partida_id from partida p join clube m on m.clube_id=p.mandante_id where p.edicao_id=? and p.data='2007-04-08' and m.nome='Sportivo Trinidense'",eid(S,'2007'))
if pid: print('   gols',q("select c.nome,g.jogador,g.minuto from gol g join clube c on c.clube_id=g.clube_id where g.partida_id=?",pid[0][0]))
print('PY-021 gols com jogador só dígitos (pacote):',[ (g['temporada'] if 'temporada' in g else '', g.get('jogador')) for g in pacote(S,'gols') if re.fullmatch(r'\d+',g.get('jogador','').strip() or 'x')][:5])
print('   banco:',q("select count(*) from gol g join partida p on p.partida_id=g.partida_id join edicao e on e.edicao_id=p.edicao_id join competicao c on c.competicao_id=e.competicao_id where c.slug=? and g.jogador glob '[0-9]*' and g.jogador not glob '*[a-z]*'",S))
est=collections.Counter(p['estadio'] for p in P if p['estadio'])
print('PY-025 estádios com patrocinador:',[(k,v) for k,v in est.items() if re.search(r'ueno|UENO|Tigo',k)][:8])
print('   Giagni/Livieres:',[(k,v) for k,v in est.items() if 'Giagni' in k or 'Livieres' in k])
print('   banco:',q("select estadio,count(*) from partida p join edicao e on e.edicao_id=p.edicao_id join competicao c on c.competicao_id=e.competicao_id where c.slug=? and (estadio like '%ueno%' or estadio like '%Tigo%' or estadio like '%Giagni%' or estadio like '%Livieres%') group by estadio",S))
ed,e=site_ed(d,'2026 Apertura'); print('PY-027',ed, ed_db(S,'2026 Apertura'))
print('PY-029',[(x[0],x[2],x[3],x[4],x[5],x[6]) for x in jogos_db(S,'2005') if x[0] in ('2005-11-26',) or ('Olimpia' in (x[2],x[3]) and '12 de Octubre' in (x[2],x[3]))])
for p in P:
    if p['temporada']=='2005' and (('General Caballero' in p['mandante'] and p['visitante']=='Libertad') or ({'Olimpia','12 de Octubre'}=={p['mandante'],p['visitante']})):
        print('    ',p['data'],p['mandante'],p['visitante'],p['gols_mandante'],p['gols_visitante'],p['resultado_especial'],'|',p['gols_texto'][:80],'|',p['observacao'][:80])
