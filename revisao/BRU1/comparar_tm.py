"""Revisão BRU1 (02/01/2027; cópia de revisao/CAM1/comparar_tm.py; serve a BRU1, LAO1, MAC1, AFG1, NEP1): placares e datas do pacote x calendário do transfermarkt (gesamtspielplan KHM1,
data/cache/revisao/CAM1/tm_<saison>.html). Os nomes do TM viram os do pacote pelo voto dos jogos com mesma data e placar.
Uso: python -I revisao/BRU1/comparar_tm.py <pasta do pacote> <prefixo dos arquivos do TM> <saison_id>:<temporada> [...]"""
import csv, html, re, sys, datetime as dt
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
BASE = sys.argv.pop(2)  # ex.: data/cache/revisao/BRU1/tm_BSL1
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')): pac[j['temporada']].append(j)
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
for arg in sys.argv[2:]:
    sid, temp = arg.split(':')
    T = tm(f'{BASE}_{sid}.html')
    J = pac[temp]
    voto = Counter()
    for d, h, a, s in T:
        for j in J:
            if j['data'] == d and (int(j['gols_mandante'] or -1), int(j['gols_visitante'] or -1)) == s:
                voto[(h, j['mandante'])] += 1; voto[(a, j['visitante'])] += 1
    mp = {}
    for (x, y), n in voto.most_common():
        if x not in mp and y not in mp.values(): mp[x] = y
    idx = defaultdict(list)
    for j in J: idx[(j['mandante'], j['visitante'])].append(j)
    idx2 = {frozenset((j['mandante'], j['visitante'])): j for j in J}
    n = ig = dd = pl = mando = falta = 0
    difs = []
    for d, h, a, s in T:
        H, A = mp.get(h), mp.get(a)
        cand = idx.get((H, A), [])
        j = min(cand, key=lambda x: abs((dt.date.fromisoformat(x['data']) - dt.date.fromisoformat(d)).days) if x['data'] else 999) if cand else None
        if not j:
            jj = [x for x in J if {x['mandante'], x['visitante']} == {H, A} and x['data'] == d]
            if jj: mando += 1; difs.append(f'MANDO {d} TM {h} {s} {a} | pacote {jj[0]["mandante"]} {jj[0]["gols_mandante"]}-{jj[0]["gols_visitante"]} {jj[0]["visitante"]}'); continue
            falta += 1; difs.append(f'SEM PAR {d} {h} {s} {a} ({H},{A})'); continue
        n += 1
        ps = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
        okd = j['data'] == d; oks = ps == s
        if okd and oks: ig += 1
        if not okd: dd += 1; difs.append(f'DATA {j["id"]} {j["mandante"]} x {j["visitante"]}: pacote {j["data"]} TM {d}')
        if not oks: pl += 1; difs.append(f'PLACAR {j["id"]} {j["data"]} {j["mandante"]} x {j["visitante"]}: pacote {ps} {j["resultado_especial"]} TM {s}')
    print(f'{temp}: TM {len(T)} jogos, pacote {len(J)}; casados {n}: iguais {ig}, data diferente {dd}, placar diferente {pl}; mando trocado {mando}; sem par {falta}; nomes sem mapa {[x for x in {t[1] for t in T} | {t[2] for t in T} if x not in mp]}')
    for x in difs[:25]: print('   ', x)
