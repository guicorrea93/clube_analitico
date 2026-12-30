from carrega import *
import csv
ids=[r['competicao'] for r in csv.DictReader(open(D+'/../abertos_IR4.csv',encoding='utf-8'))]
extra=['mtq-nac-regional-1','concacaf-int-ligue-des-antilles','pur-nac-campeonato-nacional-de-futbol','vir-stt-st-thomas-and-st-john-soccer-league','atg-nac-antigua-and-barbuda-premier-division','grn-nac-gfa-premier-league','dma-nac-dfa-premiership-league','mex-nac-copa-mexico','vgb-nac-bvifa-fa-cup','dma-nac-dfa-president-s-cup','nzl-reg-northern-league','nzl-reg-southern-league-division-two','ncl-nac-promotion-d-honneur','van-nac-vff-champions-league','van-pvl-port-vila-first-division','van-pvl-port-vila-second-division','sol-ct-honiara-fa-league','van-lug-luganville-football-league','ofc-int-coupe-t-o-m','mundo-int-supercopa-de-campeones-intercontinentales','mundo-int-copa-pre-libertadores']+sys.argv[1:]
seen=set()
for i in ids+extra:
  if i in seen or i=='inventario': continue
  seen.add(i)
  for tag,d,o in (('OLD',old,oold),('NEW',new,onew)):
    r=d.get(i)
    if not r: print(tag,i,'AUSENTE'); continue
    q=o.get(i,{})
    print(tag,i,'|',r['nome'],'|esc',r['escopo'],r['uf'],'|div',r['divisao'],r['tipo'],'|',r['inicio'],r['fim'],r['situacao'],'|slug',r['slug'],'|pd',r['parte_de'],'|ordem:',q.get('pos_conf'),q.get('camada'),q.get('marca'),q.get('coleta'))
    if tag=='NEW':
      if r['observacao']!=old.get(i,{}).get('observacao'): print('   OBS:',r['observacao'])
      if r['relacao']!=old.get(i,{}).get('relacao'): print('   REL:',r['relacao'])
  print()
