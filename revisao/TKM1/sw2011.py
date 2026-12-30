"""Revisão TKM1 (30/12/2026): 2011 (pacote sem datas, liga de 4 turnos): placares do Soccerway por par ordenado
(mandante, visitante) contra o conjunto dos placares do pacote para o mesmo par. Uso: python -I revisao/TKM1/sw2011.py <pac>"""
import csv, re, sys, importlib.util
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
sys.argv = ['x', 'TKM1', P, 'Asia/Ashgabat'] + [f'{y}={y}' for y in range(2012, 2027)]
spec = importlib.util.spec_from_file_location('c', 'revisao/TKM1/comparar_sw.py')
import io, contextlib
buf = open(__import__('os').devnull, 'w', encoding='utf-8')
with contextlib.redirect_stdout(buf):
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
mapa = dict(m.GMAPA)
mapa.update({'Gara Altyn': 'Gara Altyn', 'Yedigen': 'HTTU', 'Turan': 'Turan Daşoguz', 'Sagadam': 'Şagadam',
             'FC Asgabat': 'FK Aşgabat', 'Nebitci': 'Nebitçi', 'Bagtyyarlyk-Lebap': 'Lebap'})
sw, _ = m.feed('2011')
pk = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['temporada'] == '2011':
        pk[(j['mandante'], j['visitante'])].append((j['gols_mandante'], j['gols_visitante'], j['resultado_especial']))
ok = 0; dif = []
for s in sw:
    a, b = mapa.get(s['m'], s['m']), mapa.get(s['v'], s['v'])
    lista = pk.get((a, b), [])
    if (str(s['gm']), str(s['gv']), '') in lista or (str(s['gm']), str(s['gv']), 'awd') in lista:
        ok += 1
    else:
        dif.append(f"{s['data']} {a} {s['gm']}-{s['gv']} {b} | pacote para o par: {lista}")
print('2011: sw', len(sw), 'placar achado no par', ok, 'não achado', len(dif))
for x in dif: print('  ', x)
