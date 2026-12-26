"""rus-1: placares, datas e mando do pacote x calendário do transfermarkt (gesamtspielplan RU1), uma temporada por
"época". Uso: python -I revisao/RUS1/comparar_tm.py [saida_detalhes]"""
import csv, os, sys, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tm import ler
sys.stdout.reconfigure(encoding='utf-8')
# saison_id do transfermarkt -> temporada do pacote
TEMPS = {1991: '1992', 1994: '1995', 1997: '1998', 2002: '2003', 2007: '2008', 2008: '2009', 2009: '2010', 2010: '2011/12', 2014: '2014/15',
         2018: '2018/19', 2021: '2021/22', 2024: '2024/25'}
pac = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/rus-1/pacote/partidas.csv', encoding='utf-8')):
    pac[r['temporada']].append(r)
det = open(sys.argv[1], 'w', encoding='utf-8') if len(sys.argv) > 1 else None
tot = collections.Counter()
for sid, temp in TEMPS.items():
    tm = [j for j in ler(f'data/cache/revisao/RUS1/tm_RU1_{sid}.html') if j['gm'] is not None]
    ps = pac[temp]
    # aprende nome tm -> clube pelo par (data, placar)
    votos = collections.defaultdict(collections.Counter)
    idx = collections.defaultdict(list)
    for r in ps:
        idx[(r['data'], r['gols_mandante'], r['gols_visitante'])].append(r)
    for j in tm:
        c = idx.get((j['data'], str(j['gm']), str(j['gv'])), [])
        if len(c) == 1:
            votos[j['m']][c[0]['mandante']] += 1
            votos[j['v']][c[0]['visitante']] += 1
    nome = {n: v.most_common(1)[0][0] for n, v in votos.items()}
    cnt = collections.Counter()
    for j in tm:
        m, v = nome.get(j['m']), nome.get(j['v'])
        if not m or not v:
            cnt['sem_nome'] += 1
            continue
        cand = [r for r in ps if r['mandante'] == m and r['visitante'] == v]
        inv = [r for r in ps if r['mandante'] == v and r['visitante'] == m]
        dist = lambda r: abs((datetime.date.fromisoformat(r['data']) - datetime.date.fromisoformat(j['data'])).days)
        if not cand:
            if inv and min(dist(r) for r in inv) <= 3:
                cnt['mando_trocado'] += 1
                ri = min(inv, key=dist)
                if det: print(f"{temp} MANDO tm {j['data']} {j['m']} {j['gm']}-{j['gv']} {j['v']} | pac {ri['data']} {ri['mandante']} {ri['gols_mandante']}-{ri['gols_visitante']} {ri['visitante']}", file=det)
            else:
                cnt['sem_par'] += 1
            continue
        r = min(cand, key=dist)
        cnt['casados'] += 1
        if (r['gols_mandante'], r['gols_visitante']) == (str(j['gm']), str(j['gv'])):
            cnt['placar_ok'] += 1
        else:
            cnt['placar_dif'] += 1
            if det: print(f"{temp} PLACAR {r['data']} {m} x {v}: tm {j['gm']}-{j['gv']} ({j['data']}) pac {r['gols_mandante']}-{r['gols_visitante']} {r['resultado_especial']} {r['observacao'][:100]}", file=det)
        d = dist(r)
        cnt['data_ok' if d == 0 else ('data_1dia' if d == 1 else 'data_dif')] += 1
        if d > 1 and det:
            print(f"{temp} DATA {m} x {v} {r['gols_mandante']}-{r['gols_visitante']}: tm {j['data']} pac {r['data']} {r['observacao'][:80]}", file=det)
    print(temp, f'tm {len(tm)} pacote {len(ps)}', dict(cnt))
    tot.update(cnt)
print('TOTAL', dict(tot))
