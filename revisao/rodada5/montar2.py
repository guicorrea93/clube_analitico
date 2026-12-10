import csv,sys,collections
S=sys.argv[1]
G={'CC1':('coleta-concacaf',['mex-1','usa-1','can-1','cuw-1']),
   'CC2':('coleta-concacaf',['crc-1','hon-1','gua-1','slv-1']),
   'CC3':('coleta-concacaf',['pan-1','jam-1','tri-1','sur-1','hai-1']),
   'AF1':('coleta-africa',['ang-1','cod-1','sdn-1','egy-1','tun-1','alg-1']),
   'AF2':('coleta-africa',['mar-1','rsa-1','nga-1','tan-1','mli-1','cmr-1','gha-1'])}
rows=list(csv.DictReader(open('docs/revisao/achados.csv',encoding='utf-8')))
cab=list(rows[0].keys());usados=set();cnt=collections.Counter()
for g,(dono,comps) in G.items():
    out=open(f'{S}/RC5/abertos_{g}.csv','w',encoding='utf-8',newline='')
    w=csv.DictWriter(out,fieldnames=cab);w.writeheader()
    for r in rows:
        if r['situacao']!='aberto' or r['quem_corrige'].split(';')[0].strip()!=dono: continue
        if r['competicao'].split(';')[0].strip() in comps:
            w.writerow(r);usados.add(r['id']);cnt[g]+=1
    out.close()
falt=[r['id'] for r in rows if r['situacao']=='aberto' and r['quem_corrige'].split(';')[0].strip() in ('coleta-concacaf','coleta-africa') and r['id'] not in usados]
print(dict(cnt),sum(cnt.values()),'fora:',falt)
