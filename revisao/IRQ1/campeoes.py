"""Revisão IRQ1 (30/12/2026): campeão, vice e 3º do pacote (commit 163fa383c) x a lista da Wikipédia en
"List of Iraqi football champions" (cache data/cache/revisao/IRQ1/en_lista.json). Uso: python -I revisao/IRQ1/campeoes.py <pasta>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
w = json.load(open('data/cache/revisao/IRQ1/en_lista.json', encoding='utf-8'))['parse']['wikitext']['*']
w = w.split('present: Iraq Stars League===')[1]
ALIAS = {'Al-Tayaran': 'Al-Quwa Al-Jawiya', 'Al-Jamiea': 'Al-Talaba', 'Al-Shabab': 'Al-Shabab de Baghdad',
         'Al-Jaish SC (Baghdad)': 'Al-Jaish', 'Salahaddin FC': 'Salahaddin', 'Erbil SC': 'Erbil'}
def nome(cel):
    m = re.search(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', cel)
    if not m: return cel.strip()
    alvo, txt = m.group(1).strip(), (m.group(2) or m.group(1)).strip()
    if txt in ALIAS: return ALIAS[txt]
    if alvo in ALIAS: return ALIAS[alvo]
    return re.sub(r'\s+(SC|FC)(\s*\(.*\))?$', '', alvo)
linhas = {}
for bloco in w.split('\n|-')[1:]:
    cel = [c for c in re.split(r'\n\|', '\n' + bloco.strip()) if c.strip()]
    if not cel: continue
    m = re.search(r'(\d{4})[–-](\d{2})', cel[0]) or re.search(r'\|(\d{4})\]\]', cel[0])
    if not m: continue
    t = f"{m.group(1)}/{m.group(2)}" if m.lastindex == 2 else m.group(1)
    if 'colspan' in bloco:
        linhas[t] = ('—', '—', '—', re.sub(r'.*\|', '', cel[1])[:60]); continue
    linhas[t] = tuple(nome(c.split('|', 1)[-1] if c.startswith('bgcolor') else c) for c in cel[1:4]) + ('',)
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
cf = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], {})[int(r['posicao'])] = r['clube']
ok = {'c': 0, 'v': 0, 't': 0}; n = 0
for t, e in eds.items():
    k = t if t in linhas else ('2019/20' if t == '2019/20' else t)
    W = linhas.get(k)
    if not W:
        print(f'{t}: sem linha na Wikipédia ({e["campeao"]} / {e["vice"]})'); continue
    n += 1
    nos = (e['campeao'] or '—', e['vice'] or '—', cf.get(t, {}).get(3, '—') if e['campeao'] else '—')
    for i, kk in enumerate('cvt'):
        if nos[i] == W[i]: ok[kk] += 1
    if nos != W[:3]:
        print(f'{t}: pacote {nos} | Wikipédia {W[:3]} {W[3]}')
print(f'comparadas {n}: campeão {ok["c"]}, vice {ok["v"]}, 3º {ok["t"]} iguais')
print('na Wikipédia e não no pacote:', sorted(set(linhas) - set(eds)))
