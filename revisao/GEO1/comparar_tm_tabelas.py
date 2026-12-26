"""Revisão GEO1 (cópia de revisao/KAZ1): classificação final do pacote x tabela do transfermarkt (temporadas em que o TM tem a tabela da
edição inteira). Casa os nomes pelo número de jogos iguais (gesamtspielplan) e compara posição e números.
Uso (raiz): python -I revisao/KAZ1/comparar_tm_tabelas.py kaz-1"""
import csv, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/GEO1')
import tm, tm_tabela
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
cf = defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
part = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    part[j['temporada']].append(j)
fases = defaultdict(set)
for f in csv.DictReader(open(f'data/coleta/{slug}/pacote/fases.csv', encoding='utf-8')):
    fases[f['temporada']].add(f['fase'])
tot = Counter()
for t in sorted(cf, key=lambda x: (x[:4], len(x))):
    try:
        tab = tm_tabela.ler(f"data/cache/revisao/{pref}/tm_tabelle_{t.replace('/', '-')}.html")
        tj = tm.ler(f"data/cache/revisao/{pref}/tm_gesamtspielplan_{t.replace('/', '-')}.html")
    except FileNotFoundError:
        continue
    fin = sorted(cf[t], key=lambda r: int(r['posicao']))
    fin_j = [p for p in fin if int(p['jogos']) > 0]
    if not tab or len(tab) != len(fin_j):
        print(f'## {t}: TM {len(tab)} linhas, pacote {len(fin_j)} (fases {sorted(fases[t])}): não comparada')
        tot['não comparada'] += 1
        continue
    voto = defaultdict(Counter)
    for a in tj:
        for b in part[t]:
            if b['gols_mandante'] != '' and (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gm'], a['gv']):
                voto[a['m']][b['mandante']] += 1
                voto[a['v']][b['visitante']] += 1
    mapa = {n: c.most_common(1)[0][0] for n, c in voto.items()}
    dif = []
    for p, r in zip(fin_j, tab):
        ck = mapa.get(r['nome'], r['nome'])
        pn = (int(p['jogos']), int(p['vitorias']), int(p['empates']), int(p['derrotas']), int(p['gols_pro']), int(p['gols_contra']), int(p['pontos']))
        rn = (r['j'], r['v'], r['e'], r['d'], r['gp'], r['gc'], r['pts'])
        if ck != p['clube']:
            dif.append(f"  {p['posicao']}º pacote {p['clube']} {pn} | TM {r['nome']} ({ck}) {rn}")
        elif pn != rn:
            dif.append(f"  {p['posicao']}º {p['clube']}: pacote {pn} | TM {rn}")
    tot['iguais' if not dif else 'diferentes'] += 1
    print(f"## {t}: {len(fin_j)} clubes; {'IGUAL' if not dif else str(len(dif)) + ' linhas diferentes'}")
    for d in dif:
        print(d)
print('TOTAL', dict(tot))
