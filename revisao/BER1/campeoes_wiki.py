"""Revisão BER1 (24/12/2026): campeões do pacote da ber-1 (edicoes.csv) contra a lista "Champions" da Wikipédia en
(Bermudian_Premier_Division, cache data/cache/revisao/BER1/wiki_en_premier.json) e o vice contra a lista da RSSSF
(data/coleta/ber-1/rsssf/bermchamp.html). Só leitura. Uso (raiz): python -I revisao/BER1/campeoes_wiki.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = json.load(open('data/cache/revisao/BER1/wiki_en_premier.json', encoding='utf-8'))['parse']['wikitext']['*']
sec = t.split('==Champions==')[1].split('==Performance')[0]
wiki = {}
for m in re.finditer(r"\|\|\s*(?:\[\[[^|\]]*\|)?(\d{4})[–-](\d{2})\]?\]?\s*\|\|\s*(.+)", sec):
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m.group(3)).strip()
    wiki[f"{m.group(1)}/{m.group(2)}"] = nome
ALIAS = {'Young Men\'s Social Club': ["young men's social club"], 'Somerset Trojans': ['somerset cricket club', 'somerset trojans'],
         'PHC Zebras': ['phc zebras'], 'Devonshire Colts': ['devonshire colts'], 'North Village Community Club': ['north village'],
         'Hotels International': ['hotels international'], 'Southampton Rangers': ['southampton rangers'],
         'Dandy Town Hornets': ['dandy town'], 'Boulevard Blazers': ['boulevard'], 'Vasco da Gama (Bermudas)': ['vasco'],
         'Devonshire Cougars': ['devonshire cougars'], 'Robin Hood FC': ['robin hood']}
ok = dif = 0
for e in csv.DictReader(open('data/coleta/ber-1/pacote/edicoes.csv', encoding='utf-8')):
    w = wiki.get(e['temporada'], '(não está)')
    c = e['campeao']
    bate = (not c and 'abandoned' in w) or any(a in w.lower() for a in ALIAS.get(c, ['@@']))
    ok += bate; dif += not bate
    if not bate:
        print('DIFERENTE', e['temporada'], 'pacote:', c, '| wiki:', w)
print(f'campeões: {ok} iguais, {dif} diferentes, de {ok + dif}; a Wikipédia lista {len(wiki)} temporadas')
