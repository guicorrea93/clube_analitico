"""Revisão BER1 (24/12/2026): campeões do pacote da ber-1 x tabela "Champions" da Wikipédia en (Bermudian Premier Division,
cache data/cache/revisao/BER1/). Só leitura. Uso (raiz): python -X utf8 -I revisao/BER1/cc_wiki_campeoes.py"""
import csv, json, re, sys
t = json.load(open('data/cache/revisao/BER1/wiki_en_Bermudian_Premier_Division.json', encoding='utf-8'))['parse']['wikitext']['*']
i = t.find('==Champions=='); t = t[i:t.find('|}', i)]
w = {}
for lin in t.split('|-'):
    m = re.search(r'\|\|\s*(?:\[\[[^|\]]*\|)?(\d{4})\D(\d{2})\]?\]?\s*\|\|(.*)', lin, re.S)
    if m:
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r'\1', m.group(3)).strip()
        w[f'{m.group(1)}/{m.group(2)}'] = nome
EQ = {'Somerset Cricket Club': 'Somerset Trojans', 'Dandy Town': 'Dandy Town Hornets', 'Boulevard Community Club': 'Boulevard Blazers',
      'Vasco da Gama': 'Vasco da Gama (Bermudas)', 'Hotels International FC': 'Hotels International', 'North Village Rams': 'North Village Community Club',
      'Robin Hood': 'Robin Hood FC'}
ok = 0
for e in csv.DictReader(open('data/coleta/ber-1/pacote/edicoes.csv', encoding='utf-8')):
    x = w.get(e['temporada'], '?')
    x2 = EQ.get(x, x)
    if x2 == e['campeao'] or (not e['campeao'] and 'abandon' in x.lower()):
        ok += 1
    else:
        print('DIF', e['temporada'], 'pacote:', e['campeao'] or '(sem)', '| wiki:', x)
print('iguais', ok, 'de', len(w), 'linhas da Wikipédia')
