# classificação da edição (novo x base x c91955e24) com as fases de cada clube: slug temporada
import csv,io,subprocess,sys
from collections import defaultdict
s,t=sys.argv[1],sys.argv[2]
def L(c,a): return list(csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{s}/pacote/{a}.csv'],capture_output=True).stdout.decode())))
cb={r['clube']:r['posicao'] for r in L('95cd0159e','classificacao_final') if r['temporada']==t}
cc={r['clube']:r['posicao'] for r in L('c91955e24','classificacao_final') if r['temporada']==t}
cn=[r for r in L('d7c683376','classificacao_final') if r['temporada']==t]
js=[r for r in L('d7c683376','partidas') if r['temporada']==t]
fc=defaultdict(lambda:defaultdict(int))
for j in js:
    for x in (j['mandante'],j['visitante']): fc[x][(j['fase'],j['grupo'])]+=1
print('fases:', [r for r in L('d7c683376','fases') if r['temporada']==t] and [(r['ordem'],r['fase'],r['tipo'],r['num_grupos']) for r in L('d7c683376','fases') if r['temporada']==t])
for r in cn:
    c=r['clube']; p=int(r['pontos'] or 0); jj=int(r['jogos'] or 0)
    print(r['posicao'],'b',cb.get(c),'c',cc.get(c),c,jj,p,f"{p/jj:.3f}" if jj else '',r['gols_pro'],r['gols_contra'],r['situacao'],dict(fc[c]))
