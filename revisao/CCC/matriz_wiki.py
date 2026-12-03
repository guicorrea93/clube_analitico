"""Compara a matriz de resultados ({{#invoke:sports results}}) de uma página da Wikipédia com os jogos do banco.
Uso: python -I revisao/CCC/matriz_wiki.py <slug> <temporada> <arquivo_cache> [fase1,fase2]  (mapeia nomes por semelhança)"""
import json, re, sys, sqlite3, unicodedata
from collections import defaultdict
slug,temp,arq=sys.argv[1:4]
fases=sys.argv[4].split(',') if len(sys.argv)>4 else None
w=json.load(open(arq,encoding='utf-8'))['parse']['wikitext']['*']
blocos=re.findall(r'\{\{#invoke:[Ss]ports results\|main(.*?)\n\}\}',w,flags=re.S)
def k(n): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower())
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select p.data,(select nome from clube where clube_id=p.mandante_id),(select nome from clube where clube_id=p.visitante_id),p.gols_mandante,p.gols_visitante,f.nome
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f on f.fase_id=p.fase_id where co.slug=? and e.temporada=?'''
jogos=defaultdict(list)
for d,m,v,gm,gv,f in c.execute(q,(slug,temp)):
    if fases and f not in fases: continue
    jogos[(m,v)].append((gm,gv,d,f))
clubes=sorted({x for mv in jogos for x in mv})
def casa(nome):
    kn=k(re.sub(r'F\.?C\.?|S\.?C\.?|\bAIA\b','',nome))
    best=[c_ for c_ in clubes if k(c_)==k(nome)] or [c_ for c_ in clubes if kn and (kn in k(c_) or k(c_) in kn)] or [c_ for c_ in clubes if kn[:5]==k(c_)[:5]]
    return best[0] if best else None
tot=ok=0; dif=[]
for b in blocos:
    nomes={m.group(1):re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',m.group(2)).strip() for m in re.finditer(r'\|name_(\w+)\s*=\s*([^\n|]*(?:\[\[[^\]]*\]\][^\n|]*)?)',b)}
    mapa={cod:casa(n) for cod,n in nomes.items()}
    for m in re.finditer(r'\|match_(\w+?)_(\w+?)\s*=\s*([^\n]*)',b):
        a,bb,val=m.groups()
        sc=re.search(r'(\d+)\s*[–-]\s*(\d+)',re.sub(r'<[^>]+>|\{\{[^}]*\}\}|\[\[[^\]]*\]\]','',val.split('|')[0]))
        if not sc: continue
        h,v=mapa.get(a),mapa.get(bb)
        if not h or not v: dif.append(('sem casar',a,bb,nomes.get(a),nomes.get(bb))); continue
        tot+=1
        L=jogos.get((h,v),[])
        if any((x[0],x[1])==(int(sc.group(1)),int(sc.group(2))) for x in L): ok+=1
        else: dif.append((h,v,sc.group(0),'banco:',[(x[0],x[1],x[2],x[3]) for x in L]))
print(slug,temp,'matriz: conferidos',tot,'iguais',ok)
for d in dif[:40]: print('  ',d)
