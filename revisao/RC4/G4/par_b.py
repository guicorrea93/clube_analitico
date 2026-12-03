# PY-003, PY-004, PY-023, PY-024: tamanho das tabelas, 1982-1995, linhas parciais no site
from base import *
S='par-1'; d=site(S)
cls={}
for r in pacote(S,'classificacao_final'): cls.setdefault(r['temporada'],[]).append(r)
L='1909 1911 1912 1914 1915 1916 1918 1919 1920 1921 1923 1924 1925 1926 1927 1928 1929 1935 1936 1937 1938 1940 1941 1942 1944 1946 1948 1949 1950 1951 1952 1953 1954 1957 1958 1959'.split()
for t in L:
    p=cls[t]; tab=site_tab(d,t)
    print(t,'pac',len(p),'db',len(cls_db(S,t)),'site',len(tab),'| J vazio',sum(1 for r in p if not r['jogos']),'V vazio',sum(1 for r in p if not r['vitorias']),'| fonte',p[-1]['fonte'][:30])
print('--- PY-004')
for t in ['1986','1987','1988','1989','1990','1991','1992','1993','1994','1995']:
    p=cls[t]; tab=site_tab(d,t)
    print(t,'pac',[(r['posicao'],r['clube'][:14],r['jogos'],r['vitorias'],r['pontos'],r['ajuste_pontos']) for r in p][:4],'n',len(p),'| site',[x[:4] for x in tab][:3], 'n', len(tab))
print('--- PY-023 linhas do site com J>0 e V/E/D 0 em edição parcial')
for t in ['1917','1991','1909','1913','1930','1947','1953']:
    ed,e=site_ed(d,t)
    print(t,[x for x in e['tab']][:4], 'est',e.get('est'), 'mata',e.get('mata'), {k:e.get(k) for k in ('parcial','pc','tp','fonte') if k in e})
print([k for k in d['EDS'][0].keys()])
