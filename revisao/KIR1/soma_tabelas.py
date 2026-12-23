"""Revisão KIR1/TUV1 (23/12/2026): soma os jogos de cada fase/grupo do PACOTE e compara com tabelas_publicadas.csv do
próprio pacote (a tabela da RSSSF). Lista também posições que faltam nas tabelas. Só leitura.
Uso (raiz): python -I revisao/KIR1/soma_tabelas.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
pv = {e['temporada']: int(e['pontos_vitoria'] or 3) for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
soma = defaultdict(lambda: [0] * 7)
grupo_de = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    t, f = j['temporada'], j['fase']
    m, v = j['mandante'], j['visitante']
    gm, gv, esp = j['gols_mandante'], j['gols_visitante'], j['resultado_especial']
    if gm == '' and esp not in ('wo_m', 'wo_v', 'awd', 'wo', 'derrota_ambos'):
        continue
    for c, a, b, lado in ((m, gm, gv, 'm'), (v, gv, gm, 'v')):
        k = (t, f, c)
        r = soma[k]
        r[0] += 1
        if a != '':
            a, b = int(a), int(b)
            r[4] += a; r[5] += b
            if a > b: r[1] += 1
            elif a == b: r[2] += 1
            else: r[3] += 1
        else:
            # W.O.: quem venceu? (wo_m / wo_v / awd + observação)
            ven = 'm' if esp in ('wo_m',) else 'v' if esp == 'wo_v' else '?'
            if esp == 'derrota_ambos': r[3] += 1
            elif ven == lado: r[1] += 1
            elif ven == '?': r[6] += 1   # W.O. sem lado
            else: r[3] += 1
tabs = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tabs[(r['temporada'], r['fase'], r['grupo'])].append(r)
for (t, f, g), rs in sorted(tabs.items()):
    pos = sorted(int(r['posicao']) for r in rs)
    if pos != list(range(1, len(pos) + 1)):
        print(f'{t}\t{f}\t{g}\tposições da tabela: {pos}')
    for r in rs:
        c = r['clube']
        s = soma.get((t, f, c))
        if s is None:
            print(f'{t}\t{f}\t{g}\t{c}: na tabela, sem jogos'); continue
        pub = [r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]
        pub = [int(x) if x not in ('', None) else None for x in pub]
        calc = s[:6]
        dif = [i for i in range(6) if pub[i] is not None and pub[i] != calc[i]]
        if dif:
            print(f'{t}\t{f}\t{g}\t{c}: tabela J{pub[0]} V{pub[1]} E{pub[2]} D{pub[3]} {pub[4]}-{pub[5]} | jogos J{calc[0]} V{calc[1]} E{calc[2]} D{calc[3]} {calc[4]}-{calc[5]} (W.O. sem lado {s[6]})')
