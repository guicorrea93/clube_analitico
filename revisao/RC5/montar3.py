import csv,sys,re,collections
S=sys.argv[1]
rs=list(csv.DictReader(open('docs/revisao/achados.csv',encoding='utf-8')));cab=list(rs[0].keys())
def w(nome,lst):
    with open(f'{S}/RC5/{nome}.csv','w',encoding='utf-8',newline='') as fh:
        x=csv.DictWriter(fh,cab);x.writeheader();x.writerows(lst)
bp=[r for r in rs if r['quem_corrige'].split(';')[0].strip()=='banco-painel' and r['situacao']=='aberto']
P1pref={'PN4','QA','CL4','CL','RC4','RC','SA','SB','TL','RV','SP','A2','BRC','BRMT1','BRASC1','BRAMG1','BRAPR1'}
p1=[r for r in bp if re.sub(r'-\d+$','',r['id']) in P1pref]; p2=[r for r in bp if r not in p1]
w('abertos_P1',p1); w('abertos_P2',p2)
fr=[r for r in rs if r['situacao']=='corrigido' and 'falta recarga' in r['o_que_a_fonte_diz']]
w('corrigidos_T1',fr)
w('altos_T3',[r for r in fr if r['gravidade']=='alta'])
print(len(p1),len(p2),len(fr),sum(r['gravidade']=='alta' for r in fr))
print(collections.Counter(r['competicao'].split(';')[0].strip() for r in p1).most_common(12))
