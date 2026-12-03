"""Datas suspeitas: fora dos anos da temporada ou a mais de 120 dias da mediana da própria rodada. Só leitura."""
import csv, sys, collections, datetime, statistics
sys.stdout.reconfigure(encoding='utf-8')
for slug in ['rsa-1', 'nga-1', 'gha-1', 'cmr-1']:
    ed = {e['temporada']: e for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))}
    por = collections.defaultdict(list)
    for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
        if not j['data']: continue
        try: d = datetime.date.fromisoformat(j['data'])
        except ValueError: print(slug, j['temporada'], 'data inválida', j['data'], j['mandante'], j['visitante']); continue
        e = ed[j['temporada']]
        if not (int(e['ano_inicio']) <= d.year <= int(e['ano_fim'] or e['ano_inicio'])):
            print(slug, j['temporada'], 'fora dos anos', j['data'], j['fase'], j['rodada'], j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'])
        por[(j['temporada'], j['fase'], j['grupo'], j['rodada'])].append((d, j))
    cont = collections.Counter()
    for k, v in por.items():
        if not k[3] or len(v) < 3: continue
        med = sorted(x[0] for x in v)[len(v) // 2]
        for d, j in v:
            if abs((d - med).days) > 120:
                cont[k[0]] += 1
    print(slug, 'jogos a mais de 120 dias da mediana da rodada:', dict(cont))
