"""Datas escritas na linha do título ("Second Legs [Oct 17]", "Round 1 [Mar 5]", "Final [Jun 3]"): para cada uma, o
1º jogo logo abaixo e a data que o pacote deu a ele. Uso: python -I revisao/BRDF1/data_no_titulo.py <slug>"""
import csv, glob, html, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
uf = slug.split('-')[1]
MES = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
pt = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))


def ch(s):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())


ruins = total = 0
for f in sorted(glob.glob(f'data/coleta/{slug}/rsssfbrasil/{uf}*.htm')):
    ano = os.path.basename(f)[2:6]
    if not ano.isdigit():
        continue
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    ls = html.unescape(re.sub(r'<[^>]+>', '', t)).splitlines()
    for i, l in enumerate(ls):
        m = re.match(r'\s*([A-Za-z][A-Za-z ]+?)\s*\[(\w{3})\w*\.? (\d{1,2})\]', l)
        if not m or m[2].lower()[:3] not in MES:
            continue
        data = '%s-%02d-%02d' % (ano, MES[m[2].lower()[:3]], int(m[3]))
        for l2 in ls[i + 1:i + 4]:
            g = re.match(r'\s*(.+?)\s{2,}(\d+)\s*-\s*(\d+)\s+(.+?)(\s{2,}|\[|\(|$)', l2.replace('\t', '  '))
            if g:
                a, gm, gv, v = ch(g[1]), g[2], g[3], ch(g[4])
                cands = [p for p in pt if p['temporada'] == ano and p['gols_mandante'] == gm and p['gols_visitante'] == gv
                         and (a[:5] in ch(p['mandante']) or ch(p['mandante'])[:5] in a) and (v[:5] in ch(p['visitante']) or ch(p['visitante'])[:5] in v)]
                total += 1
                if cands and all(p['data'] != data for p in cands):
                    ruins += 1
                    print(ano, repr(l.strip()[:40]), '->', l2.strip()[:45], '| pacote:', [(p['data'], p['fase']) for p in cands])
                break
print('títulos com data:', total, 'data diferente no pacote:', ruins)
