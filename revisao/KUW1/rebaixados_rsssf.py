"""Revisão KUW1/OMA1 (30/12/2026): para cada página de temporada da RSSSF guardada pela coleta, mostra as linhas com
relegat/promot/withdr/exclu (só a parte da liga, antes das copas) ao lado dos rebaixados do pacote extraído do commit.
Só leitura. Uso (raiz): python -I revisao/KUW1/rebaixados_rsssf.py <slug> <pasta do pacote>"""
import csv, html, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug, P = sys.argv[1], sys.argv[2].rstrip('/') + '/'
base = f'data/coleta/{slug}/rsssf/'
pag = json.load(open(base + 'paginas.json', encoding='utf-8'))
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
COPA = re.compile(r'\n\s*(Emir Cup|Crown Prince|Federation Cup|Super ?Cup|Sultan Qaboos|Oman Cup|Kharafi|Professional Cup|Cup Tournaments|Super Cup)', re.I)
KW = re.compile(r'relegat|promot|withdr|exclu|expelled|disqualif|demot|no clubs|remain', re.I)
for f, tit in pag.items():
    m = re.search(r'(\d{4})(?:/(\d{2,4}))?', tit)
    if not m or not f.startswith(('kuw', 'oman')) or 'champ' in f:
        continue
    a = int(m.group(1)); b = m.group(2)
    temp = f'{a}/{str(a+1)[2:]}' if b else f'{a-1}/{str(a)[2:]}'
    t = open(base + f, encoding='latin-1').read()
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    c = COPA.search(t, 200)
    liga = t[:c.start()] if c else t
    linhas = [l.strip() for l in liga.split('\n') if KW.search(l)]
    reb = [f"{r['posicao']} {r['clube']}" for r in cf.get(temp, []) if r['situacao'] == 'rebaixado']
    print(f'== {f} ({tit}) -> {temp}: pacote rebaixados: {reb}')
    for l in linhas:
        print('   ', l[:200])
