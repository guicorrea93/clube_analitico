"""Revisão ZAM1: jogos do pacote zam-1 que estão sob um cabeçalho de rodada SEM data na página da RSSSF ("Week 16",
"Week 28") e sem linha de data própria, mas que têm data no pacote (herdaram a data da rodada anterior; mesmo defeito do
RC5-083/TAN1-001/LBY1-017). O jogo é achado na página perto da linha do fonte_id (que pode estar deslocada) pelas
4 primeiras letras do mandante e do visitante. Só leitura.
Uso (raiz): python -I revisao/ZAM1/datas_herdadas.py > revisao/ZAM1/datas_herdadas.txt"""
import csv, html, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/zam-1/pacote/partidas.csv'
pac = defaultdict(list)
for r in csv.DictReader(open(P, encoding='utf-8')):
    if r['fonte_id'].startswith('rsssf:'):
        _, pg, ln = r['fonte_id'].split(':')
        pac[pg].append((int(ln), r))


def ab(n):
    return n.split()[0][:4].lower()


out = defaultdict(list)
for pg in sorted(pac):
    raw = open(f'data/coleta/zam-1/rsssf/{pg}.html', 'rb').read()
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('latin-1')
    ls = html.unescape(re.sub(r'<[^>]+>', '', t)).split('\n')
    # estado de cada linha: cabeçalho da rodada em vigor e se há data
    estado, cab, sem = [], '', False
    for l in ls:
        s = l.strip()
        if re.match(r'^(Week|Round|Matchday)\s+\d+', s, re.I):
            cab, sem = s, '[' not in s
        elif re.match(r'^\[[^\]]*\]$', s):
            sem = False
        estado.append((cab, sem))
    for ln, r in pac[pg]:
        if not r['data']:
            continue
        for k in sorted(range(-8, 9), key=abs):
            i = ln + k
            if 0 < i <= len(ls) and ab(r['mandante']) in ls[i - 1].lower() and ab(r['visitante']) in ls[i - 1].lower():
                cab, sem = estado[i - 1]
                if sem:
                    out[(r['temporada'], cab)].append(f"{r['data']} {r['mandante']} x {r['visitante']} (linha {i})")
                break
for (t, c), js in sorted(out.items()):
    print(t, '|', c, '|', len(js), 'jogos com data herdada:', '; '.join(js))
print('total', sum(len(v) for v in out.values()))
