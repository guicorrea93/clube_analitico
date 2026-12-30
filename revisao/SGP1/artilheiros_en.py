"""Revisão SGP1/VIE1 (30/12/2026): artilheiro de cada temporada do pacote (extraído do commit) ao lado do trecho "top scorer(s)"
do artigo da temporada na Wikipédia en (data/cache/revisao/<P>/en_<ano>.json). Só leitura.
Uso (raiz): python -I revisao/SGP1/artilheiros_en.py <P> <pasta do pacote>"""
import csv, json, re, sys, os, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
G, P = sys.argv[1], sys.argv[2].rstrip('/') + '/'
for r in csv.DictReader(open(P + 'artilheiros.csv', encoding='utf-8')):
    t = r['temporada'].replace('/', '%E2%80%93')
    f = f'data/cache/revisao/{G}/en_{t}.json'
    if not os.path.exists(f): continue
    try: w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    except Exception: print(r['temporada'], 'sem artigo'); continue
    sobrenome = r['jogador'].split()[-1]
    m = [x.start() for x in re.finditer(re.escape(sobrenome), w)]
    i = w.lower().find('top scorer'); i = i if i >= 0 else w.lower().find('goalscorer')
    trecho = re.sub(r'\{\{[Ff]lag(icon)?\|[^}]*\}\}|<ref.*?</ref>|<ref[^>]*/>', '', w[i:i + 900], flags=re.S) if i >= 0 else ''
    trecho = re.sub(r'\s+', ' ', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', trecho))
    print(f"{r['temporada']} pacote {r['jogador']} ({r['clube']}) {r['gols']} | en: {trecho[:420]}")
