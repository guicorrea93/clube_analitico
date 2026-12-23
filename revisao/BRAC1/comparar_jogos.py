"""Revisão BRPI1/BRAC1 (23/12/2026): jogos do pacote x uma fonte independente (Bola n@ Área: revisao/<P>/bola_jogos.json, ou o
Futebol Nacional: revisao/<P>/fn_jogos.json, mesmo formato). Casa por par de clubes (nome normalizado) e data (até 3 dias;
sem data, pelo placar); conta placares e datas iguais e lista as diferenças. Só leitura.
Uso (raiz): python -I revisao/BRAC1/comparar_jogos.py <slug> <arquivo json> [anos separados por vírgula]"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
slug, arq = sys.argv[1], sys.argv[2]
so = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
ALIAS = {'parnahyba': 'parnaiba', 'parnahiba': 'parnaiba', 'cori sabba': 'corisabba', 'quatro de julho': '4 de julho',
         'senador guiomard': 'adesg', 's guiomard': 'adesg', 'atletico acreano': 'atletico', 'galvez ec': 'galvez',
         'sc humaita': 'humaita', 'sao francisco fc': 'sao francisco', 'vasco': 'vasco da gama', 'placido': 'placido de castro',
         'oeiras ac': 'oeiras', 'teresina ec': 'teresina', 'paissandu': 'paysandu', 'juventus ac': 'juventus', 'ac juventus': 'juventus',
         'independencia fc': 'independencia', 'nauas fc': 'nauas', 'andira ec': 'andira', 'alto acre fc': 'alto acre'}


def k(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = re.sub(r'-(pi|ac)$', '', s.strip())
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(r'\b(ec|sc|fc|e c|s e|se|aa|ad)\b', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^atletico (clube )?juventus$', 'juventus', s)
    return ALIAS.get(s, s)


def dt(s):
    if not s:
        return None
    m = re.fullmatch(r'(\d\d)/(\d\d)/(\d{4})', s)
    try:
        return date(int(m[3]), int(m[2]), int(m[1])) if m else date.fromisoformat(s)
    except ValueError:   # "0000-..." do ogol (data desconhecida)
        return None


pac = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
fonte = json.load(open(arq, encoding='utf-8'))
tot = dict(n=0, casou=0, placar=0, data=0, sem_data=0)
dif = []
for ano, d in sorted(fonte.items()):
    if so and ano not in so:
        continue
    usados = set()
    pj = pac.get(ano, [])
    for f in d['jogos']:
        if not re.fullmatch(r'\d+-\d+|\d+x\d+', f['placar'] or ''):
            continue
        tot['n'] += 1
        gm, gv = map(int, re.split('[-x]', f['placar']))
        a, b = k(f['mandante']), k(f['visitante'])
        fd = dt(f['data'])
        cand = []
        for i, j in enumerate(pj):
            if i in usados:
                continue
            m, v = k(j['mandante']), k(j['visitante'])
            if {m, v} != {a, b}:
                continue
            jd = dt(j['data'])
            dist = abs((jd - fd).days) if jd and fd else 99
            ok_pl = j['gols_mandante'] != '' and ((m == a and (int(j['gols_mandante']), int(j['gols_visitante'])) == (gm, gv)) or
                                                  (m == b and (int(j['gols_visitante']), int(j['gols_mandante'])) == (gm, gv)))
            cand.append((dist if dist <= 3 else 50 + (0 if ok_pl else 100), i, j, ok_pl, dist))
        if not cand:
            dif.append(f"{ano}\tFALTA no pacote\t{f['data']} {f['mandante']} {f['placar']} {f['visitante']} ({f.get('fase', '')})")
            continue
        cand.sort(key=lambda x: x[0])
        sc, i, j, ok_pl, dist = cand[0]
        if sc >= 150:
            dif.append(f"{ano}\tFALTA no pacote (par sem jogo casável)\t{f['data']} {f['mandante']} {f['placar']} {f['visitante']}")
            continue
        usados.add(i)
        tot['casou'] += 1
        tot['placar'] += ok_pl
        if not j['data']:
            tot['sem_data'] += 1
        tot['data'] += dist == 0
        if not ok_pl:
            dif.append(f"{ano}\tPLACAR\tfonte {f['data']} {f['mandante']} {f['placar']} {f['visitante']} | pacote {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} {j['resultado_especial']} ({j['fase']}, {j['fonte']})")
        elif dist != 0:
            dif.append(f"{ano}\tDATA\tfonte {f['data']} {f['mandante']} {f['placar']} {f['visitante']} | pacote {j['data'] or 'sem data'} ({j['fase']}, {j['fonte']})")
    if so is None or ano in so:
        sobra = [j for i, j in enumerate(pj) if i not in usados]
        if d['jogos'] and len(sobra) and len(sobra) <= 12:
            for j in sobra:
                dif.append(f"{ano}\tSÓ NO PACOTE\t{j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} ({j['fase']}, {j['fonte']})")
        elif sobra:
            dif.append(f"{ano}\tSÓ NO PACOTE\t{len(sobra)} jogos (fonte com {len(d['jogos'])})")
for x in dif:
    print(x)
print('#', tot)
