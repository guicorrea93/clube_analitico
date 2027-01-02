"""RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T21/). Antes: RC6/T20 (02/01/2027). Antes: RC6/T19 (30/12/2026; de RC6/T16, sem mudança de regra). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T15 (30/12/2026; de RC6/T14, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T12: campeão, vice, 3º, co-campeões e conjunto de edições de cada competição: o que mudou de A para B em painel/dados.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/podio_mudou.py A B arq_slugs. Saída na tela."""
import json, subprocess, sys
A_, B_, ARQ = sys.argv[1:4]
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
for s in [l.strip() for l in open(ARQ, encoding='utf-8') if l.strip()]:
    A, B = P(A_, s), P(B_, s)
    ka = {(e['ano'], e.get('t')): e for e in A['ED']}; kb = {(e['ano'], e.get('t')): e for e in B['ED']}
    if set(ka) != set(kb): print(s, 'EDIÇÕES', sorted(set(ka) - set(kb), key=str), '->', sorted(set(kb) - set(ka), key=str))
    for k in sorted(set(ka) & set(kb), key=str):
        for c in sorted(set(ka[k]) | set(kb[k])):
            if c in ('nota',): continue
            if ka[k].get(c) != kb[k].get(c): print(s, k[0], k[1] or '', c, repr(ka[k].get(c)), '->', repr(kb[k].get(c)))
