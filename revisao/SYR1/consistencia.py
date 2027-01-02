"""Revisão AS24 (02/01/2027): conferências internas do PACOTE (extraído do commit): gols com autor x placar, nomes de
autores com lixo (cp1252, '*', '?', números), resultado especial (bt/awd/wo), tabela dos jogos x classificação final
(edições de fase única com todos os jogos), (nomes de clubes: revisao/IRQ1/nomes.py).
Uso (raiz): python -I revisao/<P>/consistencia.py <pasta do pacote>"""
import csv, re, sqlite3, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
js = ler('partidas.csv'); gs = ler('gols.csv'); eds = {e['temporada']: e for e in ler('edicoes.csv')}
cf = collections.defaultdict(list)
for r in ler('classificacao_final.csv'): cf[r['temporada']].append(r)
jid = {j['id']: j for j in js}
por = collections.defaultdict(collections.Counter)
for g in gs: por[g['partida_id']][g['clube']] += 1
print('== gols com autor acima do placar')
n = 0
for pid, c in por.items():
    j = jid.get(pid)
    if not j: print('  gol de jogo inexistente', pid); continue
    for clube, q in c.items():
        lado = 'gols_mandante' if clube == j['mandante'] else 'gols_visitante' if clube == j['visitante'] else None
        if lado is None: print('  gol de clube que não jogou', pid, clube); continue
        if j[lado] == '' or q > int(j[lado]): n += 1; print('  ', pid, j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'], '| autores', clube, q)
print('  total', n)
print('== nomes de autores suspeitos')
sus = collections.Counter()
for g in gs:
    nm = g['jogador']
    if re.search(r'[\x80-\x9f]|Ã|Â|\*|\?|\d|\(|\)|^\W|\s{2,}|^\s|\s$', nm) or len(nm) < 3: sus[nm] += 1
for k, v in sus.most_common(40): print('  ', repr(k), v)
print('== resultado especial')
for j in js:
    if j['resultado_especial'] in ('awd', 'wo', 'wo_m', 'wo_v') and j['gols_mandante'] == '':
        print('  ', j['id'], j['resultado_especial'], j['mandante'], 'x', j['visitante'], '|', j['observacao'][:110])
print('== tabela dos jogos x classificação (fase única, todos os jogos)')
for t, e in eds.items():
    jj = [j for j in js if j['temporada'] == t]
    if not jj or not cf[t] or len({j['fase'] for j in jj}) > 1: continue
    pv = int(e['pontos_vitoria'] or 2); tab = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for j in jj:
        m, v = j['mandante'], j['visitante']
        if j['gols_mandante'] == '':
            continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, x, y in ((m, a, b), (v, b, a)):
            T = tab[c]; T[0] += 1; T[4] += x; T[5] += y
            T[1 if x > y else 2 if x == y else 3] += 1
    dif = []
    for r in cf[t]:
        if '' in (r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']): continue
        T = tab.get(r['clube'])
        pub = [int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
        if T != pub: dif.append(f"{r['clube']} pub {pub} jogos {T}")
    if dif: print(f'  {t}: {len(dif)} linhas: ' + ' | '.join(dif[:3]))
print('== nomes de clubes: ver revisao/IRQ1/nomes.py (rodado à parte)')
