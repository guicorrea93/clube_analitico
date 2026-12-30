"""Revisão IRQ1 (30/12/2026): 2025/26, os 9 jogos "DA" do ogol que ficaram fora do pacote e os placares em conflito, contra
a tabela final da RSSSF (classificacao_final do pacote), com os placares do transfermarkt (data/coleta/irq-1/transfermarkt/
gols_2025.json, da coleta). Uso: python -I revisao/IRQ1/t2026.py <pasta>"""
import csv, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
js = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if j['temporada'] == '2025/26']
cf = {r['clube']: [int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')] for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')) if r['temporada'] == '2025/26'}
tm = json.load(open('data/coleta/irq-1/transfermarkt/gols_2025.json', encoding='utf-8'))
def k(s): return re.sub(r'(sc|fc|al|club)', '', re.sub(r'[^a-z]', '', s.lower().replace('erbil', 'erbil').replace('misan', 'maysan')))
nomes = {k(c): c for c in cf}
nomes.update({k('Zakho'): 'Zakho', 'mosul': 'Al-Mosul', 'karmah': 'Al-Karma'})
MAPA = {'Al-Gharraf SC': 'Al-Gharraf', 'Al-Kahrbaa Club': 'Al-Kahrabaa', 'Al-Karkh SC': 'Al-Karkh', 'Al-Karma': 'Al-Karma',
        "Al-Mina'a SC": 'Al-Minaa', 'Al-Naft SC': 'Al-Naft', 'Al-Najaf FC': 'Al-Najaf', 'Al-Qasim SC': 'Al-Qasim',
        'Al-Quwa Al-Jawiya': 'Al-Quwa Al-Jawiya', 'Al-Shorta SC': 'Al-Shorta', 'Al-Talaba SC': 'Al-Talaba', 'Al-Zawraa SC': 'Al-Zawraa',
        'Amanat Baghdad': 'Amanat Baghdad', 'Diyala SC': 'Diyala', 'Duhok SC': 'Duhok', 'Erbil SC': 'Erbil', 'Mosul SC': 'Al-Mosul',
        'Naft Missan': 'Naft Maysan', 'Newroz SC': 'Newroz', 'Zakho SC': 'Zakho'}
def nm(s):
    if s in MAPA: return MAPA[s]
    kk = k(s)
    if kk in nomes: return nomes[kk]
    for a, b in nomes.items():
        if a and (a in kk or kk in a): return b
    return s
def tab(lista):
    tb = defaultdict(lambda: [0] * 6)
    for m, v, a, b in lista:
        for c, p, q in ((m, a, b), (v, b, a)):
            r = tb[c]; r[0] += 1; r[4] += p; r[5] += q; r[1 if p > q else 2 if p == q else 3] += 1
    return tb
base = [(j['mandante'], j['visitante'], int(j['gols_mandante']), int(j['gols_visitante'])) for j in js]
pares = {(j['mandante'], j['visitante'], j['data']) for j in js}
falta = [(nm(x['m']), nm(x['v']), x['gm'], x['gv'], x['data']) for x in tm if (nm(x['m']), nm(x['v']), x['data']) not in pares]
print('jogos do transfermarkt que não estão no pacote:', len(falta))
for f in falta: print('  ', f)
t0 = tab(base); print('tabela: pacote', sum(t0[c] == v for c, v in cf.items()), 'de', len(cf))
t1 = tab(base + [f[:4] for f in falta if f[2] is not None]); print('pacote + os do transfermarkt:', sum(t1[c] == v for c, v in cf.items()), 'de', len(cf))
for c, v in cf.items():
    if t1[c] != v: print('   ainda diferente', c, v, t1[c])
DA = {('Al-Naft', 'Al-Talaba', '2025-09-25'), ('Al-Mosul', 'Diyala', '2025-10-05'), ('Amanat Baghdad', 'Erbil', '2026-01-31'),
      ('Al-Najaf', 'Al-Qasim', '2026-02-05'), ('Amanat Baghdad', 'Zakho', '2026-04-03'), ('Al-Kahrabaa', 'Naft Maysan', '2026-04-17'),
      ('Al-Kahrabaa', 'Al-Najaf', '2026-05-02'), ('Al-Mosul', 'Al-Qasim', '2026-06-01'), ('Al-Kahrabaa', 'Al-Karma', '2026-06-02')}
so9 = [f[:4] for f in falta if (f[0], f[1], f[4]) in DA]
t2 = tab(base + so9)
print('== só os 9 "DA" do ogol, com o placar do transfermarkt:', len(so9), 'jogos;', sum(t2[c] == v for c, v in cf.items()), 'de', len(cf))
for c, v in cf.items():
    if t2[c] != v: print('   ainda diferente', c, v, t2[c])
print('== mando e placar do pacote x transfermarkt (mesmo par e mesma data, ou o par em até 3 dias)')
from datetime import date
def d(s): return date.fromisoformat(s)
tml = [(nm(x['m']), nm(x['v']), x['gm'], x['gv'], x['data']) for x in tm]
for j in js:
    m, v = j['mandante'], j['visitante']
    cand = [x for x in tml if {x[0], x[1]} == {m, v} and abs((d(x[4]) - d(j['data'])).days) <= 3]
    if not cand: print('  sem par no transfermarkt:', j['data'], m, v); continue
    x = cand[0]
    if x[0] != m:
        print(f"  MANDO: pacote {j['data']} {m} {j['gols_mandante']}-{j['gols_visitante']} {v} | transfermarkt {x[4]} {x[0]} {x[2]}-{x[3]} {x[1]}")
    elif (x[2], x[3]) != (int(j['gols_mandante']), int(j['gols_visitante'])):
        print(f"  PLACAR: pacote {j['data']} {m} {j['gols_mandante']}-{j['gols_visitante']} {v} | transfermarkt {x[4]} {x[2]}-{x[3]}  obs={j['observacao'][:80]}")
alt = []
for j in js:
    m, v, a, b = j['mandante'], j['visitante'], int(j['gols_mandante']), int(j['gols_visitante'])
    if j['data'] == '2026-03-21' and (m, v) == ('Al-Shorta', 'Al-Naft'): a, b = 1, 1
    if j['data'] == '2026-04-26' and (m, v) == ('Naft Maysan', 'Al-Shorta'): a, b = 0, 3
    alt.append((m, v, a, b))
t3 = tab(alt + so9)
print('== os 9 "DA" + Al-Shorta 1-1 Al-Naft (ogol e transfermarkt) + Naft Maysan 0-3 Al-Shorta (Wikipédia e transfermarkt):', sum(t3[c] == v for c, v in cf.items()), 'de', len(cf))
for c, v in cf.items():
    if t3[c] != v: print('   ainda diferente', c, v, t3[c])
