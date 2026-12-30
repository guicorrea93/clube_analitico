import csv,sys,re
S=sys.argv[1]
def load(p):
    with open(p,encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter=';'))
C={'e':load(S+'/e7eb_competicoes.csv'),'f':load(S+'/fc67_competicoes.csv')}
O={'e':load(S+'/e7eb_ordem-de-importancia.csv'),'f':load(S+'/fc67_ordem-de-importancia.csv')}
pat=re.compile(sys.argv[2],re.I)
for k in ('f','e'):
    print('=====',k)
    for r in C[k]:
        if pat.search(r['id']) or pat.search(r['nome']) or pat.search(r['parte_de'] or ''):
            print('C|',' | '.join(f"{a}={b}" for a,b in r.items() if b))
    for r in O[k]:
        if pat.search(r['id']) or pat.search(r['nome']):
            print('O|',r['conf'],r['pos_conf'],r['camada'],r.get('marca',''),r['coleta'],r['slug'],r['id'],r['inicio'],r['fim'],r['situacao'],r['divisao'],r['escopo'])
