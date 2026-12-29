"""RC6/T12: RC5-378/379. Em todos os textos de painel/dados de A e de B: ' (s)' (espaço novo antes de '('), parêntese
desequilibrado, ';;', '( ', ' )', '()' e texto que termina em ';' ou ':'; conta por competição nos dois commits e lista os de B
que não estavam em A. Só leitura. Uso: python -I -X utf8 revisao/RC6/T12/textos_quebrados.py A B > SAIDA/textos_quebrados.txt"""
import json, subprocess, sys, re, collections
A_, B_ = sys.argv[1:3]
def P(rev, slug):
    r = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode: return None
    s = r.stdout.decode("utf-8"); return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
def textos(o):
    if isinstance(o, dict):
        for v in o.values(): yield from textos(v)
    elif isinstance(o, list):
        for v in o: yield from textos(v)
    elif isinstance(o, str) and len(o) > 15: yield o
TESTES = {'espaco_(s)': lambda t: re.search(r'\w \((s|es|ns)\)', t), 'desequilibrado': lambda t: t.count('(') != t.count(')'),
          ';;': lambda t: ';;' in t or '; ;' in t, '( ou )': lambda t: '( ' in t or ' )' in t or '()' in t, 'fim ;:': lambda t: t.rstrip().endswith((';', ':', '(')),
          '; .': lambda t: '; .' in t or ';.' in t}
slugs = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', B_, 'painel/dados/'], capture_output=True, text=True).stdout.split())
tot = collections.Counter()
for s in slugs:
    a, b = P(A_, s), P(B_, s)
    ta = set(textos(a)) if a else set(); tb = set(textos(b))
    for k, f in TESTES.items():
        na = {t for t in ta if f(t)}; nb = {t for t in tb if f(t)}
        tot[(k, 'A')] += len(na); tot[(k, 'B')] += len(nb)
        for t in sorted(nb - na)[:3]: print(s, k, 'NOVO', t[:300], sep='\t')
print('TOTAL', dict(tot))
