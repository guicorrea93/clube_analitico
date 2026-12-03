# UY-006: pacote x tabela es "de mais jogos" (revisao/UY/saida_tabelas_es.txt, linhas por clube)
from base import *
import re, unicodedata
S='uru-1'
cls={}
for r in pacote(S,'classificacao_final'): cls.setdefault(r['temporada'],{})[r['clube']]=r
txt=open(os.path.join(RAIZ,'revisao','UY','saida_tabelas_es.txt'),encoding='utf-8',errors='replace').read().splitlines()
EDS=['1994','1995','1996','1998','1999','2000','2001','2002','2003','2004','2006/07','2007/08','2008/09','2009/10','2010/11','2011/12','2012/13','2013/14','2014/15','2015/16','2017','2019','2020','2021','2022','2023','2024','2025']
def norm(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().replace('?','')
for t in EDS:
    ok=dif=0; ex=[]
    for l in txt:
        m=re.match(r'^%s \|\s+(.+?): es (\d+)\S* \[([^\]]*)\]'%re.escape(t),l)
        if not m: continue
        nome=m.group(1); es=[int(x) for x in m.group(3).split(',')]
        r=None
        for k,v in cls.get(t,{}).items():
            if norm(k).replace(' ','')[:8]==norm(nome).replace(' ','')[:8]: r=v
        if not r: ex.append(('?',nome)); continue
        p=[int(r[c] or -1) for c in ('jogos','vitorias','empates','derrotas','gols_pro','gols_contra','pontos')]
        if p==es: ok+=1
        else: dif+=1; ex.append((nome[:14],'es',es,'pac',p,r['posicao']))
    print(t,'iguais',ok,'difs',dif, ex[:3])
