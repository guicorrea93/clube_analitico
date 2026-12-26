"""Revisão GEO1 (cópia de revisao/KAZ1): jogos do pacote x gesamtspielplan do transfermarkt (fonte que a coleta não usou).
Casa os nomes do TM às chaves do pacote por temporada (pelo par de jogos com o mesmo placar) e compara placar, mando e
data. Uso (raiz): python -I revisao/KAZ1/comparar_tm.py kaz-1 [temporadas...]"""
import csv, sys
from collections import Counter, defaultdict
sys.path.insert(0, 'revisao/GEO1')
import tm
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
part = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    part[j['temporada']].append(j)
eds = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
alvo = sys.argv[2:] or eds
tot = Counter()
for t in alvo:
    arq = f"data/cache/revisao/{pref}/tm_gesamtspielplan_{t.replace('/', '-')}.html"
    try:
        tj = tm.ler(arq)
    except FileNotFoundError:
        continue
    pj = [j for j in part[t] if j['gols_mandante'] != '']
    if not tj:
        print(f'## {t}: TM sem jogos')
        continue
    # mapeamento de nomes pelo placar
    voto = defaultdict(Counter)
    for a in tj:
        if a['gm'] is None:
            continue
        for b in pj:
            if (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gm'], a['gv']) and (not a['data'] or not b['data'] or a['data'] == b['data']):
                voto[a['m']][b['mandante']] += 1
                voto[a['v']][b['visitante']] += 1
    mapa = {}
    usados = set()
    for n, c in sorted(voto.items(), key=lambda kv: -kv[1].most_common(1)[0][1]):
        for k, q in c.most_common():
            if k not in usados:
                mapa[n] = k
                usados.add(k)
                break
    # casamento pelo par ordenado (mandante, visitante) e, se houver mais de um, pela data/ordem
    idx = defaultdict(list)
    for b in pj:
        idx[(b['mandante'], b['visitante'])].append(b)
    idx_nao = defaultdict(list)
    for b in pj:
        idx_nao[frozenset((b['mandante'], b['visitante']))].append(b)
    usados_p = set()
    res = Counter()
    difs = []
    for a in tj:
        M, V = mapa.get(a['m']), mapa.get(a['v'])
        if a['gm'] is None:
            res['TM sem placar'] += 1
            continue
        if not M or not V:
            res['nome sem par'] += 1
            difs.append(f"  nome sem par: {a}")
            continue
        cands = [b for b in idx[(M, V)] if b['id'] not in usados_p]
        cand = None
        for b in cands:
            if b['data'] and a['data'] and b['data'] == a['data']:
                cand = b
                break
        if cand is None:
            for b in cands:
                if (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gm'], a['gv']):
                    cand = b
                    break
        if cand is None:
            # mesmo jogo visto do outro lado (mando invertido): o par existe no pacote com o placar ao contrário
            inv = [b for b in idx[(V, M)] if b['id'] not in usados_p and (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gv'], a['gm'])]
            if inv:
                res['mando invertido'] += 1
                difs.append(f"  mando: TM {a['data']} {M} {a['gm']}-{a['gv']} {V} | pacote {inv[0]['data'] or '(sem data)'} {inv[0]['mandante']} {inv[0]['gols_mandante']}-{inv[0]['gols_visitante']} {inv[0]['visitante']} ({inv[0]['fase']})")
                usados_p.add(inv[0]['id'])
                continue
        if cand is None and cands:
            cand = cands[0]
        if cand is None:
            # mando trocado?
            inv = [b for b in idx[(V, M)] if b['id'] not in usados_p and (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gv'], a['gm'])]
            if inv:
                res['mando trocado'] += 1
                difs.append(f"  mando: TM {a['data']} {M} {a['gm']}-{a['gv']} {V} | pacote {inv[0]['data']} {inv[0]['mandante']} {inv[0]['gols_mandante']}-{inv[0]['gols_visitante']} {inv[0]['visitante']} ({inv[0]['fase']})")
                usados_p.add(inv[0]['id'])
            else:
                res['sem par no pacote'] += 1
                difs.append(f"  só no TM: {a['data']} {M} {a['gm']}-{a['gv']} {V} ({a['rodada']})")
            continue
        usados_p.add(cand['id'])
        res['casados'] += 1
        pl = (int(cand['gols_mandante']), int(cand['gols_visitante']))
        if pl != (a['gm'], a['gv']):
            res['placar diferente'] += 1
            difs.append(f"  placar: {cand['data'] or '(sem data)'} {M} x {V}: pacote {pl[0]}-{pl[1]} ({cand['resultado_especial'] or cand['fonte']}) | TM {a['gm']}-{a['gv']} {a['res']} em {a['data']}")
        if a['data'] and cand['data']:
            res['com data nas duas'] += 1
            if a['data'] != cand['data']:
                from datetime import date
                d = abs((date.fromisoformat(a['data']) - date.fromisoformat(cand['data'])).days)
                res['data 1 dia' if d == 1 else 'data diferente'] += 1
                if d > 1:
                    difs.append(f"  data: {M} x {V} {pl[0]}-{pl[1]}: pacote {cand['data']} | TM {a['data']} ({d} dias)")
        elif a['data'] and not cand['data']:
            res['data só no TM'] += 1
    sobra = [b for b in pj if b['id'] not in usados_p]
    res['só no pacote'] = len(sobra)
    print(f"## {t}: TM {len(tj)} jogos, pacote {len(pj)} | " + ', '.join(f'{k} {v}' for k, v in res.items()))
    for d in difs[:40]:
        print(d)
    if len(difs) > 40:
        print(f'  ... e mais {len(difs) - 40}')
    if 0 < len(sobra) <= 12:
        for b in sobra:
            print(f"  só no pacote: {b['data']} {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} ({b['fase']})")
    tot.update(res)
print('TOTAL', dict(tot))
