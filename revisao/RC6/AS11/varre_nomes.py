import csv,sys,re,collections
# uso: varre_nomes.py <pasta_pacote> [termos...]
d=sys.argv[1]
rows=list(csv.DictReader(open(d+'/gols.csv',encoding='utf-8')))
ctrl=[r for r in rows if re.search(r'[\x00-\x1f\x7f-\x9f�]',r.get('jogador',''))]
print('gols',len(rows),'com caractere de controle/substituicao:',len(ctrl))
for r in ctrl[:15]: print('  ',r['partida_id'],r['clube'],repr(r['jogador']))
c=collections.Counter(r['jogador'] for r in rows)
for t in sys.argv[2:]:
    print(t,':',{k:v for k,v in c.items() if t.lower() in k.lower()})
