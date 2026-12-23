"""Revisão NZLC (23/12/2026): procura palavras nas páginas da coleta (RSSSF nzAA.html, Ultimate NZ Soccer AAAA.htm, Wikipédia
AAAA.wiki) de um ano, para conferir casos à mão. Só leitura. Uso (raiz): python -I revisao/NZLC/procura.py <ano> <palavra> [...]"""
import html, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path('data/coleta/nzl-copa')
ano, pal = sys.argv[1], [p.lower() for p in sys.argv[2:]]
a = int(ano)
rs = D / 'rsssf' / (f'nz{ano}.html' if a < 1950 or a >= 2009 and a != 2009 else f'nz{ano[2:]}.html')
cands = [D / 'rsssf' / f'nz{ano[2:]}.html', D / 'rsssf' / f'nz{ano}.html']
for f in cands:
    if f.exists():
        t = re.sub('<[^>]+>', '', html.unescape(f.read_text(encoding='latin-1')))
        for i, l in enumerate(t.splitlines()):
            if any(p in l.lower() for p in pal):
                print(f'RSSSF {f.name}:{i}: {l.rstrip()}')
f = D / 'unzs' / f'{ano}.htm'
if f.exists():
    t = re.sub('<[^>]+>', '|', html.unescape(f.read_text(encoding='latin-1')))
    t = re.sub(r'\s*\|[\s|]*', ' | ', t)
    for m in re.finditer('|'.join(re.escape(p) for p in pal), t, re.I):
        print('UNZS:', t[max(0, m.start() - 120):m.end() + 100].replace('\n', ' '))
