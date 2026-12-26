"""Revisão ARM1/AZE1/MDA1 (25/12/2026): artilheiro do pacote (RSSSF) ao lado do da Wikipédia russa (caixa da temporada,
"лучший бомбардир" e "результат бомбардира", ou a 1ª linha de "Лучшие бомбардиры"). Uso: python -I revisao/ARM1/artilheiros_ru.py <slug> <P>"""
import csv, os, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug, P = sys.argv[1:3]
art = defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(f"{r['jogador']} ({r['clube']}) {r['gols']}")
eds = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
lim = lambda t: re.sub(r'\s+', ' ', re.sub(r"\{\{[^{}]*\}\}|\[\[(?:[^|\]]*\|)?([^\]]*)\]\]|'''?|<[^>]+>", lambda m: m.group(1) or '', t)).strip()
for t in eds:
    a = t.split('/')
    suf = a[0] if len(a) == 1 else f'{a[0]}-{a[0][:2]}{a[1]}'
    f = f'data/cache/revisao/{P}/ru_s_{suf}.txt'
    ru = ''
    if os.path.exists(f):
        s = open(f, encoding='utf-8').read()
        m1 = re.search(r'лучший бомбардир\s*=\s*([^\n]+)', s)
        m2 = re.search(r'результат бомбардира\s*=\s*([^\n]+)', s)
        if m1 and lim(m1.group(1)):
            ru = lim(m1.group(1)) + ' | ' + (lim(m2.group(1)) if m2 else '')
        else:
            m = re.search(r'бомбардир[^\n]*\n(.*?)\n\|\}', s, re.S | re.I)
            if m:
                lin = [l for l in re.split(r'\n\|-[^\n]*', m.group(1)) if re.search(r'\|\|\s*\d+\s*$|\|\s*\d+\s*$', l.strip())]
                if lin:
                    ru = lim(lin[0].replace('||', ' / ').replace('\n', ' '))
    print(f"{t}\tpacote: {'; '.join(art.get(t, ['—']))}\tru: {ru or '—'}")
