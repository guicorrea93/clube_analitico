"""Jogos do pacote sem data e quantos o ogol (json da coleta) preencheria (mesmos clubes, mesmo mando, mesmo placar, jogo único).
python -I revisao/OCE/datas_faltando.py"""
import csv, json, glob, os
from collections import defaultdict, Counter
def norm(s): return ''.join(ch for ch in s.lower() if ch.isalnum())
for slug in ['nzl-1','tah-1','ncl-1','fij-1','png-1','sol-1','van-1','cok-1','sam-1']:
    mapa = {}
    for c in csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')):
        mapa[norm(c['clube'])] = c['clube']
        for nf in (c['nomes_fonte'] or '').split('|'):
            p = nf.split(':')
            if len(p) >= 2 and p[0] == 'ogol': mapa[norm(p[1])] = c['clube']
    og = defaultdict(list)
    temporadas = {e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))}
    for arq in glob.glob(f'data/coleta/{slug}/ogol/*.json'):
        b = os.path.basename(arq)[:-5]; t = b.replace('-', '/') if b.replace('-', '/') in temporadas else b
        try: js = json.load(open(arq, encoding='utf-8'))
        except Exception: continue
        for x in js if isinstance(js, list) else []:
            m, v = mapa.get(norm(x['mandante'])), mapa.get(norm(x['visitante']))
            if m and v and x.get('gols_mandante') is not None and x.get('data'):
                og[(t, m, v, str(x['gols_mandante']), str(x['gols_visitante']))].append(x['data'])
    sem = Counter(); pode = Counter(); tot = Counter()
    for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
        tot[p['temporada']] += 1
        if p['data']: continue
        sem[p['temporada']] += 1
        if len(og.get((p['temporada'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante']), [])) == 1:
            pode[p['temporada']] += 1
    print(f"{slug}: jogos sem data {sum(sem.values())} de {sum(tot.values())}; o ogol preencheria {sum(pode.values())} -> " + ', '.join(f"{t}:{n}" for t, n in sorted(pode.items())))
    print('    sem data por edição:', ', '.join(f"{t}:{n}/{tot[t]}" for t, n in sorted(sem.items())))
