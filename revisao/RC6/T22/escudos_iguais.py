"""RC6/T22 (02/01/2027; novo): RC5-627. Em REF, os escudos que são o mesmo arquivo (mesmo blob do git em painel/escudos) para
clubes de nome diferente, pelo ESC de todos os painel/dados/*.js; para cada grupo: os clubes, as competições, a URL do ogol de
cada um (data/escudos/ogol_auto.json) e os nomes da fonte e as épocas (clubes.csv do pacote no REF). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T22/escudos_iguais.py REF"""
import sys, json, subprocess, collections, csv, io
REF = sys.argv[1]
blob = {}
for l in subprocess.run(['git', 'ls-tree', '-r', REF, 'painel/escudos/'], capture_output=True, text=True).stdout.splitlines():
    meta, p = l.split('\t'); blob[p.split('/')[-1]] = meta.split()[2]
og = json.loads(subprocess.run(['git', 'show', f'{REF}:data/escudos/ogol_auto.json'], capture_output=True).stdout.decode('utf-8'))
slugs = [f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', REF, 'painel/dados/'], capture_output=True, text=True).stdout.split()]
g = collections.defaultdict(lambda: collections.defaultdict(set)); nf = {}
for s in slugs:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); d = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for n, f in d.get('ESC', {}).items():
        arq = f.split('/')[-1].split('?')[0]; g[blob.get(arq, arq)][n].add(s)
    r = subprocess.run(['git', 'show', f'{REF}:data/coleta/{s}/pacote/clubes.csv'], capture_output=True)
    if r.returncode == 0:
        for x in csv.DictReader(io.StringIO(r.stdout.decode('utf-8'))): nf.setdefault(x['clube'], (x.get('cidade') or '', x.get('nomes_fonte') or ''))
k = 0
for b, cl in g.items():
    if len(cl) < 2: continue
    k += 1; print(f'== grupo {k} ({b[:10]})')
    for n, ss in sorted(cl.items()): print(f'   {n} [{", ".join(sorted(ss))}] ogol={og.get(n, "-").split("/")[-1]} | {nf.get(n, ("", ""))[0]} | {nf.get(n, ("", ""))[1][:230]}')
print('grupos:', k)
