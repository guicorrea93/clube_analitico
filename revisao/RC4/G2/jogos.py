"""uso: jogos.py slug 'temporada' 'clubeA' ['clubeB'] [data-prefixo]  -> jogos no pacote, banco e site"""
import sys; sys.path.insert(0,'revisao/RC4/G2')
from comum import *
import functools
@functools.lru_cache(None)
def carga(slug): return P(slug), B(slug), S(slug)
def ver(slug, t, a, b_=None, data=None, cf=True):
    p,b,s=carga(slug)
    def ok(m,v,d):
        if a not in (m,v): return False
        if b_ and b_ not in (m,v): return False
        if data and d and not d.startswith(data): return False
        return True
    print(f"--- {slug} {t} {a} {b_ or ''} {data or ''}")
    for x in p['pa'][t]:
        if ok(x['mandante'],x['visitante'],x['data']): print('  P',x['data'],x['fase'],x['grupo'],x['mandante'],x['gols_mandante'],'x',x['gols_visitante'],x['visitante'],'|esp',x['resultado_especial'],'|pen',x['penaltis_mandante'],x['penaltis_visitante'],'|obs',x['observacao'][:150])
    for x in b['pa'][t]:
        if ok(x['mandante'],x['visitante'],x['data']): print('  B',x['data'],x['fase'],x['grupo'],x['mandante'],x['gols_mandante'],'x',x['gols_visitante'],x['visitante'],'|esp',x['resultado_especial'],'|pen',x['penaltis_mandante'],x['penaltis_visitante'],'|obs',(x['observacao'] or '')[:150])
    se=s['eds'].get(t)
    if se:
        for x in se['jogos']:
            if ok(x['mandante'],x['visitante'],None): print('  S',x['fase'],x['mandante'],x['gm'],'x',x['gv'],x['visitante'],x['extra'])
    if cf:
        for nm,src in (('P',p['cf'][t]),('B',b['cf'][t])):
            for r in src:
                if r['clube'] in (a,b_): print('  CF'+nm,r['posicao'],r['clube'],r['jogos'],r['vitorias'],r['empates'],r['derrotas'],r['gols_pro'],r['gols_contra'],r['pontos'],'aj',r['ajuste_pontos'],r['situacao'])
        if se:
            for r in se['tab']:
                if r[0] in (a,b_): print('  CFS',r)
if __name__=='__main__':
    a=sys.argv[1:]
    ver(a[0],a[1],a[2],a[3] if len(a)>3 and a[3] else None,a[4] if len(a)>4 else None)
