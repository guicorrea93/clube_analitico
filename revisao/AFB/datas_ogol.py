"""Data do pacote x data do ogol guardado pela coleta (jogos com os dois). Só leitura."""
import csv, json, glob, sys, collections, datetime
sys.stdout.reconfigure(encoding='utf-8')
for slug in ['rsa-1', 'nga-1', 'gha-1', 'cmr-1']:
    og = {}
    for f in glob.glob(f'data/coleta/{slug}/ogol/*.json'):
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        if isinstance(d, list):
            for j in d:
                if isinstance(j, dict) and j.get('id'): og[str(j['id'])] = j
    n = 0; dif = collections.Counter(); ex = collections.defaultdict(list)
    for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
        ids = [x.split(':')[1] for x in j['fonte_id'].split() if x.startswith('ogol:')]
        if not ids or ids[0] not in og or not j['data'] or not og[ids[0]].get('data'): continue
        n += 1
        try: a = datetime.date.fromisoformat(j['data']); b = datetime.date.fromisoformat(og[ids[0]]['data'])
        except ValueError: continue
        d = (b - a).days
        if d == 0: continue
        cat = '+1' if d == 1 else ('-1' if d == -1 else 'outra')
        dif[(j['temporada'], cat)] += 1
        if cat == 'outra': ex[j['temporada']].append(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}: pacote {j['data']}, ogol {og[ids[0]]['data']}")
    tot = collections.Counter()
    for (t, c), v in dif.items(): tot[c] += v
    print(f'== {slug}: {n} jogos com data nos dois; diferentes: {dict(tot)}')
    por = collections.Counter({t: v for (t, c), v in dif.items() if c == 'outra'})
    print('   outra (por temporada):', dict(sorted(por.items())))
    for t in sorted(ex):
        for e in ex[t][:4]: print('   ', t, e)
