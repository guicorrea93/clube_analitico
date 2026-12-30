# jogos com autores em gols.csv que não fecham com o placar; 0-0 com gols_texto (commit d7c683376 x 95cd0159e)
import csv,io,subprocess,sys
from collections import Counter,defaultdict
def L(c,s,a): return list(csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{s}/pacote/{a}.csv'],capture_output=True).stdout.decode())))
for s in sys.argv[1:]:
    for c in ('95cd0159e','d7c683376'):
        ps={r['id']:r for r in L(c,s,'partidas')}; gs=L(c,s,'gols')
        cnt=defaultdict(Counter)
        for g in gs: cnt[g['partida_id']][g['clube']]+=1
        bad=[]
        for i,k in cnt.items():
            p=ps.get(i)
            if not p: bad.append((i,'sem jogo')); continue
            if p['gols_mandante']=='' : continue
            m,v=int(p['gols_mandante']),int(p['gols_visitante'])
            if cnt[i][p['mandante']]>m or cnt[i][p['visitante']]>v or set(cnt[i])-{p['mandante'],p['visitante']}:
                bad.append((i,p['mandante'],m,p['visitante'],v,dict(cnt[i])))
        z=[i for i,p in ps.items() if p['gols_mandante']=='0' and p['gols_visitante']=='0' and (p['gols_texto'].strip() or cnt.get(i))]
        print(s,c,'gols',len(gs),'jogos com autores a mais',len(bad),bad[:6],'| 0-0 com autores',len(z),z[:8])
