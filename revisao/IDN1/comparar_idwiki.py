"""Revisão IDN1 (30/12/2026): compara as tabelas "sports table" dos artigos das temporadas na Wikipédia em indonésio
(data/cache/revisao/IDN1/idw_*.json) com as tabelas do pacote (tabelas_publicadas.csv e classificacao_final.csv) pelos
números (J V E D GP GC): cada linha da id procura uma linha igual do pacote na mesma temporada. Imprime as que não acham.
Uso (raiz): python -I revisao/IDN1/comparar_idwiki.py <pasta do pacote>"""
import csv, glob, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
TEMP = {'1979-1980': '1979/80', '1980-1982': '1980/82', '1982-1983': '1982/83', '1994-1995': '1994/95', '1995-1996': '1995/96',
        '1996-97': '1996/97', '1997-98': '1997/98', '1998-1999': '1998/99', '1999-2000': '1999/00', '2007-08': '2007',
        '2008-2009': '2008/09', '2009-2010': '2009/10', '2010-2011': '2010/11', '2011-2012': '2011/12'}
pac = defaultdict(list)
for f in ('tabelas_publicadas.csv', 'classificacao_final.csv'):
    for r in csv.DictReader(open(P + f, encoding='utf-8')):
        try: k = tuple(int(r[x]) for x in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))
        except ValueError: continue
        pac[r['temporada']].append((k, r['clube'], f[:6], r.get('fase', ''), r.get('grupo', ''), r['pontos']))
tot = ok = 0
for fn in sorted(glob.glob('data/cache/revisao/IDN1/idw_*.json')):
    if '20082009' in fn: continue
    m = re.search(r'(\d{4}(?:-\d{2,4})?)\.json$', fn)
    t = TEMP.get(m.group(1), m.group(1))
    w = json.load(open(fn, encoding='utf-8'))['parse']['wikitext']
    blocos = re.split(r'\{\{#invoke:\s*[Ss]ports table', w)[1:]
    if not blocos: print(t, 'sem sports table'); continue
    for b in blocos:
        b = b[:b.find('}}\n') if '}}\n' in b else len(b)]
        nomes = dict(re.findall(r'\|\s*name_(\w+)\s*=\s*([^|\n]*(?:\|[^\]\n]*\]\])?)', b))
        for ab in re.findall(r'\|\s*win_(\w+)\s*=', b):
            def g(x):
                mm = re.search(r'\|\s*' + x + '_' + re.escape(ab) + r'\s*=\s*(-?\d+)', b); return int(mm.group(1)) if mm else None
            k = tuple(g(x) for x in ('win', 'draw', 'loss', 'gf', 'ga'))
            if None in k: continue
            tot += 1
            hit = [p for p in pac[t] if p[0] == k]
            if hit: ok += 1
            else:
                perto = [p for p in pac[t] if sum(abs(a - b2) for a, b2 in zip(p[0], k)) <= 3]
                print(t, 'id:', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', nomes.get(ab, ab)).strip(), k,
                      'adj', g('adjust_points'), '| perto no pacote:', [(p[1], p[0], p[3], p[4]) for p in perto][:3])
print('linhas id', tot, 'iguais a uma linha do pacote', ok)
