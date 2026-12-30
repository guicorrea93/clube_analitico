"""Revisão BHR1 (cópia de revisao/TKM1/comparar_sw.py) (30/12/2026): jogos do Soccerway (página de resultados, feed "results" embutido, cache
data/cache/revisao/<PREF>/sw_<rótulo>.html) contra o pacote (pasta dada, extraída do commit). Os nomes do Soccerway são
casados com os do pacote por votação (jogos com o mesmo placar a até 1 dia). Fuso: TZ dado (Asia/Ashgabat ou
Asia/Bahrain). Uso (raiz): python -I revisao/TKM1/comparar_sw.py <PREF> <pasta do pacote> <fuso> <rótulo=temporada ...>
ex.: python -I revisao/TKM1/comparar_sw.py TKM1 <pac> Asia/Ashgabat 2015=2015"""
import csv, datetime as dt, os, re, sys
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo
sys.stdout.reconfigure(encoding='utf-8')
PREF, P, TZ = sys.argv[1], sys.argv[2].rstrip('/') + '/', ZoneInfo(sys.argv[3])
pares = [a.split('=') for a in sys.argv[4:]]
partidas = defaultdict(list)
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    partidas[r['temporada']].append(r)


def feed(rot):
    t = open(f'data/cache/revisao/{PREF}/sw_{rot}.html', encoding='utf-8', errors='replace').read()
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        return [], Counter()
    out, fase, fases = [], '', Counter()
    for parte in re.split(r"~(?=ZA÷|AA÷)", m.group(1)):
        if parte.startswith('ZA÷'):
            fase = parte[3:].split('¬', 1)[0].strip()
            continue
        if not parte.startswith('AA÷'):
            continue
        c = dict(x.split('÷', 1) for x in parte.split('¬') if '÷' in x)
        fases[fase] += 1
        if not c.get('AG', '').isdigit() or not c.get('AH', '').isdigit():
            continue
        q = dt.datetime.fromtimestamp(int(c['AD']), dt.timezone.utc).astimezone(TZ)
        out.append(dict(data=q.date(), hora=q.strftime('%H:%M'), m=c['AE'], v=c['AF'], gm=int(c['AG']), gv=int(c['AH']),
                        fase=fase, rod=c.get('ER', '')))
    return out, fases


def d(s):
    return dt.date.fromisoformat(s) if s else None


TOT = Counter()
GLOBAL = defaultdict(Counter)
for rot, temp in pares:
    for s in feed(rot)[0]:
        for j in partidas[temp]:
            dj = d(j['data'])
            if j['gols_mandante'] != '' and dj and abs((dj - s['data']).days) <= 1 and (int(j['gols_mandante']), int(j['gols_visitante'])) == (s['gm'], s['gv']):
                GLOBAL[s['m']][j['mandante']] += 1
                GLOBAL[s['v']][j['visitante']] += 1
GMAPA = {n: c.most_common(1)[0][0] for n, c in GLOBAL.items()}
for rot, temp in pares:
    sw, fases = feed(rot)
    pk = [j for j in partidas[temp] if j['gols_mandante'] != '']
    votos = defaultdict(Counter)
    for s in sw:
        for j in pk:
            dj = d(j['data'])
            if dj and abs((dj - s['data']).days) <= 1 and (int(j['gols_mandante']), int(j['gols_visitante'])) == (s['gm'], s['gv']):
                votos[s['m']][j['mandante']] += 1
                votos[s['v']][j['visitante']] += 1
    mapa = dict(GMAPA)
    mapa.update({n: c.most_common(1)[0][0] for n, c in votos.items()})
    usados = set()
    res = Counter()
    linhas = []
    for s in sw:
        a, b = mapa.get(s['m']), mapa.get(s['v'])
        if not a or not b:
            res['nome sem par'] += 1
            linhas.append(f"  nome sem par: {s['data']} {s['m']} {s['gm']}-{s['gv']} {s['v']} [{s['fase']}]")
            continue
        cand = [j for j in partidas[temp] if id(j) not in usados and {j['mandante'], j['visitante']} == {a, b}]
        if not cand:
            res['sem jogo no pacote'] += 1
            linhas.append(f"  sem jogo no pacote: {s['data']} {a} {s['gm']}-{s['gv']} {b} [{s['fase']} {s['rod']}]")
            continue
        def dist(j):
            dj = d(j['data'])
            if dj:
                return (abs((dj - s['data']).days), 0 if j['mandante'] == a else 1)
            return (999, 0 if j['mandante'] == a else 1)
        cand.sort(key=dist)
        j = cand[0]
        usados.add(id(j))
        inv = j['mandante'] != a
        gm, gv = (s['gv'], s['gm']) if inv else (s['gm'], s['gv'])
        if inv:
            iguais = j['gols_mandante'] != '' and (int(j['gols_mandante']), int(j['gols_visitante'])) == (gm, gv)
            res['mando invertido' + (' (placar igual)' if iguais else ' e placar diferente')] += 1
            linhas.append(f"  mando: sw {s['data']} {a} {s['gm']}-{s['gv']} {b} | pacote {j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}")
            continue
        placar_ok = j['gols_mandante'] != '' and (int(j['gols_mandante']), int(j['gols_visitante'])) == (s['gm'], s['gv'])
        dj = d(j['data'])
        data_ok = dj == s['data']
        if placar_ok and data_ok:
            res['igual'] += 1
        elif placar_ok:
            res['data diferente' if dj else 'pacote sem data'] += 1
            if dj:
                linhas.append(f"  data: {j['id']} pacote {j['data']} sw {s['data']} {a} {s['gm']}-{s['gv']} {b}")
        else:
            res['placar diferente'] += 1
            linhas.append(f"  placar: {j['id']} {j['data']} {a} pacote {j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']} | sw {s['data']} {s['gm']}-{s['gv']} {b}")
    TOT.update(res)
    print(temp, 'sw', len(sw), 'pacote', len(partidas[temp]), dict(res), dict(fases))
    for l in linhas:
        print(l)
print('TOTAL', dict(TOT))
