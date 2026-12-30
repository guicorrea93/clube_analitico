import csv,sys
S=sys.argv[1]; ids=sys.argv[2].split(','); campos=sys.argv[3].split(',')
def load(p):
    with open(p,encoding='utf-8',newline='') as f: return {r['id']:r for r in csv.DictReader(f,delimiter=';')}
for k in ('fc67','e7eb'):
    C=load(f'{S}/{k}_competicoes.csv'); O=load(f'{S}/{k}_ordem-de-importancia.csv')
    for i in ids:
        r=C.get(i); o=O.get(i)
        print(k,i,'|', ' || '.join(f"{c}={r[c]}" for c in campos) if r else 'SEM LINHA', '| ordem:', (o['camada'],o['pos_conf'],o.get('marca'),o['coleta']) if o else '-')
