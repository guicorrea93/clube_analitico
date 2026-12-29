"""RC6/T13 (29/12/2026): nível de cada competição da América do Sul e da Oceania (CONF.nivel, CONF.niveis, CONF.pais,
CONF.tipo) em A e B, e a contagem dos valores de mv (veio/foi) por nível. Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/niveis.py A B"""
import json, subprocess, sys, re, collections
A_, B_ = sys.argv[1:3]
def P(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode("utf-8"); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
sl = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', B_, 'painel/dados/'], capture_output=True, text=True).stdout.split())
for s in sl:
    if s.split('-')[0] not in ('per','chi','bol','par','ecu','col','arg','uru','ven','bra'): continue
    if s.startswith('bra') and s not in ('bra-serie-a','bra-serie-b','bra-serie-c'): continue
    for rev in (A_, B_):
        d = P(rev, s)
        if d is None: print(s, rev[:8], '-'); continue
        c = d['CONF']; mv = collections.Counter()
        for e in d['EDS']:
            for m in e.get('mv') or []:
                mv['v%s' % m[0]] += 1; mv['f%s' % m[1]] += 1
        print(s, rev[:8], c.get('pais'), c.get('tipo'), 'nivel=%s' % c.get('nivel'), json.dumps(c.get('niveis'), ensure_ascii=False, sort_keys=True), dict(sorted(mv.items())))
