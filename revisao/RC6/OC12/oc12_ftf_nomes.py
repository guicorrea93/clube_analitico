# RC6/OC12: grafias da FTF (cache data/cache/ftf-tah) dos jogadores do RC5-384. Só leitura.
import re, glob, html, os
from collections import defaultdict
pat = {'paraue': r'paraue', 'chang': r'koei', 'teata': r'teata', 'kake': r'kak[eé]'}
res = defaultdict(lambda: defaultdict(set))
for f in glob.glob('data/cache/ftf-tah/*.html'):
    t = html.unescape(open(f, encoding='utf-8', errors='ignore').read())
    pid = int(os.path.basename(f)[:-5])
    for k, p in pat.items():
        for m in re.finditer(r'>([^<>]*(?i:' + p + r')[^<>]*)<', t):
            s = ' '.join(m[1].split())
            if len(s) < 60: res[k][s].add(pid)
for k, d in res.items():
    print('==', k)
    for s, ids in sorted(d.items()): print('  ', repr(s), len(ids), sorted(ids)[:4], sorted(ids)[-2:])
