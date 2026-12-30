"""Revisão IDN1 (30/12/2026): placares e datas do pacote x arsipsepakbolaindonesia.com (páginas das temporadas, com data,
estádio, árbitro, autores e cartões vermelhos; data/cache/revisao/IDN1/arsip_<ano>.html). Cada bloco "dd Mês aaaa - Estádio"
traz um jogo; o jogo do pacote é achado pelos nomes (palavras do nome do clube no texto do bloco, antes de "Pencetak").
Uso: python -I revisao/IDN1/comparar_arsip.py <pasta do pacote> <arquivo>:<temporada> [...]"""
import csv, html, re, sys, datetime as dt, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
MES = {'januari': 1, 'februari': 2, 'pebruari': 2, 'maret': 3, 'april': 4, 'mei': 5, 'juni': 6, 'juli': 7, 'agustus': 8, 'september': 9,
       'oktober': 10, 'november': 11, 'nopember': 11, 'desember': 12}
APELIDO = {'Bontang': 'pupuk kaltim pkt bontang', 'Deltras': 'delta deltras gelora dewata', 'Gresik United': 'petrokimia gresik',
           'Mitra Kukar': 'mitra niac', 'Mataram Putra': 'indocement mataram perkesa', 'Pelita Jaya': 'pelita', 'Bandung Raya': 'bandung raya mastrans',
           'PSM Makassar': 'psm makassar ujung pandang', 'Putra Samarinda': 'putra samarinda', 'Persijatim': 'persijatim',
           'Barito Putera': 'barito', 'Assyabaab': 'assyabaab sgs'}
def norm(s): return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')): pac[j['temporada']].append(j)
def palavras(c):
    w = set(norm(c).split()) | set(APELIDO.get(c, '').split())
    return {x for x in w if len(x) >= 3 and x not in ('united', 'jaya', 'putra', 'raya', 'kota')} or set(norm(c).split())
def blocos(f):
    t = open(f, encoding='utf-8', errors='replace').read()
    x = re.sub(r'<[^>]+>', ' ', t); x = html.unescape(x).replace('\xa0', ' '); x = re.sub(r'\s+', ' ', x)
    ms = list(re.finditer(r'(\d{1,2}) (\w+) (\d{4}) - ', x))
    for a, b in zip(ms, ms[1:] + [None]):
        if a.group(2).lower() not in MES: continue
        d = dt.date(int(a.group(3)), MES[a.group(2).lower()], int(a.group(1))).isoformat()
        corpo = x[a.end(): b.start() if b else a.end() + 600]
        corpo = re.split(r'Pencetak|Kartu|Catatan|Klasemen|Putaran', corpo)[0]
        m = re.search(r' (\d{1,2}) ?- ?(\d{1,2}) ', corpo)
        if not m: continue
        yield d, norm(corpo[:m.start()]), norm(corpo[m.end():]), (int(m.group(1)), int(m.group(2))), corpo.strip()[:120]
for arg in sys.argv[2:]:
    f, temp = arg.split(':')
    J = pac[temp]
    n = ig = dd = pl = falta = 0; difs = []; vistos = set()
    for d, antes, depois, s, cru in blocos(f'data/cache/revisao/IDN1/{f}'):
        if (d, cru) in vistos: continue
        vistos.add((d, cru))
        def tem(c, txt): return any(re.search(r'\b' + re.escape(w) + r'\b', txt) for w in palavras(c))
        def dias(x): return abs((dt.date.fromisoformat(x['data']) - dt.date.fromisoformat(d)).days) if x['data'] else 99
        cand = [j for j in J if tem(j['mandante'], antes[-70:]) and tem(j['visitante'], depois[:60])]
        bom = [j for j in cand if dias(j) <= 3 and (int(j['gols_mandante']), int(j['gols_visitante'])) == s]
        if bom:
            j = min(bom, key=dias); n += 1
            if j['data'] == d: ig += 1
            else: dd += 1; difs.append(f'DATA {j["id"]} {j["mandante"]} {s[0]}-{s[1]} {j["visitante"]}: pacote {j["data"]} arsip {d}')
            continue
        perto = [j for j in cand if dias(j) <= 3]
        if perto and len(perto) == 1:
            j = perto[0]; n += 1; pl += 1
            difs.append(f'PLACAR {j["id"]} {j["data"]} {j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]} {j["resultado_especial"]} | arsip {d} {s[0]}-{s[1]} ({cru[:100]})')
            continue
        falta += 1; difs.append(f'SEM PAR {d} {s} {cru[:110]} | candidatos {[(j["data"], j["mandante"], j["visitante"]) for j in cand][:3]}')
    print(f'{temp} ({f}): blocos {n + falta}; casados {n}: iguais em data e placar {ig}, data diferente {dd}, placar diferente {pl}; sem par {falta}')
    for x in difs: print('   ', x)
