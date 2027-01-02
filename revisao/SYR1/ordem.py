"""Revisão AS24 (02/01/2027): ordem dos eliminados na mesma fase (D-263, D-295, D-268) no PACOTE (extraído do commit):
para cada edição com mais de uma fase, os clubes cuja última fase é a mesma, com a posição do pacote, os pontos da última
fase e os da campanha toda (pelos jogos do pacote; sem bônus nem ajuste). Marca quando a ordem do pacote segue os pontos
da fase e não os da campanha (D-295: sem isento vale a campanha toda). Uso (raiz): python -I revisao/SYR1/ordem.py <pasta>"""
import csv, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = {e['temporada']: e for e in ler('edicoes.csv')}
fases = collections.defaultdict(dict)
for f in ler('fases.csv'): fases[f['temporada']][f['fase']] = (int(f['ordem']), f['tipo'])
js = collections.defaultdict(list)
for j in ler('partidas.csv'): js[j['temporada']].append(j)
cf = collections.defaultdict(list)
for r in ler('classificacao_final.csv'): cf[r['temporada']].append(r)
for t, e in eds.items():
    if len(fases[t]) < 2 or not js[t]: continue
    pv = int(e['pontos_vitoria'] or 2)
    pts = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    ult = {}
    for j in js[t]:
        o, tipo = fases[t].get(j['fase'], (0, ''))
        for c in (j['mandante'], j['visitante']):
            ult[c] = max(ult.get(c, (0, '')), (o, j['fase']))
        if j['gols_mandante'] == '' or tipo == 'mata_mata': continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, x, y in ((j['mandante'], a, b), (j['visitante'], b, a)):
            p = pts[c][j['fase']]; p[1] += 1; p[0] += pv if x > y else 1 if x == y else 0
    por = collections.defaultdict(list)
    for r in sorted(cf[t], key=lambda r: int(r['posicao'])):
        if r['clube'] in ult: por[ult[r['clube']]].append(r)
    for (o, fase), rs in sorted(por.items()):
        if len(rs) < 2 or o == 1: continue
        lin = []
        for r in rs:
            fp = pts[r['clube']][fase]; tot = [sum(x[0] for x in pts[r['clube']].values()), sum(x[1] for x in pts[r['clube']].values())]
            lin.append((int(r['posicao']), r['clube'], fp, tot))
        camp = sorted(lin, key=lambda x: -x[3][0] / max(x[3][1], 1))
        if [x[1] for x in camp] != [x[1] for x in lin]:
            print(f"{t} | {fase}: pacote " + '; '.join(f"{p}º {c} fase {f[0]}/{f[1]} camp {tt[0]}/{tt[1]}" for p, c, f, tt in lin))
