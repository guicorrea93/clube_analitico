"""Revisão BRU1 (02/01/2027; serve a BRU1, LAO1, MAC1, AFG1, NEP1): pacote x calendário do transfermarkt, casando pelo
PAR SEM ORDEM e pela data mais próxima (a comparar_tm.py casa pelo mando e erra nos pares em que a RSSSF põe o mesmo clube
na frente nos dois jogos). Diz: igual; MANDO (mesmo dia e placar, mando trocado); DATA; PLACAR. Nomes do TM -> pacote pelo
voto dos jogos com a mesma data e o mesmo placar (como a comparar_tm.py).
Uso: python -I revisao/BRU1/comparar_tm2.py <pasta do pacote> <prefixo dos arquivos do TM> <saison_id>:<temporada> [...]"""
import csv, sys, datetime as dt
from collections import Counter, defaultdict
import html, re
P = sys.argv[1].rstrip('/') + '/'
BASE = sys.argv[2]


def tm(f):
    t = open(f, encoding='utf-8', errors='replace').read()
    out, data = [], None
    for tr in re.findall(r'<tr>(.*?)</tr>', t, re.S):
        m = re.search(r'class="hide-for-small">\s*\w*\s*<a href="/aktuell/waspassiertheute/aktuell/new/datum/(\d{4}-\d{2}-\d{2})"', tr)
        if m: data = m.group(1)
        r = re.search(r'href="[^"]*spielbericht/\d+">([^<]*)</a>', tr)
        if not r: continue
        ts = re.findall(r'hauptlink[^"]*"><a title="([^"]*)"', tr)
        if len(ts) < 2: ts = re.findall(r'<a title="([^"]+)" href="/[^"]*/spielplan/verein', tr)[::2]
        res = r.group(1).strip()
        mm = re.match(r'(\d+):(\d+)', res)
        out.append((data, html.unescape(ts[0]), html.unescape(ts[-1]), (int(mm.group(1)), int(mm.group(2))) if mm else res))
    return out

sys.stdout.reconfigure(encoding='utf-8')
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
D = dt.date.fromisoformat
for arg in sys.argv[3:]:
    sid, temp = arg.split(':')
    T = tm(f'{BASE}_{sid}.html')
    J = pac[temp]
    voto = Counter()
    for d, h, a, s in T:
        for j in J:
            if j['data'] == d and j['gols_mandante'] != '' and (int(j['gols_mandante']), int(j['gols_visitante'])) == s:
                voto[(h, j['mandante'])] += 1; voto[(a, j['visitante'])] += 1
    mp = {}
    for (x, y), n in voto.most_common():
        if x not in mp and y not in mp.values():
            mp[x] = y
    usados = set()
    c = Counter(); difs = []
    for d, h, a, s in T:
        H, A = mp.get(h), mp.get(a)
        if not isinstance(s, tuple):
            c['TM sem placar'] += 1; continue
        cand = [j for j in J if {j['mandante'], j['visitante']} == {H, A} and j['id'] not in usados]
        if not cand:
            c['sem par'] += 1; difs.append(f'SEM PAR {d} {h} {s} {a}'); continue
        def dist(j):
            return abs((D(j['data']) - D(d)).days) if j['data'] else 999
        # prefere o jogo com o mesmo resultado (mesmo lado), depois a data
        def res(j):
            if j['gols_mandante'] == '':
                return None
            g = (int(j['gols_mandante']), int(j['gols_visitante']))
            return g if j['mandante'] == H else g[::-1]
        cand.sort(key=lambda j: (res(j) != s, dist(j)))
        j = cand[0]; usados.add(j['id'])
        r = res(j)
        mesmo_mando = j['mandante'] == H
        okd = j['data'] == d
        if r == s and okd and mesmo_mando:
            c['igual'] += 1; continue
        tag = []
        if r != s: tag.append('PLACAR'); c['placar'] += 1
        if not okd: tag.append('DATA'); c['data'] += 1
        if not mesmo_mando: tag.append('MANDO'); c['mando'] += 1
        difs.append(f"{'+'.join(tag)} {j['id']} pacote {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | TM {d} {h} {s[0]}-{s[1]} {a}")
    print(f'{temp}: TM {len(T)}, pacote {len(J)}: {dict(c)}')
    for x in difs:
        print('   ', x)
