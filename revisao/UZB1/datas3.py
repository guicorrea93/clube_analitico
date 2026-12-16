"""Revisão UZB1: datas dos jogos do pacote (2007 em diante) x transfermarkt x RSSSF (lida pelo código da coleta,
coleta/uzb-1/fontes.py, só leitura). Classifica: pacote contra as duas (RSSSF = transfermarkt), pacote = RSSSF contra o
transfermarkt (e o ogol = transfermarkt), as três diferentes. Uso (raiz): python -I revisao/UZB1/datas3.py > revisao/UZB1/datas3.txt"""
import csv, re, sys
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/UZB1')
sys.path.insert(0, 'coleta/uzb-1')
import tm
from tm_nomes import TM
import fontes as F
sys.stdout.reconfigure(encoding='utf-8')


def perto(lst, par, d):
    c = [x for x in lst if (x['mandante'], x['visitante']) == par]
    if not c:
        return None
    c.sort(key=lambda x: abs((date.fromisoformat(x['data']) - date.fromisoformat(d)).days) if x.get('data') and d else 999)
    return c[0]


P = 'data/coleta/uzb-1/pacote/'
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
tot = Counter()
por_ano = defaultdict(Counter)
for s in range(2006, 2026):
    tp = str(s + 1)
    tms = [dict(mandante=TM[t['m']], visitante=TM[t['v']], data=t['data']) for t in tm.ler(f'data/cache/revisao/UZB1/tm_{s}.html')
           if t['m'] in TM and t['v'] in TM]
    rs = F.rsssf_jogos(tp)
    for j in pac[tp]:
        if not j['data']:
            continue
        par = (j['mandante'], j['visitante'])
        t = perto(tms, par, j['data'])
        r = perto(rs, par, j['data'])
        if not t or not t['data']:
            continue
        td, rd, pd = t['data'], (r or {}).get('data'), j['data']
        if pd == td:
            k = 'pacote = tm'
        elif rd and rd == td:
            k = 'PACOTE contra RSSSF e tm'
        elif rd and pd == rd:
            k = 'pacote = RSSSF, tm diferente'
        else:
            k = 'as três diferentes' if rd else 'pacote x tm (sem RSSSF)'
        tot[k] += 1
        por_ano[tp][k] += 1
        if k != 'pacote = tm':
            mo = re.search(r'o ogol dá (\d{4}-\d\d-\d\d)', j['observacao'])
            print(tp, k, '|', pd, j['mandante'], j['gols_mandante'] + '-' + j['gols_visitante'], j['visitante'], '| tm', td,
                  '| RSSSF', rd, '| fonte', j['fonte'], ('| ogol ' + mo.group(1)) if mo else '')
print(dict(tot))
for a in sorted(por_ano):
    print(a, dict(por_ano[a]))
