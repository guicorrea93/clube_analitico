# SA20: a tabela da página (tabelas_publicadas) fecha com os jogos do pacote? (chi-1 1969 Metropolitano, 1970 Nacional)
import csv, sys
from collections import defaultdict
part, tab = sys.argv[1], sys.argv[2]
for temp, fase in (('1969','Metropolitano'), ('1970','Nacional'), ('1970','Provincial'), ('1967','Fase única')):
    s = defaultdict(lambda: [0,0,0,0,0,0])
    for r in csv.DictReader(open(part, encoding='utf-8')):
        if r['temporada']!=temp or r['fase']!=fase or r['gols_mandante']=='' : continue
        gm, gv = int(r['gols_mandante']), int(r['gols_visitante'])
        for c, a, b in ((r['mandante'], gm, gv), (r['visitante'], gv, gm)):
            x = s[c]; x[0]+=1; x[1]+= a>b; x[2]+= a==b; x[3]+= a<b; x[4]+=a; x[5]+=b
    for r in csv.DictReader(open(tab, encoding='utf-8')):
        if r['temporada']==temp and r['fase']==fase:
            p = [int(r[k]) for k in ('jogos','vitorias','empates','derrotas','gols_pro','gols_contra')]
            c = s.get(r['clube'])
            if c != p: print(temp, fase, r['grupo'], r['clube'], 'página', p, 'jogos', c)
