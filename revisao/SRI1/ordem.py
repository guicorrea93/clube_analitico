"""Revisão SRI1 (02/01/2027; serve às 6 ligas do AS27): a ordem dos eliminados na mesma fase, pacote x campanha toda (D-295:
sem isento, a campanha toda, com os mata-matas; pontos por jogo só quando os grupos têm tamanhos diferentes, D-263 item 2).
Lista as edições em que a ordem do pacote difere. Só olha edições com mais de uma fase e clubes com jogos.
Uso: python -I revisao/SRI1/ordem.py <pasta do pacote>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
L = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = {e['temporada']: e for e in L('edicoes.csv')}
fases = defaultdict(list)
for f in L('fases.csv'): fases[f['temporada']].append(f)
jogos = defaultdict(list)
for j in L('partidas.csv'): jogos[j['temporada']].append(j)
cf = defaultdict(list)
for r in L('classificacao_final.csv'): cf[r['temporada']].append(r)
for t, fs in fases.items():
    if len(fs) < 2: continue
    ordem = {f['fase']: int(f['ordem']) for f in fs}
    pv = int(eds[t].get('pontos_vitoria') or 3)
    st = defaultdict(lambda: [0, 0, 0, 0, -1, set()])  # pts, jogos, gp, gc, fase max, grupos
    for j in jogos[t]:
        if j['gols_mandante'] == '' or j['resultado_especial'] in ('anulado',): continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        o = ordem.get(j['fase'], 0)
        for c, gp, gc in ((j['mandante'], a, b), (j['visitante'], b, a)):
            s = st[c]; s[1] += 1; s[2] += gp; s[3] += gc
            s[0] += pv if gp > gc else (1 if gp == gc else 0)
            s[4] = max(s[4], o)
            if j['grupo']: s[5].add((j['fase'], j['grupo']))
    tab = sorted(cf[t], key=lambda r: int(r['posicao']))
    porfase = defaultdict(list)
    for r in tab:
        if r['clube'] in st and r['situacao'] not in ('campeao', 'vice'): porfase[st[r['clube']][4]].append(r)
    for fo, rs in porfase.items():
        if len(rs) < 2: continue
        tam = {len({c for c in st if st[c][5] & st[r['clube']][5]}) for r in rs}
        porjogo = len({st[r['clube']][1] for r in rs}) > 1
        def chave(r):
            s = st[r['clube']]
            return (-(s[0] / s[1]) if porjogo else -s[0], -(s[2] - s[3]), -s[2])
        calc = [r['clube'] for r in sorted(rs, key=chave)]
        pac = [r['clube'] for r in rs]
        if calc != pac:
            dif = [(r['posicao'], r['clube'], st[r['clube']][0], st[r['clube']][1]) for r in rs]
            print(f"{t} fase {fo} ({'por jogo' if porjogo else 'pontos'}): pacote {[(d[0], d[1], f'{d[2]}p/{d[3]}j') for d in dif]}")
            print(f"      campanha toda: {calc}")
