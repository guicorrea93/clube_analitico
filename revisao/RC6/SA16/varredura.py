# clube com 2 jogos no mesmo dia, clube x ele mesmo, jogo repetido: novos no d7c683376 contra 95cd0159e
import csv,io,subprocess,sys
from collections import Counter
def L(c,s): return list(csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{s}/pacote/partidas.csv'],capture_output=True).stdout.decode())))
def var(rows):
    d=Counter(); rep=Counter(); eu=set()
    for r in rows:
        if r['data']:
            for x in (r['mandante'],r['visitante']): d[(r['data'],x)]+=1
            rep[(r['data'],r['mandante'],r['visitante'])]+=1
        if r['mandante']==r['visitante']: eu.add(r['id'])
    return {k for k,v in d.items() if v>1}, {k for k,v in rep.items() if v>1}, eu
for s in sys.argv[1:]:
    a=var(L('95cd0159e',s)); b=var(L('d7c683376',s))
    print(s, 'dois no dia: novos', sorted(b[0]-a[0]), 'saíram', sorted(a[0]-b[0]), '| repetidos novos', sorted(b[1]-a[1]), '| x ele mesmo', sorted(b[2]))
