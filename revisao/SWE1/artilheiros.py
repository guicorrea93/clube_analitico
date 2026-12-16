"""Revisão SWE1: artilheiros do pacote (RSSSF zwedtops) x Wikipédia en "List of Swedish football champions" (coluna
Top scorer, desde 1930/31) e x infobox da Wikipédia sv ("Bästa målgörare"). Uso (raiz): python -I revisao/SWE1/artilheiros.py"""
import csv, io, json, os, re, sys, unicodedata
from collections import defaultdict
import pandas as pd
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/SWE1/'
art = defaultdict(list)
for r in csv.DictReader(open('data/coleta/swe-1/pacote/artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)
w = json.load(open(C + 'enwiki_champions.json', encoding='utf-8'))['parse']['wikitext']['*']


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c))


def limpa(s):
    s = re.sub(r'<ref.*?(/>|</ref>)', '', s)
    s = re.sub(r'\{\{[^{}]*\}\}', '', s)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    return s.strip()


en = {}
for linha in w.split('\n|-'):
    cel = [c for c in re.split(r'\|\||\n\|', linha) if c.strip()]
    if len(cel) >= 5:
        m = re.search(r'\|(\d{4})(?:&ndash;|–)?(\d{0,2})\]\]', cel[0])
        if not m:
            continue
        t = f'{m.group(1)}/{m.group(2)}' if m.group(2) else m.group(1)
        en[t] = (limpa(cel[3]), limpa(cel[4]))


def sv_info(t):
    tt = f'{t[:4]}-{int(t[:4]) + 1}' if '/' in t else t
    f = f'{C}svwiki_page_{tt}.html'
    h = open(f, encoding='utf-8').read() if os.path.exists(f) else json.load(open(f'{C}svwiki_html_{tt}.json', encoding='utf-8'))['parse']['text']['*']
    h = re.sub(r'(colspan|rowspan)="(\d+)[^"]*"', r'\1="\2"', h)
    for x in pd.read_html(io.StringIO(h))[:2]:
        if x.shape[1] == 2:
            for _, r in x.iterrows():
                if str(r.iloc[0]).lower().startswith(('bästa målgörare', 'skyttekung')):
                    return str(r.iloc[1])
    return None


iguais = n = 0
for t in sorted(set(art) | set(en), key=lambda s: (int(s[:4]), s)):
    pk = art.get(t, [])
    e = en.get(t)
    s = sv_info(t) if int(t[:4]) >= 1924 else None
    gols_pk = {x['gols'] for x in pk}
    nomes_pk = {norm(x['jogador']).split()[-1] for x in pk if x['jogador'].split()}
    gol_en = re.findall(r'\d+', e[1]) if e else []
    gol_sv = re.findall(r'\((\d+) mål', s or '')
    ok_en = e and gol_en and gol_en[0] in gols_pk and any(nm in norm(e[0]) for nm in nomes_pk)
    ok_sv = s and gol_sv and gol_sv[0] in gols_pk and any(nm in norm(s) for nm in nomes_pk)
    n += 1
    if ok_en and (ok_sv or s is None):
        iguais += 1
        continue
    print(f"{t}\tpacote: {'; '.join(x['jogador'] + ' ' + x['gols'] + ' (' + x['clube'] + ')' for x in pk) or '—'}\ten: {e[0][:90] + ' ' + e[1] if e else '—'}\tsv: {(s or '—')[:110]}")
print(f'{n} temporadas; iguais nas três: {iguais}', file=sys.stderr)
