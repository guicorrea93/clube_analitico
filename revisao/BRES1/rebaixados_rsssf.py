"""Rebaixamento escrito nas páginas da RSSSF que a coleta baixou (data/coleta/<slug>/rsssfbrasil/, só leitura) contra os
rebaixados do pacote: frases "bottom N ... relegated", "last ... relegated", "relegated" na linha de tabela, "rebaixad".
Uso (raiz): python -I revisao/BRES1/rebaixados_rsssf.py <slug>"""
import collections, glob, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote, RAIZ

SLUG = sys.argv[1]
reb = collections.defaultdict(list)
for r in pacote(SLUG, 'classificacao_final.csv'):
    if r['situacao'] == 'rebaixado':
        reb[r['temporada']].append(r['clube'])
anos = {e['temporada'] for e in pacote(SLUG, 'edicoes.csv')}
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
for f in sorted(glob.glob(os.path.join(RAIZ, 'data', 'coleta', SLUG, 'rsssfbrasil', '*[0-9][0-9][0-9][0-9].htm'))):
    ano = re.search(r'(\d{4})\.htm', f)[1]
    if ano not in anos:
        continue
    t = open(f, 'rb').read().decode('latin-1', errors='replace')
    frases = []
    for m in re.finditer(r'[^\n]*(relegat|rebaixad|descend)[^\n]*', t, re.I):
        x = re.sub(r'<[^>]+>', '', m[0]).strip()
        if x and not re.search(r'rebaixamento|relegation (round|tournament|group|playoff)', x, re.I) or re.search(r'relegated', x, re.I):
            frases.append(x[:110])
    n_txt = None
    for x in frases:
        m = re.search(r'(?:bottom|last)\s+(\w+)\s+(?:\w+\s+){0,3}(?:are|is|were|was)\s+relegated', x, re.I)
        if m:
            n_txt = NUM.get(m[1].lower(), int(m[1]) if m[1].isdigit() else None)
    marcas = sum(1 for x in frases if re.search(r'\d\s*-?\d*\s*Relegated\s*$|\s(Relegated|rebaixado)\s*$', x, re.I))
    n_pac = len(reb.get(ano, []))
    alvo = n_txt if n_txt is not None else (marcas or None)
    if frases and (alvo is None or alvo != n_pac):
        print('%s\tpacote %d (%s)\tpágina: %s%s\t%s' % (ano, n_pac, ', '.join(reb.get(ano, [])) or '-',
              ('"bottom %s" ' % n_txt) if n_txt is not None else '', ('%d marcas' % marcas) if marcas else '', ' || '.join(frases[:4])))
