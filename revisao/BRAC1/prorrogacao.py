"""Revisão BRPI1/BRAC1 (23/12/2026): jogos com prorrogação nas páginas da RSSSF ("[Pro 2-0]", "[aet 2-4]", "Prorrogação:")
e o que o pacote gravou (placar e observação). Só leitura. Uso (raiz): python -I revisao/BRAC1/prorrogacao.py <slug>"""
import csv, os, re, sys
from glob import glob
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pac = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
for f in sorted(glob(f'data/coleta/{slug}/rsssfbrasil/*.htm')):
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    for ln in t.splitlines():
        if re.search(r'(?i)\[pro\b|\baet\b|extra time|prorroga', ln):
            print(os.path.basename(f), '|', ln.strip()[:120])
print('# no pacote')
for j in pac:
    if re.search(r'(?i)prorroga|aet', j['observacao']):
        print(j['temporada'], j['data'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'], j['visitante'], j['penaltis_mandante'], j['penaltis_visitante'], '|', j['observacao'][:120])
