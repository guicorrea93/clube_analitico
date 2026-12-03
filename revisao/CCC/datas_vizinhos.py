"""Datas com ano provavelmente errado: na ordem da página (linha do fonte_id), compara a data de cada jogo com a mediana
das datas dos 12 jogos de cada lado; se a diferença passa de 180 dias e trocar o ano em +-1 deixa a data perto da mediana,
marca o jogo e propõe o ano trocado. Saída: CSV com competicao,temporada,pagina,linha,data_no_banco,data_proposta,mandante,visitante."""
import sqlite3, re, sys, datetime as dt
from collections import Counter, defaultdict
from statistics import median
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select co.slug,e.temporada,p.data,p.fonte_id,(select nome from clube where clube_id=p.mandante_id),(select nome from clube where clube_id=p.visitante_id)
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
where co.slug in ('jam-1','cuw-1','hai-1','tri-1','sur-1') and p.data>'' '''
ed=defaultdict(list)
for s,t,d,fid,m,v in c.execute(q):
    mm=re.match(r'rsssf:([^:]+):(\d+)',fid or '')
    try: D=dt.date.fromisoformat(d)
    except ValueError: continue
    ed[(s,t,mm.group(1) if mm else '')].append((int(mm.group(2)) if mm else 0, D, m, v))
out=[]; tot=Counter(); n_ed=Counter()
for (s,t,pg),J in sorted(ed.items()):
    J.sort(key=lambda x:x[0])
    n_ed[(s,t)]+=len(J)
    ords=[x[1].toordinal() for x in J]
    ini=median(ords[:10])
    if s=='hai-1' and t.startswith('2005/06 Troisi'):   # 3ª fase jogada de ago a nov de 2006 (haiti06, linha 524: 'two seasons are compressed')
        for (lin,D,m,v) in J:
            out.append((s,t,pg,lin,D.isoformat(),D.replace(year=D.year+1).isoformat(),m,v)); tot[(s,t)]+=1
        continue
    for i,(lin,D,m,v) in enumerate(J):
        if ords[i]-ini>380 or ini-ords[i]>120:   # bloco deslocado: mais de ~1 ano depois do começo da página, ou antes dele
            for k in (-1,1,-2):
                try: D2=D.replace(year=D.year+k)
                except ValueError: continue
                if -120<=D2.toordinal()-ini<=380:
                    out.append((s,t,pg,lin,D.isoformat(),D2.isoformat(),m,v)); tot[(s,t)]+=1; break
            else:
                out.append((s,t,pg,lin,D.isoformat(),'?',m,v)); tot[(s,t)]+=1
            continue
        viz=ords[max(0,i-12):i]+ords[i+1:i+13]
        if len(viz)<4: continue
        med=median(viz)
        dif=ords[i]-med
        if abs(dif)>180:
            for k in (-1,1,-2,2):
                try: D2=D.replace(year=D.year+k)
                except ValueError: continue
                if abs(D2.toordinal()-med)<120:
                    out.append((s,t,pg,lin,D.isoformat(),D2.isoformat(),m,v)); tot[(s,t)]+=1; break
            else:
                out.append((s,t,pg,lin,D.isoformat(),'?',m,v)); tot[(s,t)]+=1
for k,n in sorted(tot.items()): print(k[0],k[1],n,'de',n_ed[k])
print('total',sum(tot.values()))
with open(sys.argv[1],'w',encoding='utf-8') as f:
    f.write('competicao,temporada,pagina,linha,data_no_banco,data_proposta,mandante,visitante\n')
    for r in out: f.write(','.join(map(str,r))+'\n')
