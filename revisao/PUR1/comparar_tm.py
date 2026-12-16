"""Revisão PUR1 (16/12/2026): jogos do transfermarkt (fonte nova; PRA1 = Apertura, PRC1 = Clausura, fase de liga;
cache data/cache/revisao/PUR1/tm_*.html, lidos por revisao/PUR1/tm.py) x jogos do pacote da pur-1. Casa por par de clubes e
data (±1 dia); diz placar e mando diferentes. Só leitura. Uso (raiz): python -I revisao/PUR1/comparar_tm.py"""
import csv, glob, os, re, sys, unicodedata
from collections import Counter, defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tm  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/pur-1/pacote/'
ALIAS = {'puertoricosurf': 'Puerto Rico Surf SC', 'eftaurinosdecayey': 'Taurinos de Cayey', 'fcmayaguez': 'Mayagüez FC',
         'dsedusoccer': 'DS Edusoccer', 'edusoccer': 'DS Edusoccer', 'caribesoccerclub': 'Caribe Soccer', 'cffraigcomar': 'Fraigcomar'}


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s)


pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
clubes = {k(j[c]): j[c] for j in pj for c in ('mandante', 'visitante')}
idx = defaultdict(list)
for j in pj:
    if j['data']:
        idx[frozenset((j['mandante'], j['visitante']))].append(j)
res, dif, sem = Counter(), [], Counter()
dias = defaultdict(Counter)
for f in sorted(glob.glob('data/cache/revisao/PUR1/tm_PR*.html')):
    for t in tm.ler(f):
        m = ALIAS.get(k(t['m'])) or clubes.get(k(t['m']))
        v = ALIAS.get(k(t['v'])) or clubes.get(k(t['v']))
        if not m or not v:
            sem[(t['m'].strip(), t['v'].strip())] += 1; continue
        c = [j for j in idx[frozenset((m, v))] if t['data'] and abs((date.fromisoformat(j['data']) - date.fromisoformat(t['data'])).days) <= 1]
        if not c:
            res['sem par'] += 1; dif.append(('sem par', os.path.basename(f), t['data'], m, v, t['res'])); continue
        j = min(c, key=lambda j: abs((date.fromisoformat(j['data']) - date.fromisoformat(t['data'])).days))
        res['casados'] += 1
        dias[j['temporada']][(date.fromisoformat(t['data']) - date.fromisoformat(j['data'])).days] += 1
        gm, gv = t['gm'], t['gv']
        if j['mandante'] != m:
            res['mando trocado'] += 1; gm, gv = gv, gm
            dif.append(('mando', j['temporada'], j['data'], j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", os.path.basename(f)))
        if gm is None:
            res['tm sem placar (' + t['res'] + ')'] += 1; continue
        if j['gols_mandante'] == '' or (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            dif.append(('placar', j['temporada'], j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'tm {gm}-{gv}', j['resultado_especial'], j['observacao']))
        else:
            res['placar igual'] += 1
print(dict(res))
print('nomes sem mapa:', sem.most_common(10))
for x in dif:
    print(*x, sep=' | ')
for t in sorted(dias):
    print('datas (tm - pacote)', t, dict(sorted(dias[t].items())))
