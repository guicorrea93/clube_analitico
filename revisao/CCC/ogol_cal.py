"""Baixa (com cache) páginas do calendário de uma edição do ogol e compara com o banco (data e placar).
Uso: python -I revisao/CCC/ogol_cal.py <slug> <temporada> <id_edicao_ogol> <paginas>"""
import re, sys, sqlite3, unicodedata, html
sys.path.insert(0, __import__('os').path.dirname(__file__))
from baixar import pegar
slug,temp,ed,np_=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
def k(n): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower())
def tx(s): return html.unescape(re.sub(r'<[^>]+>',' ',s)).strip()
jogos=[]
for p in range(1,np_+1):
    f=pegar(f'https://www.ogol.com.br/edicao/-/{ed}/calendario?page={p}', f'ogol_{ed}_p{p}.html')
    if not f: break
    t=open(f,encoding='utf-8',errors='ignore').read()
    for linha in re.findall(r'<tr\b.*?</tr>',t,flags=re.S|re.I):
        link=re.search(r'href="(/jogo/(\d{4}-\d{2}-\d{2})-[^"]+/(\d+))"',linha)
        casa=re.search(r'class="text home"[^>]*>(.*?)</td>',linha,flags=re.S); fora=re.search(r'class="text away"[^>]*>(.*?)</td>',linha,flags=re.S)
        res=re.search(r'class="result"[^>]*>(.*?)</td>',linha,flags=re.S)
        if link and casa and fora:
            mp=re.search(r'(\d+)\s*-\s*(\d+)',tx(res.group(1)) if res else '')
            jogos.append((link.group(2),tx(casa.group(1)),tx(fora.group(1)),int(mp.group(1)) if mp else None,int(mp.group(2)) if mp else None))
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
J=list(c.execute('''select p.data,(select nome from clube where clube_id=p.mandante_id),(select nome from clube where clube_id=p.visitante_id),p.gols_mandante,p.gols_visitante
 from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=? and e.temporada=?''',(slug,temp)))
cl={x[1] for x in J}|{x[2] for x in J}
def casa_(n):
    kn=k(n)
    for x in cl:
        kx=k(x)
        if kx==kn or kn in kx or kx in kn or kn[:6]==kx[:6]: return x
    return None
iguais=dif_placar=dif_data=nao=0; ex=[]
for d,m,v,gm,gv in jogos:
    M,V=casa_(m),casa_(v)
    L=[x for x in J if x[1]==M and x[2]==V]
    if not L: nao+=1; ex.append(('nao achou',d,m,v,gm,gv)); continue
    if any((x[3],x[4])==(gm,gv) for x in L):
        if any(x[0]==d for x in L): iguais+=1
        else: dif_data+=1; ex.append(('data',d,m,v,[x[0] for x in L]))
    else: dif_placar+=1; ex.append(('placar',d,m,v,gm,gv,[(x[3],x[4],x[0]) for x in L]))
print(slug,temp,'ogol',len(jogos),'jogos | placar e data iguais',iguais,'| só a data difere',dif_data,'| placar difere',dif_placar,'| não achou',nao,'| banco tem',len(J))
for e in ex[:12]: print('  ',e)
