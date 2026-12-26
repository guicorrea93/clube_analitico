"""Revisão UKR1: artilheiros do pacote (Wikipédia en, "List of Ukrainian football champions") x a tabela "Найкращі
бомбардири" da Wikipédia ucraniana (página da liga), 2ª fonte (D-75). Uso (raiz): python -I revisao/UKR1/artilheiros.py"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
w = json.load(open('data/cache/revisao/UKR1/ukwiki_champ.json', encoding='utf-8'))['parse']['wikitext']['*']
w = w[w.find('== Найкращі бомбардири =='):]
w = w[:w.find('\n== ', 10)]
uk = {}
for bloco in w.split('\n|-')[1:]:
    ls = [l for l in bloco.strip().split('\n') if l.startswith('|')]
    if len(ls) < 2:
        continue
    m = re.search(r'\|(\d{4})(?:[-–](\d{2}))?\]\]', ls[0])
    if not m:
        continue
    t = m.group(1) if not m.group(2) else f'{m.group(1)}/{m.group(2)}'
    cel = ls[1]
    gols = re.findall(r',\s*(\d+)\)', cel)
    nomes = re.findall(r'\[\[[^\]|]+\|([^\]]+)\]\]\s*\(', cel)
    uk[t] = (nomes, gols, re.sub(r'\[\[[^\]|]*\|([^\]]+)\]\]', r'\1', cel)[:150])
pk = {}
for r in csv.DictReader(open('data/coleta/ukr-1/pacote/artilheiros.csv', encoding='utf-8')):
    pk.setdefault(r['temporada'], []).append((r['jogador'], r['clube'], r['gols']))
for t in sorted(set(pk) | set(uk)):
    a = pk.get(t, [])
    b = uk.get(t, ([], [], ''))
    ga = sorted({x[2] for x in a})
    gb = sorted(set(b[1]))
    print(t, 'IGUAL' if ga == gb and len(a) == len(b[0]) else 'VER', '| pacote:', a, '| uk:', b[2])
