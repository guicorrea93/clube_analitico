"""Cabeçalhos de data da RSSSF ('[Mar 26, Lukala]', 'Round 4 [May 28]') cujo dia não aparece em nenhum jogo do pacote
na temporada que usa a página. python -I revisao/AFC/datas_perdidas.py <slug>"""
import csv, sys, re, html
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
MES = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
pa = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
pag_temp = defaultdict(set); dias = defaultdict(set)
for p in pa:
    m = re.search(r'rsssf:([^:]+):', p['fonte_id'])
    if m: pag_temp[m.group(1)].add(p['temporada'])
    if p['data']: dias[p['temporada']].add(p['data'][5:])
tot = 0
for pag, temps in sorted(pag_temp.items()):
    b = open(f'data/coleta/{slug}/rsssf/{pag}.html', 'rb').read()
    try: s = b.decode('utf-8')
    except UnicodeDecodeError: s = b.decode('latin-1')
    L = html.unescape(re.sub(r'<[^>]+>', '', s)).split('\n')
    ds = set().union(*[dias[t] for t in temps])
    falta = []
    for i, l in enumerate(L):
        for m in re.finditer(r'\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d{1,2})([^\]]*)\]', l):
            # só cabeçalhos: linha que é só o colchete ou "Round x [..]"
            if not re.match(r'^\s*(\S.*?(Round|Matchday|leg|Leg|Final|match|Match|Day)\b.*)?\s*\[', l) and not l.strip().startswith('['): continue
            md = f"{MES[m.group(1)]:02d}-{int(m.group(2)):02d}"
            if md not in ds: falta.append((i + 1, l.strip()[:60]))
    if falta:
        tot += len(falta)
        print(pag, sorted(temps), len(falta), falta[:6])
print('total', tot)
