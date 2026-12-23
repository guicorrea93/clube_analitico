"""Jogos possivelmente em dobro no pacote: mesmo par de clubes e mesmo placar (na mesma ordem ou invertido) na mesma
temporada com datas até 3 dias de distância, ou com o mesmo dia e mês de outra temporada (ano digitado errado).
Também lista os pares que se repetem 3 vezes ou mais na mesma fase. Uso: python -I revisao/BRDF1/duplos.py <slug>"""
import csv, sys, datetime, collections
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pt = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))


def d(x):
    try:
        return datetime.date.fromisoformat(x)
    except ValueError:
        return None


def chave(p):
    if p['gols_mandante'] == '':
        return None
    a, b = (p['mandante'], int(p['gols_mandante'])), (p['visitante'], int(p['gols_visitante']))
    return tuple(sorted([a, b]))


por = collections.defaultdict(list)
for p in pt:
    k = chave(p)
    if k:
        por[k].append(p)
vistos = set()
for k, lst in por.items():
    for i, a in enumerate(lst):
        for b in lst[i + 1:]:
            da, db = d(a['data']), d(b['data'])
            if not da or not db:
                continue
            if a['temporada'] == b['temporada'] and abs((da - db).days) <= 3:
                print('MESMA TEMPORADA', a['temporada'], a['data'], a['fase'], a['mandante'], a['gols_mandante'], 'x', a['gols_visitante'], a['visitante'], '|', b['data'], b['fase'], b['mandante'], b['gols_mandante'], 'x', b['gols_visitante'], b['visitante'])
            elif a['temporada'] != b['temporada'] and (da.month, da.day) == (db.month, db.day) and a['mandante'] == b['mandante']:
                print('OUTRA TEMPORADA (mesmo dia/mês)', a['temporada'], a['data'], a['mandante'], a['gols_mandante'], 'x', a['gols_visitante'], a['visitante'], '|', b['temporada'], b['data'])
c = collections.Counter((p['temporada'], p['fase'], frozenset((p['mandante'], p['visitante']))) for p in pt)
for (t, f, par), n in sorted(c.items(), key=lambda x: x[0][0]):
    if n >= 3:
        print('PAR %dx NA FASE' % n, t, f, sorted(par))
# sequências de rodadas iguais entre temporadas (cópia de outra página): mesmo mandante, visitante, placar e dia/mês
seq = collections.defaultdict(set)
for p in pt:
    if p['data'] and p['gols_mandante'] != '':
        seq[(p['data'][5:], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'])].add(p['temporada'])
copia = collections.Counter()
for k, ts in seq.items():
    if len(ts) > 1:
        copia[tuple(sorted(ts))] += 1
for ts, n in copia.items():
    if n >= 2:
        print('IGUAIS ENTRE TEMPORADAS', ts, n, 'jogos (dia/mês, mandante, visitante e placar iguais)')
