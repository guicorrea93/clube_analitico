# PY-001, PY-002, PY-028: campeão e vice (pacote, banco, site), títulos no site; PY-003/004/023: tabelas
from base import *
from collections import Counter
S='par-1'; d=site(S)
ped={r['temporada']:r for r in pacote(S,'edicoes')}
cls={}
for r in pacote(S,'classificacao_final'): cls.setdefault(r['temporada'],[]).append(r)
VICE={'1909':'Libertad','1914':'Cerro Porteño','1915':'Olimpia','1917':'Olimpia','1918':'Nacional','1928':'Libertad','1936':'Atlántida','1942':'Cerro Porteño','1962':'Nacional','1966':'Guaraní','1986':'Olimpia','1987':'Olimpia','1989':'Guaraní','1990':'Libertad','1991':'Cerro Porteño','1992':'Libertad','1999':'Cerro Porteño','2000':'Guaraní','2001':'Sportivo Luqueño','2002':'12 de Octubre','2003':'Guaraní','2005':'Libertad','2020 Clausura':'Guaraní',
      '1926':'River Plate','1927':'Libertad','1952':'Libertad','1953':'Libertad','1964':'Nacional'}
CAMP={'1917':'Libertad','1928':'Olimpia','1936':'Olimpia','1991':'Sol de América'}
def nm(x): return (x or '').replace('Nacional de Asunción','Nacional').replace('Guaraní de Asunción','Guaraní')
for t,v in VICE.items():
    p=ped.get(t); e=ed_db(S,t); ed,es=site_ed(d,t)
    pos=[(r['posicao'],r['clube'],r['jogos'],r['pontos']) for r in cls.get(t,[])][:3]
    ok=nm(p['vice'])==v and nm(e[2])==v and nm(ed['vice'])==v
    print(('OK ' if ok else 'XX ')+t,'esperado',v,'| PAC',p['campeao'],'/',p['vice'],'| DB',e[1:3],'| SITE',ed['campeao'],'/',ed['vice'],'|',pos)
for t,c in CAMP.items():
    p=ped.get(t); e=ed_db(S,t); ed,es=site_ed(d,t)
    print('camp',t,c,'| PAC',p['campeao'],'| DB',e[1],'| SITE',ed['campeao'],'| 1º pac',cls[t][0]['clube'],cls[t][0]['jogos'],cls[t][0]['pontos'],'| site tab1',es['tab'][0][:3] if es['tab'] else None)
c=Counter(x['campeao'] for x in d['ED'] if x['campeao'])
print('títulos site',c.most_common(10))
print('anos com o campeão de 1928 e 1991 no site', [(x['ano'],x['campeao']) for x in d['ED'] if x['ano'] in (1928,1991,1917,1936)])
