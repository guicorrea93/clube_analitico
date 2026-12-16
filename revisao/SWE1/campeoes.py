"""Revisão SWE1: campeão e vice das 132 edições do pacote x Wikipédia en "List of Swedish football champions" (campeão e
vice) e x Wikipédia sv "Svenska mästare i fotboll" (campeão). Uso (raiz): python -I revisao/SWE1/campeoes.py"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/SWE1/'
ed = list(csv.DictReader(open('data/coleta/swe-1/pacote/edicoes.csv', encoding='utf-8')))
w = json.load(open(C + 'enwiki_champions.json', encoding='utf-8'))['parse']['wikitext']['*']
sv = json.load(open(C + 'svwiki_mastare.json', encoding='utf-8'))['parse']['wikitext']['*']


def limpa(s):
    s = re.sub(r'^\s*(bgcolor|style|align)[^|]*\|', '', s)
    s = re.sub(r'<br\s*/?>.*', '', s)
    s = re.sub(r'<sup>.*?</sup>', '', s)
    s = re.sub(r'\{\{#tag:ref.*?\}\}', '', s)
    s = re.sub(r'<ref.*?(/>|</ref>)', '', s)
    s = re.sub(r'\{\{[^{}]*\}\}', '', s)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r"\(\d+\)|'''|''", '', s)
    return s.strip()


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('halsingborg', 'helsingborg').replace(' fotboll', '').replace('hammarby if', 'hammarby')
    s = re.sub(r'[^a-z0-9 ]', '', s)
    return s.strip()


ALIAS = {'hammarby': 'hammarby if', 'ik sirius': 'ik sirius', 'djurgardens if': 'djurgardens if'}
en = {}
for linha in w.split('\n|-'):
    cel = [c for c in re.split(r'\|\||\n\|', linha) if c.strip()]
    if len(cel) >= 3:
        m = re.search(r'\|(\d{4}(?:&ndash;|–)?\d{0,2})\]\]', cel[0]) or re.search(r'(\d{4})', cel[0])
        if not m:
            continue
        ano = m.group(1).replace('&ndash;', '/').replace('–', '/')
        if '/' in ano:
            a = int(ano[:4]); ano = f'{a}/{str(a+1)[2:]}'
        en.setdefault(ano, (limpa(cel[1]), limpa(cel[2])))
svc = {}
for m in re.finditer(r'\*\s*\[\[([^|\]]*)\|(\d{4})\]\]\s*[–-]\s*(.+)', sv):
    a = m.group(2)
    mm = re.search(r'(\d{4}/\d{4})', m.group(1))
    if mm:
        a = mm.group(1)
    if '/' in a:
        a = f'{a[:4]}/{str(int(a[:4])+1)[2:]}'
    svc[a] = limpa(m.group(3))
n = ok_c = ok_v = 0
for e in ed:
    t = e['temporada']
    if e['oficial'] == 'não':
        print(f"{t}: não oficial ({e['campeao']}, {e['vice']}); en: {en.get(t)}")
        continue
    n += 1
    c_en, v_en = en.get(t, ('?', '?'))
    c_sv = svc.get(t, '?')
    bc = norm(c_en) == norm(e['campeao']) and norm(c_sv) == norm(e['campeao'])
    bv = norm(v_en) == norm(e['vice'])
    ok_c += bc; ok_v += bv
    if not (bc and bv):
        print(f"{t}: pacote {e['campeao']} / {e['vice']} | en {c_en} / {v_en} | sv {c_sv}")
print(f'oficiais {n}; campeão igual nas duas: {ok_c}; vice igual à en: {ok_v}')
print('en sem edição no pacote:', sorted(set(en) - {e["temporada"] for e in ed}))
