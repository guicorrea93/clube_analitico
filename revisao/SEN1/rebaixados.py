"""Revisão SEN1 (cópia de revisao/SEN1/rebaixados.py) (cópia de revisao/LBY1/rebaixados.py): rebaixados marcados no pacote sen-1 x clubes que somem na edição seguinte x as linhas "Relegated",
"Promoted", "relegat" e "reprieved" da página da RSSSF de cada temporada (data/coleta/sen-1/rsssf/). Só leitura.
Uso (raiz): python -I revisao/SEN1/rebaixados.py > revisao/SEN1/rebaixados.txt"""
import csv, sys, re, html
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/sen-1/pacote/'
eds = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
part = defaultdict(set)
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    part[r['temporada']] |= {r['mandante'], r['visitante']}
pag = {}
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if r['fonte_id'].startswith('rsssf:'):
        pag.setdefault(r['temporada'], r['fonte_id'].split(':')[1])
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    m = re.search(r'\((lib\w+), linha', r['fonte'])
    if m:
        pag.setdefault(r['temporada'], m.group(1))


def linhas(p):
    raw = open(f'data/coleta/sen-1/rsssf/{p}.html', 'rb').read()
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('latin-1')
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    out, vistos = [], set()
    for l in t.split('\n'):
        if re.search(r'relegat|promot|reprieve|Relegated|Promoted|withdr|expell|excluded', l, re.I) and l.strip() not in vistos:
            vistos.add(l.strip())
            out.append(l.strip())
    return out


com = [t for t in eds if len(cf[t]) > 2]
for i, t in enumerate(eds):
    if t not in com:
        continue
    nxt = next((u for u in eds[i + 1:] if u in com), None)
    clubes = {r['clube'] for r in cf[t]}
    reb = [r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado']
    print(f'== {t} (seguinte com tabela: {nxt}); página {pag.get(t)}')
    print('   marcados rebaixado:', reb)
    if nxt:
        prox = {r['clube'] for r in cf[nxt]} | part[nxt]
        print('   somem na seguinte:', sorted(clubes - prox))
        print('   marcados e jogam a seguinte:', sorted(set(reb) & prox))
        print('   novos na seguinte:', sorted(prox - clubes))
    if pag.get(t):
        for l in linhas(pag[t])[:14]:
            print('   RSSSF:', l[:150])
