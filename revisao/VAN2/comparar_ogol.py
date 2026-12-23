"""Revisão VAN2 (23/12/2026): jogos do ogol ("Liga Vanuatu" 1748 = liga de Port Vila; revisao/VAN2/ogol_<id>.csv) x pacote
da van-2. Casa por temporada + par de clubes (sem ordem) + placar; depois mando e data. Só leitura.
Uso (raiz): python -I revisao/VAN2/comparar_ogol.py"""
import csv, re, sys, os
from collections import defaultdict, Counter
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
ED = {'2010/11': 33138, '2011/12': 33111, '2012/13': 52954, '2013/14': 68304, '2014/15': 86577, '2016': 118510,
      '2017': 118550, '2017/18': 130190, '2018/19': 133644, '2019/20': 160459, '2020/21': 162390, '2021/22': 175524,
      '2022/23': 183969, '2009/10': 39117}
AL = {'galaxy': 'ABM Galaxy', 'abm galaxy': 'ABM Galaxy', 'sia raga': 'Siaraga Port Vila', 'amicale': 'Amicale',
      'tupuji imere': 'Tupuji Imere', 'narak': 'Narak Tegapu'}
def norm(n):
    k = re.sub(r'\s+fc$', '', n.strip().lower())
    if k in AL: return AL[k]
    return {c.lower(): c for c in CL}.get(k, n)
CL = [r['clube'] for r in csv.DictReader(open('data/coleta/van-2/pacote/clubes.csv', encoding='utf-8'))]
pac = defaultdict(list)
for j in csv.DictReader(open('data/coleta/van-2/pacote/partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
def dt(s):
    try: return date.fromisoformat(s)
    except Exception: return None
def dias(a, b):
    a, b = dt(a), dt(b)
    return abs((a - b).days) if a and b else 999
tot = Counter(); dif = []
for t, ed in ED.items():
    arq = f'revisao/VAN2/ogol_{ed}.csv'
    if not os.path.exists(arq): continue
    og = list(csv.DictReader(open(arq, encoding='utf-8')))
    livres = list(pac[t])
    for o in og:
        m, v = norm(o['mandante']), norm(o['visitante'])
        if m not in CL or v not in CL:
            dif.append((t, 'clube não reconhecido', o['mandante'], o['visitante'])); continue
        cand = [j for j in livres if {j['mandante'], j['visitante']} == {m, v}]
        if not cand:
            dif.append((t, 'sem par no pacote', f"{o['data']} {m} {o['gols_mandante']}-{o['gols_visitante']} {v}", '')); tot['sem par'] += 1; continue
        def chave(j):
            mesmo = (j['mandante'] == m and j['gols_mandante'] == o['gols_mandante'] and j['gols_visitante'] == o['gols_visitante']) or \
                    (j['mandante'] == v and j['gols_mandante'] == o['gols_visitante'] and j['gols_visitante'] == o['gols_mandante'])
            dd = dias(j['data'], o['data'])
            return (not mesmo, dd)
        cand.sort(key=chave); j = cand[0]; livres.remove(j)
        tot['casados'] += 1
        if j['mandante'] == m:
            pm, pv = j['gols_mandante'], j['gols_visitante']
        else:
            pm, pv = j['gols_visitante'], j['gols_mandante']; tot['mando invertido'] += 1
        if (pm, pv) == (o['gols_mandante'], o['gols_visitante']): tot['placar igual'] += 1
        else:
            dif.append((t, 'placar', f"pacote {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} {j['resultado_especial']}", f"ogol {o['data']} {o['mandante']} {o['resultado']} {o['visitante']} {o['url']}"))
        if j['data'] == o['data']: tot['data igual'] += 1
        elif dias(j['data'], o['data']) <= 1: tot['data ±1'] += 1
        else:
            tot['data diferente'] += 1
            dif.append((t, 'data', f"pacote {j['data'] or '(sem)'} {j['mandante']} x {j['visitante']}", f"ogol {o['data']} {o['url']}"))
    print(f'{t}: ogol {len(og)} jogos; pacote {len(pac[t])}; casados {len(pac[t]) - len(livres)}')
print(dict(tot))
for d in dif: print(*d, sep=' | ')
