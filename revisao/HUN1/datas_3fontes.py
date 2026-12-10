"""Revisão HUN1: datas que o pacote (ogol) e o transfermarkt dão diferentes (>1 dia): o que diz a RSSSF (3ª fonte)?
Uso (raiz): python -I revisao/HUN1/datas_3fontes.py SCRATCH/HUN1/comparar_tm.txt"""
import csv, re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
nomes = {}
for r in csv.DictReader(open('data/coleta/hun-1/pacote/clubes.csv', encoding='utf-8')):
    nomes[r['clube']] = {x.split(':')[1] for x in r['nomes_fonte'].split('|') if x.startswith('rsssf:')} | {r['clube']}
def pagina(d):
    y, mth = int(d[:4]), int(d[5:7]); f = y + 1 if mth >= 7 else y
    n = f'hong{str(f)[-2:]}' if f <= 2009 else f'hong{f}'
    return html.unescape(re.sub('<[^>]+>', '', open(f'data/coleta/hun-1/rsssf/{n}.html', encoding='latin-1').read())), f, n
for l in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'\s+data: (.+?) x (.+?) (\d+)-(\d+): pacote (\S+) \| tm (\S+)', l)
    if not m: continue
    a, b, ga, gb, dp, dt = m.groups()
    t, f, n = pagina(dp)
    data, achou = None, []
    for ln in t.splitlines():
        mm = re.search(r'\[([A-Z][a-z]{2}) (\d+)', ln) if re.match(r'^\s*(\[|Round)', ln) else None
        if mm and mm.group(1) in MESES:
            data = f'{mm.group(1)} {mm.group(2)}'; continue
        s = re.match(r'^\s*(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*(\[.*)?$', ln)
        if s and any(s.group(1).startswith(x) for x in nomes.get(a, {a})) and any(s.group(4).startswith(x) for x in nomes.get(b, {b})) and (s.group(2), s.group(3)) == (ga, gb):
            achou.append((data, (s.group(5) or '').strip()))
    print(f'{a} x {b} {ga}-{gb}: pacote {dp} | tm {dt} | RSSSF {n}: {achou}')
