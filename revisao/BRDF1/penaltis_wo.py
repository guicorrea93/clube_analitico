"""Páginas da RSSSF da coleta x pacote: (1) linhas com pênaltis ('pks', 'pen') por ano x jogos do pacote com pênaltis;
(2) linhas de W.O. ('W0-0', 'WO-0', '0-W0', 'w.o.', 'awd') por ano x jogos 'awd' do pacote.
Uso: python -I revisao/BRDF1/penaltis_wo.py <slug>"""
import csv, re, sys, collections, glob, os, html
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
uf = slug.split('-')[1]
pt = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
pen_p = collections.Counter(p['temporada'] for p in pt if p['penaltis_mandante'])
awd_p = collections.Counter(p['temporada'] for p in pt if p['resultado_especial'])
PEN = re.compile(r'\d\s*-\s*\d.*\b(pks?|pen|pens|penalties|pênaltis|on pen)\b', re.I)
WO = re.compile(r'\bW\s*[O0]\s*-\s*[O0]\b|\b[O0]\s*-\s*W\s*[O0]\b|\bw\.?o\.?\b|\bawd\b|\bawarded\b|\bwon\b|\bbt\b', re.I)
for f in sorted(glob.glob(f'data/coleta/{slug}/rsssfbrasil/{uf}*.htm')):
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    ano = os.path.basename(f)[2:6]
    if not ano.isdigit():
        continue
    lp = [l.strip() for l in t.splitlines() if PEN.search(l)]
    lw = [l.strip() for l in t.splitlines() if WO.search(l) and re.search(r'\d|W[O0]', l)]
    if lp or lw:
        print(ano, 'pênaltis na página', len(lp), 'no pacote', pen_p.get(ano, 0), '| W.O./won na página', len(lw), 'awd no pacote', awd_p.get(ano, 0))
        for l in (lw if len(lw) != awd_p.get(ano, 0) else [])[:8]:
            print('     WO:', l[:110])
        for l in (lp if len(lp) != pen_p.get(ano, 0) else [])[:3]:
            print('     PEN:', l[:110])
