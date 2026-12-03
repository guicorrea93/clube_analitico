import sys; sys.path.insert(0,'revisao/RC4/G2')
from comum import *
slug=sys.argv[1]; temps=sys.argv[2].split(',')
p=P(slug); b=B(slug); s=S(slug)
def gols(lst,km,kv):
    return sum(int(x[km] or 0)+int(x[kv] or 0) for x in lst if x[km] not in (None,'') and x[kv] not in (None,''))
for t in temps:
    pa=p['pa'][t]; ba=b['pa'][t]; se=s['eds'].get(t)
    print(f"{t}: jogos P={len(pa)} B={len(ba)} S={se['e']['j'] if se else None}/{len(se['jogos']) if se else None} | gols P={gols(pa,'gols_mandante','gols_visitante')} B={gols(ba,'gols_mandante','gols_visitante')} S={se['e']['g'] if se else None} | clubes P={len(p['cf'][t])} B={len(b['cf'][t])} S={len(se['tab']) if se else None} num_clubes P={p['ed'][t]['num_clubes']} B={b['ed'][t]['num_clubes']}")
