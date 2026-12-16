"""Revisão AUS1: campeão e vice das 49 edições do pacote x Wikipédia alemã ("Liste der Meister der National Soccer League",
1977 a 2003/04; "A-League Men", Titelträger, 2005/06 a 2023/24, com o Premier) x a lista do ozfootball (NSLchamps, só o
campeão da NSL). Saída: revisao/AUS1/campeoes.txt. Uso (raiz): python -I revisao/AUS1/campeoes.py"""
import csv, json, re, sys
sys.path.insert(0, 'revisao/AUS1')
sys.path.insert(1, 'coleta/aus-1')
import oz
from oz_tabelas import nome

C = 'data/cache/revisao/AUS1/'
DE = {'Marconi Club': 'Marconi Stallions', 'Sydney City': 'Hakoah Sydney City East', 'St. George Budapest': 'St George',
      'Brunswick Juventus': 'Brunswick Zebras', 'Newcastle United Jets': 'Newcastle Jets', 'Melbourne City FC': 'Melbourne City',
      'Western United': 'Western United de Melbourne', 'Wollongong City Wolves': 'Wollongong Wolves', 'Wollongong Wolves': 'Wollongong Wolves',
      'Olympic Sharks': 'Sydney Olympic', 'Melbourne CSC': 'Melbourne Knights', 'Sydney CSC': 'Sydney United',
      'Sydney Croatia': 'Sydney United', 'Melbourne Croatia': 'Melbourne Knights', 'Carlton SC': 'Carlton de Melbourne',
      'Carlton': 'Carlton de Melbourne', 'Marconi Fairfield': 'Marconi Stallions', 'Marconi-Fairfield': 'Marconi Stallions'}


def wt(n):
    s = json.load(open(C + n, encoding='utf-8'))['parse']['wikitext']
    s = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', s, flags=re.S)
    return re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)


def linhas(s):
    for bloco in s.split('|-')[1:]:
        pedacos = re.split(r'\n[|!]', bloco)[1:]
        cel = []
        for c in pedacos:
            c = re.sub(r"'''", '', c).strip()
            c = re.sub(r'^(?:data-sort-value="[^"]*"|align="[^"]*"|style="[^"]*"|bgcolor="[^"]*"|rowspan="[^"]*")\s*\|\s*', '', c)
            if c:
                cel.append(c)
        yield cel


de = {}
s = wt('dewiki_nsl_meister.json')
for c in linhas(s[s.find('{|'):s.find('|}')]):
    if c and re.fullmatch(r'\d{4}(/\d{2})?', c[0][:7].strip()):
        tp = c[0].strip()
        de[tp] = (c[1], c[2])
s = wt('dewiki_aleague.json')
s = s[s.find('== Titelträger'):]
for c in linhas(s[:s.find('|}')]):
    if c and re.fullmatch(r'\d{4}/\d{2}', c[0]):
        c = [x for x in c if 'nicht ausgetragen' not in x]
        if len(c) >= 6:
            c = [c[0]] + c[2:]   # tira a Pre-season Cup
        de[c[0]] = (c[3], c[4], c[1])
ozc = {}
for x in oz.texto('ark_NSL_NSLchamps.shtml'):
    m = re.match(r'^(\d{4}(?:/\d{4})?)\s{2,}(.+?)\s{2,}', x)
    if m:
        a = m.group(1)
        ozc[a if '/' not in a else f'{a[:4]}/{a[-2:]}'] = m.group(2).strip()
out, n = [], {'campeao': [0, 0], 'vice': [0, 0], 'oz': [0, 0], 'premier': [0, 0]}
for e in csv.DictReader(open('data/coleta/aus-1/pacote/edicoes.csv', encoding='utf-8')):
    tp = e['temporada']
    d = de.get(tp)
    lin = f"{tp}: pacote {e['campeao']} / {e['vice']}"
    if d:
        c, v = (DE.get(x, nome(x, tp)) for x in d[:2])
        n['campeao'][0] += 1; n['campeao'][1] += c == e['campeao']
        n['vice'][0] += 1; n['vice'][1] += v == e['vice']
        lin += f" | de {d[0]} / {d[1]} {'OK' if (c, v) == (e['campeao'], e['vice']) else 'DIFERENTE'}"
        if len(d) > 2:
            pr = DE.get(d[2], nome(d[2], tp))
            nota = re.search(r'Premier\): ([^;]+)', e['observacao'])
            pac_pr = nota.group(1).strip() if nota else e['campeao']
            n['premier'][0] += 1; n['premier'][1] += pr == pac_pr
            lin += f" | premier de {pr}, pacote {pac_pr}"
    if tp in ozc:
        c = DE.get(ozc[tp], nome(ozc[tp], tp))
        c = 'Wollongong Wolves' if c == 'Wollongong' else c
        n['oz'][0] += 1; n['oz'][1] += c == e['campeao']
        lin += f" | oz {ozc[tp]} {'OK' if c == e['campeao'] else 'DIFERENTE'}"
    out.append(lin)
out.append('TOTAL (conferidos, iguais): ' + str(n))
open('revisao/AUS1/campeoes.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
