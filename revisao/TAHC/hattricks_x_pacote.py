"""Revisão TAHC (23/12/2026): jogos da tabela "Multiple hat-tricks" da Wikipédia en (Tahiti Cup, 2015-2025, com data e
placar) x pacote da tah-copa. Fonte que a coleta não usou. Só leitura. Uso (raiz): python -I revisao/TAHC/hattricks_x_pacote.py"""
import csv, json, re, sys, unicodedata
from datetime import date, timedelta
sys.stdout.reconfigure(encoding='utf-8')
MES = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
def n(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(as|a\.s\.|tamarii|fc)\b', ' ', s)
    return re.sub(r'[^a-z]', '', s)
t = json.load(open('data/cache/revisao/TAHC/wiki_en.json', encoding='utf-8'))['parse']['wikitext']
t = t.split('==Multiple hat-tricks==')[1].split(';Most hat-tricks')[0]
rows = []; last = None
for b in t.split('|-')[1:]:
    cel = [c.strip() for c in b.strip().split('\n') if c.strip().startswith('|')]
    cel = [re.sub(r'^\|(rowspan=\d+\s*\|)?', '', c).strip() for c in cel]
    cel = [re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c) for c in cel]
    if len(cel) >= 5:
        last = cel[1:5]
        rows.append(last)
P = 'data/coleta/tah-copa/pacote/partidas.csv'
js = list(csv.DictReader(open(P, encoding='utf-8')))
vistos = set(); ok = dif = nao = 0
for por, contra, plac, dt in rows:
    m = re.match(r'(\d+) (\w+) (\d{4})', dt.replace('Apríl', 'April'))
    d = date(int(m.group(3)), MES[m.group(2)], int(m.group(1)))
    k = (n(por), n(contra), d)
    if k in vistos: continue
    vistos.add(k)
    a, b = [int(x) for x in re.split(r'[–-]', plac)]
    cand = [j for j in js if {n(j['mandante']), n(j['visitante'])} >= {n(por), n(contra)} or (n(por) in n(j['mandante']) + n(j['visitante']) and n(contra) in n(j['mandante']) + n(j['visitante']))]
    cand = [j for j in cand if j['data'] and abs((date.fromisoformat(j['data']) - d).days) <= 3]
    if not cand:
        nao += 1; print('NÃO ACHADO', dt, por, contra, plac); continue
    j = cand[0]
    pj = (int(j['gols_mandante'] or -1), int(j['gols_visitante'] or -1))
    pl_ok = pj in ((a, b), (b, a))
    dt_ok = j['data'] == d.isoformat()
    if pl_ok and dt_ok: ok += 1
    else: dif += 1
    print('ok ' if pl_ok and dt_ok else 'DIF', dt, por, 'x', contra, plac, '| pacote', j['temporada'], j['fase'], j['data'], j['mandante'], j['gols_mandante'], '-', j['gols_visitante'], j['visitante'])
print('iguais', ok, 'diferentes', dif, 'não achados', nao)
