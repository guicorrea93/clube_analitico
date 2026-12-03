# AR-022 (ano), AR-023 (data copiada), AR-024 (data inválida), QU-002, QU-003, QU-005: datas no banco e no pacote
from base import *
import csv, collections, datetime, os
S='arg-1'
P=pacote(S,'partidas')
porfonte={}
for p in P:
    for f in p['fonte_id'].split():
        porfonte[f]=p
dbrows=q("""select e.temporada,p.data,m.nome,v.nome,p.fonte_id,f.nome,p.gols_mandante,p.gols_visitante from partida p join edicao e on e.edicao_id=p.edicao_id join competicao c on c.competicao_id=e.competicao_id
            join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id left join fase f on f.fase_id=p.fase_id where c.slug=?""",S)
dbf={}
for r in dbrows:
    for f in (r[4] or '').split(): dbf[f]=r
# AR-022
ok=dif=falta=0; amostra=[]; porT=collections.Counter(); porTok=collections.Counter()
for r in csv.DictReader(open(os.path.join(RAIZ,'revisao','QU','sim_ano_mudancas.tsv'),encoding='utf-8'),delimiter='\t'):
    x=dbf.get(r['fonte_id'])
    porT[r['temporada']]+=1
    if not x: falta+=1; continue
    if x[1]==r['data_nova']: ok+=1; porTok[r['temporada']]+=1
    else:
        dif+=1
        if len(amostra)<25: amostra.append((r['temporada'],r['jogo'],'nova',r['data_nova'],'banco',x[1],'antes',r['data_banco']))
print('AR-022: lista',ok+dif+falta,'banco=data_nova',ok,'diferente',dif,'fonte_id não achado',falta)
for a in amostra: print('  ',a)
print('  por edição (ok/total):',[(t,porTok[t],porT[t]) for t in porT if porTok[t]!=porT[t]])
# temporada 2018/19 e 1931 Liga, 1937: faixa de datas
for t in ['2018/19','1931 Liga','1937','1927','1928','1929','1930','2017/18','2019/20','1919 Amateurs','1977 Nacional']:
    ds=sorted(r[1] for r in dbrows if r[0]==t and r[1])
    print('  ',t,ds[0],ds[-1],len(ds))
# AR-024 datas inválidas
inv=[]
for r in dbrows:
    if r[1]:
        try: datetime.date.fromisoformat(r[1])
        except Exception: inv.append(r[:5])
print('AR-024 datas inválidas no banco:',inv)
invp=[(p['temporada'],p['data'],p['mandante'],p['visitante']) for p in P if p['data'] and not (lambda s: (lambda: datetime.date.fromisoformat(s)))(p['data']) ]
print('AR-024 2005/06 Apertura Newell x Estudiantes:',[r[:5] for r in dbrows if r[0]=='2005/06 Apertura' and r[2]=="Newell's Old Boys" and r[3]=='Estudiantes'])
print('  2019/20 em 29/02:',[r[:4] for r in dbrows if r[0]=='2019/20' and r[1] and r[1][5:]=='02-29'])
# AR-023 / UY-014 tipo: clube com 2+ jogos na mesma data, por edição
lst=[]
byT=collections.defaultdict(list)
for r in dbrows: byT[r[0]].append(r)
for t,rs in byT.items():
    c=collections.Counter()
    for r in rs:
        if r[1]: c[(r[1],r[2])]+=1; c[(r[1],r[3])]+=1
    rep=[k for k,v in c.items() if v>1]
    if rep: lst.append((t,len(rep),sorted(rep)[:2]))
print('AR-023: edições com clube em 2+ jogos no mesmo dia:',len(lst),'casos',sum(x[1] for x in lst))
for x in sorted(lst): print('   ',x)
def j(t,f):
    for r in byT[t]:
        if f(r): print('   ',t,r[1],r[5],r[2],r[3],r[6],r[7],r[4][:40])
print('AR-023 casos citados')
j('1929',lambda r: r[5] not in ('Primeira fase','Fase única') )
j('1990/91',lambda r: r[5] not in ('Apertura','Clausura','Fase única') and 'Apertura' not in (r[5] or '') )
j('2006/07 Apertura',lambda r: r[5]!='Fase única')
j('1939',lambda r: r[5]!='Fase única')
j('2003/04 Clausura',lambda r: r[1] and r[1]<='2004-03-05')
j('1920 Asociación',lambda r: 'Boca Juniors' in (r[2],r[3]) and r[1]>='1920-07-01')
print('QU-003')
j('2025 Clausura',lambda r: {r[2],r[3]} in ({'Boca Juniors','River Plate'},{'Sarmiento','Rosario Central'}))
j('2009/10 Clausura',lambda r: {r[2],r[3]}=={'Boca Juniors','River Plate'})
j('2010/11 Apertura',lambda r: {r[2],r[3]}=={'Independiente','Tigre'})
print('QU-002')
for t in ['1928','1930','1919 Asociación','1937']:
    ds=sorted(r[1] for r in byT[t] if r[1]); print('   ',t,ds[0],ds[-1])
j('1937',lambda r: {r[2],r[3]}=={'Boca Juniors','River Plate'})
print('QU-005')
j('1945',lambda r: 'Boca Juniors' in (r[2],r[3]) and ({r[2],r[3]}&{'River Plate','Gimnasia La Plata'}))
j('1954',lambda r: {r[2],r[3]}=={'Boca Juniors','Ferro Carril Oeste'})
j('1977 Metropolitano',lambda r: {r[2],r[3]}=={'Boca Juniors','Vélez Sarsfield'})
j('1989/90',lambda r: {r[2],r[3]}=={'Boca Juniors','Deportivo Mandiyú'} or {r[2],r[3]}=={'Boca Juniors',"Newell's Old Boys"})
