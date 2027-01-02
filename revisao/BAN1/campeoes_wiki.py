"""Revisão AS24 (02/01/2027): campeão e vice do PACOTE contra a lista "List of Bangladeshi football champions" da
Wikipédia en (cópia da coleta em data/coleta/ban-1/wikipedia/). Junta as linhas da tabela (1 célula por linha ou várias
na mesma linha). Uso (raiz): python -I revisao/BAN1/campeoes_wiki.py <pasta do pacote>"""
import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
t = open('data/coleta/ban-1/wikipedia/en_list_of_bangladeshi_football_champions.txt', encoding='utf-8').read()
linhas = []
for bloco in t.split('\n|-'):
    cel = []
    for l in bloco.strip().split('\n'):
        if l.startswith('!') or l.startswith('{|') or l.startswith('|}'): continue
        if l.startswith('|'):
            cel += [c.strip() for c in l[1:].split('||')]
    if cel: linhas.append(cel)
def limpa(c):
    c = re.sub(r'^[^|\[]*\|(?!\|)', '', c) if ('style=' in c.split('[[')[0]) else c
    c = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', c); c = re.sub(r'\{\{[^}]*\}\}', '', c); c = re.sub(r"<[^>]+>", ' / ', c)
    return re.sub(r"''+", '', c).strip()
wk = {}
for cel in linhas:
    cel = [limpa(c) for c in cel]
    m = re.match(r'(\d{4})(?:[–-](\d{2,4}))?', cel[0] if cel else '')
    if m and len(cel) >= 3:
        wk.setdefault(cel[0], cel[1:3])
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    t0 = e['temporada']; cand = [k for k in wk if k.startswith(t0[:4])]
    w = wk[cand[0]] if cand else None
    print(f"{t0}\tC={e['campeao']}\tV={e['vice']}\t|| wiki[{cand[0] if cand else '-'}] C={w[0] if w else '-'}\tV={w[1] if w else '-'}")
