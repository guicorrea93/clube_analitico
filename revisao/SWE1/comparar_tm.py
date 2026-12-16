"""Revisão SWE1: jogos da Allsvenskan no pacote x calendário do transfermarkt (fonte que a coleta não usou).
Casamento por temporada + par de clubes (sem mando) + placar; mostra mando trocado, placar diferente, data diferente.
saison_id N = N/N+1 até 1957; desde 1958, saison_id N = ano N+1.
Uso (raiz): python -I revisao/SWE1/comparar_tm.py > revisao/SWE1/comparar_tm.txt"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/SWE1')
sys.stdout.reconfigure(encoding='utf-8')
import tm

MAPA = {'Hälsingborgs IF': 'Helsingborgs IF', 'IFK Holmsund (- 2022)': 'IFK Holmsund', 'Ludvika FFI (-1975)': 'Ludvika FfI',
        ' IF Saab': 'IF Saab', 'Ludvika FFI': 'Ludvika FfI'}
pk = defaultdict(list)
for r in csv.DictReader(open('data/coleta/swe-1/pacote/partidas.csv', encoding='utf-8')):
    pk[r['temporada']].append(r)


def temp(n):
    return f'{n}/{(n + 1) % 100:02d}' if n <= 1957 else str(n + 1)


def dd(a, b):
    try:
        return (date.fromisoformat(a) - date.fromisoformat(b)).days
    except Exception:
        return None


tot = Counter()
por_dec = defaultdict(Counter)
for n in range(1924, 2026):
    t = temp(n)
    tj = tm.ler(f'data/cache/revisao/SWE1/tm_SE1_{n}.html')
    if not tj:
        continue
    liga = [j for j in pk[t] if not j['fase'].startswith(('Play-off', 'Desempate'))]
    if len(tj) != len(liga):   # só temporadas completas no transfermarkt (as parciais misturam temporadas)
        print(f'{t}	PARCIAL	tm {len(tj)} jogos, pacote {len(liga)}', file=sys.stderr)
        continue
    idx = defaultdict(list)
    for j in liga:
        idx[frozenset((j['mandante'], j['visitante']))].append(j)
    usados = set()
    for x in tj:
        m, v = MAPA.get(x['m'], x['m']), MAPA.get(x['v'], x['v'])
        dec = (int(t[:4]) // 10) * 10
        cand = [j for j in idx.get(frozenset((m, v)), []) if id(j) not in usados]
        if not cand:
            print(f'{t}\tSEM PAR NO PACOTE\t{x["data"]} {m} {x["res"]} {v}'); tot['sem par'] += 1; continue
        # o mesmo mando primeiro; desempate pela data mais perto
        def chave(j):
            d = dd(j['data'], x['data']) if j['data'] and x['data'] else 9999
            ok = (j['gols_mandante'], j['gols_visitante']) == ((str(x['gm']), str(x['gv'])) if j['mandante'] == m else (str(x['gv']), str(x['gm'])))
            return (abs(d) if d is not None and abs(d) <= 1 else 9999, j['mandante'] != m, not ok, abs(d) if d is not None else 9999)
        j = sorted(cand, key=chave)[0]
        usados.add(id(j))
        tot['casados'] += 1; por_dec[dec]['casados'] += 1
        gm, gv = j['gols_mandante'], j['gols_visitante']
        gm = int(gm) if gm != '' else None; gv = int(gv) if gv != '' else None
        if j['mandante'] == m:
            if (gm, gv) != (x['gm'], x['gv']):
                tot['placar dif'] += 1; por_dec[dec]['placar dif'] += 1
                print(f"{t}\tPLACAR\t{j['data'] or '-'} {j['mandante']} {gm}-{gv} {j['visitante']} | tm {x['data']} {x['res']} r{x['rodada']} | {j['fonte']} {j['observacao'][:60]}")
            else:
                por_dec[dec]['placar ok'] += 1
        else:
            if (gm, gv) == (x['gv'], x['gm']):
                tot['mando trocado'] += 1; por_dec[dec]['mando trocado'] += 1
                print(f"{t}\tMANDO\t{j['data'] or '-'} {j['mandante']} {gm}-{gv} {j['visitante']} | tm {x['data']} {m} {x['res']} {v} r{x['rodada']} | {j['fonte']} {j['observacao'][:60]}")
            else:
                tot['mando+placar'] += 1; por_dec[dec]['placar dif'] += 1
                print(f"{t}\tMANDO+PLACAR\t{j['data'] or '-'} {j['mandante']} {gm}-{gv} {j['visitante']} | tm {x['data']} {m} {x['res']} {v} | {j['fonte']}")
        if j['data'] and x['data']:
            d = dd(j['data'], x['data'])
            k = 'data igual' if d == 0 else ('data ±1' if abs(d) == 1 else 'data dif')
            tot[k] += 1; por_dec[dec][k] += 1
            if abs(d) > 1:
                print(f"{t}\tDATA\t{j['data']} {j['mandante']} {gm}-{gv} {j['visitante']} | tm {x['data']} ({d:+d} d) | {j['fonte']} {j['observacao'][:50]}")
        elif x['data'] and not j['data']:
            tot['só o tm tem data'] += 1; por_dec[dec]['só o tm tem data'] += 1
print(tot, file=sys.stderr)
for d in sorted(por_dec):
    print(d, dict(por_dec[d]), file=sys.stderr)
