# tabela por fase (e grupo) dos jogos do pacote no commit: slug temporada [fase...]
import csv,io,subprocess,sys
from collections import defaultdict
slug,temp=sys.argv[1],sys.argv[2]; fs=sys.argv[3:]
c=sys.argv[0] and 'd7c683376'
rows=list(csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{slug}/pacote/partidas.csv'],capture_output=True).stdout.decode())))
rows=[r for r in rows if r['temporada']==temp]
print('fases:',sorted({(r['fase'],r['grupo']) for r in rows}))
for f in fs:
    t=defaultdict(lambda:[0]*6)
    for r in rows:
        if r['fase']!=f or r['gols_mandante']=='' : continue
        if r['resultado_especial'] in ('n/p','anulado'): continue
        gm,gv=int(r['gols_mandante']),int(r['gols_visitante'])
        for a,b,ga,gb in ((r['mandante'],r['visitante'],gm,gv),(r['visitante'],r['mandante'],gv,gm)):
            x=t[(r['grupo'],a)]; x[0]+=1; x[4]+=ga; x[5]+=gb
            if ga>gb: x[1]+=1
            elif ga==gb: x[2]+=1
            else: x[3]+=1
    print('##',f)
    for (g,cl),x in sorted(t.items(), key=lambda kv:(kv[0][0],-(3*kv[1][1]+kv[1][2]),-(kv[1][4]-kv[1][5]))):
        print(f'  {g:4} {cl:35} J{x[0]:3} {x[1]}-{x[2]}-{x[3]} {x[4]}-{x[5]} P{3*x[1]+x[2]} ppj {(3*x[1]+x[2])/x[0]:.3f}')
