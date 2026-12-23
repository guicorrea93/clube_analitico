"""Ordem da classificação final pela D-02 (fase alcançada; dentro da mesma fase, a campanha toda: pontos, vitórias,
saldo, gols pró). Para cada edição com fases, agrupa os clubes pela última fase que jogaram (ordem do fases.csv) e
aponta onde a posição do pacote não segue a campanha toda dentro do grupo (padrão do RC5-014).
Uso: python -I revisao/BRDF1/ordem_d02.py <slug>"""
import csv, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = f'data/coleta/{slug}/pacote/'
fases = collections.defaultdict(dict)
for f in csv.DictReader(open(P + 'fases.csv', encoding='utf-8')):
    fases[f['temporada']][f['fase']] = (int(f['ordem']), f['tipo'])
jogos = collections.defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jogos[j['temporada']].append(j)
cf = collections.defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
for t, tab in cf.items():
    if not tab or 'RSSSF' in tab[0]['fonte'] and 'calculada' not in tab[0]['fonte']:
        continue
    ult = {}
    for j in jogos[t]:
        o = fases[t].get(j['fase'], (0, ''))[0]
        if 'Desempate' in j['fase'] or 'rebaixamento' in j['fase'].lower():
            continue
        for c in (j['mandante'], j['visitante']):
            ult[c] = max(ult.get(c, 0), o)
    grupos = collections.defaultdict(list)
    for r in tab:
        grupos[ult.get(r['clube'], 0)].append(r)
    for o, rs in grupos.items():
        if len(rs) < 2:
            continue
        rs = sorted(rs, key=lambda r: int(r['posicao']))
        if any(r['pontos'] == '' for r in rs):
            continue
        k = lambda r: (int(r['pontos']), int(r['vitorias']), int(r['gols_pro']) - int(r['gols_contra']), int(r['gols_pro']))
        certo = sorted(rs, key=k, reverse=True)
        if [r['clube'] for r in rs] != [r['clube'] for r in certo] and [k(r) for r in rs] != [k(r) for r in certo]:
            nome_f = [f for f, v in fases[t].items() if v[0] == o]
            print(t, 'fase', nome_f, '| pacote:', ', '.join('%s.%s %sp' % (r['posicao'], r['clube'], r['pontos']) for r in rs),
                  '| campanha:', ', '.join(r['clube'] for r in certo))
