"""Revisão AS24 (02/01/2027): amostra de placares e datas do PACOTE (extraído do commit) contra o calendário do
transfermarkt ("gesamtspielplan"), fonte que a coleta não usou nessas temporadas. Baixa com 2 s entre pedidos para
data/cache/revisao/<P>/tm_<codigo>_<saison>.html (não baixa de novo). Nomes ligados por votos (mesma data +-1 e mesmo
placar). Só leitura do pacote.
Uso (raiz): python -I revisao/<P>/tm_amostra.py <P> <pasta do pacote> <url com {}> <saison>=<temporada> [...]"""
import collections, csv, datetime, html, re, sys, time, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
P, PAC, URL = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
PARES = [a.split('=') for a in sys.argv[4:]]
CACHE = Path(f'data/cache/revisao/{P}'); CACHE.mkdir(parents=True, exist_ok=True)
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'


def baixar(saison):
    cod = re.search(r'wettbewerb/([^/]+)/', URL).group(1)
    f = CACHE / f'tm_{cod}_{saison}.html'
    if not f.exists():
        for tent in range(3):
            try:
                req = urllib.request.Request(URL.format(saison), headers={'User-Agent': UA})
                f.write_bytes(urllib.request.urlopen(req, timeout=60).read()); break
            except Exception as e:
                print('erro', saison, e, file=sys.stderr); time.sleep(45)
        time.sleep(2)
    return f


def ler(caminho):
    s = caminho.read_text(encoding='utf-8', errors='replace'); out = []
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        data = None
        for tr in re.findall(r'<tr>(.*?)</tr>', bloco, re.S):
            md = re.search(r'datum/(\d{4}-\d{2}-\d{2})', tr)
            if md: data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            if casa and fora and res:
                mm = re.match(r'(\d+):(\d+)', res.group(1).strip())
                out.append({'data': data, 'm': html.unescape(casa[0]), 'v': html.unescape(fora[0]),
                            'gm': int(mm.group(1)) if mm else None, 'gv': int(mm.group(2)) if mm else None, 'txt': res.group(1).strip()})
    return out


def dd(a, b):
    return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days) if a and b else 999


pac = collections.defaultdict(list)
for j in csv.DictReader(open(PAC / 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
tot = collections.Counter()
for saison, temp in PARES:
    tm = ler(baixar(saison)); pk = pac[temp]
    votos = collections.defaultdict(collections.Counter)
    for t in tm:
        for j in pk:
            if t['gm'] is not None and j['gols_mandante'] != '' and dd(t['data'], j['data']) <= 1 and (t['gm'], t['gv']) == (int(j['gols_mandante']), int(j['gols_visitante'])):
                votos[t['m']][j['mandante']] += 1; votos[t['v']][j['visitante']] += 1
    nome = {k: c.most_common(1)[0][0] for k, c in votos.items()}
    c = collections.Counter(); dif = []
    for t in tm:
        m, v = nome.get(t['m']), nome.get(t['v'])
        if not m or not v:
            c['sem nome'] += 1; dif.append(f"  sem nome: {t}"); continue
        cand = [(dd(t['data'], j['data']), 0, j) for j in pk if (j['mandante'], j['visitante']) == (m, v)]
        cand += [(dd(t['data'], j['data']), 1, j) for j in pk if (j['mandante'], j['visitante']) == (v, m)]
        if not cand:
            c['faltou no pacote'] += 1; dif.append(f"  falta no pacote: {t['data']} {m} {t['txt']} {v}"); continue
        _, inv, j = min(cand, key=lambda x: (x[0], x[1])); inv = bool(inv)
        c['casados'] += 1
        gp = (j['gols_mandante'], j['gols_visitante']) if not inv else (j['gols_visitante'], j['gols_mandante'])
        if t['gm'] is None or gp != (str(t['gm']), str(t['gv'])):
            c['placar diferente'] += 1; dif.append(f"  placar: {j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']} {j['visitante']} | TM {t['data']} {t['m']} {t['txt']} {t['v']}")
        else:
            c['placar igual'] += 1
        d = dd(t['data'], j['data'])
        if d == 0: c['data igual'] += 1
        elif d == 1: c['data +-1'] += 1
        else:
            c['data diferente'] += 1; dif.append(f"  data: {j['id']} {j['data']} {j['mandante']} x {j['visitante']} | TM {t['data']}")
        if inv:
            c['mando invertido'] += 1; dif.append(f"  mando: {j['id']} {j['data']} {j['mandante']} x {j['visitante']} | TM {t['m']} x {t['v']}")
    print(f"{temp} (TM {saison}): TM {len(tm)} jogos, pacote {len(pk)}: {dict(c)}")
    for x in dif[:40]: print(x)
    tot.update(c)
print('TOTAL', dict(tot))
