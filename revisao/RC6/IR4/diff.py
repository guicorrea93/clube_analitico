from carrega import *
import collections
mine={'CONCACAF','OFC','MUNDO'}
campos=['pais','escopo','uf','nome','divisao','tipo','inicio','fim','situacao','observacao','fonte','slug','parte_de','relacao']
cnt=collections.Counter()
for i,r in new.items():
    if cf(r) not in mine or i not in old: continue
    o=old[i]
    ch=[c for c in campos if o[c]!=r[c]]
    if not ch: continue
    key=tuple(c for c in ch)
    cnt[key]+=1
    if ch==['observacao'] or ch==['situacao'] : continue
    print(i, '|', ', '.join(f"{c}: {o[c]!r}->{r[c]!r}" for c in ch if c not in('observacao','relacao')), '| obs' if 'observacao' in ch else '', '| rel' if 'relacao' in ch else '')
print(cnt.most_common())
