"""Jogos em dobro prováveis: mesmo confronto e placar na edição, um da RSSSF e outro do ogol (ou dois da RSSSF), com
datas a até 3 dias uma da outra, contando também o ano trocado (a RSSSF com o ano anterior). Grava a lista em
revisao/BRC/duplos_lista.csv. Uso: python -I revisao/BRC/duplos2.py"""
import sys, os, collections, datetime, csv
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, SLUGS
sys.stdout.reconfigure(encoding='utf-8')
out = []
for s in SLUGS:
    pt = pacote(s, 'partidas.csv')
    g = collections.defaultdict(list)
    for p in pt:
        if p['gols_mandante'] != '' and p['data']:
            g[(p['temporada'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'])].append(p)
    for k, v in g.items():
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                a, b = v[i], v[j]
                da, db = datetime.date.fromisoformat(a['data']), datetime.date.fromisoformat(b['data'])
                dif = min(abs((da - db).days), abs((da.replace(year=db.year) - db).days) if (da.month, da.day) != (2, 29) else 99)
                if dif <= 3:
                    out.append([s, k[0], a['data'], b['data'], a['mandante'], a['gols_mandante'], a['gols_visitante'], a['visitante'],
                                a['fase'], b['fase'], a['fonte'], b['fonte']])
with open(os.path.join(os.path.dirname(__file__), 'duplos_lista.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['competicao', 'temporada', 'data_1', 'data_2', 'mandante', 'gm', 'gv', 'visitante', 'fase_1', 'fase_2', 'fonte_1', 'fonte_2'])
    w.writerows(out)
c = collections.Counter((r[0], r[1]) for r in out)
print(len(out), dict(c))
