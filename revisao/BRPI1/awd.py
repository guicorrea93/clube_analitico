"""Revisão BRPI1/BRAC1 (23/12/2026): jogos decididos fora de campo nas páginas da RSSSF ("awd", "W.O.", "walkover", "anulad",
"annulled", "points given", "suspended") x o que o pacote gravou nesse dia (resultado_especial, placar, observação). Só leitura.
Uso (raiz): python -I revisao/BRPI1/awd.py <slug>"""
import csv, os, re, sys
from glob import glob
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pac = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
for f in sorted(glob(f'data/coleta/{slug}/rsssfbrasil/*[0-9].htm')):
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    t = re.sub(r'<[^>]+>', '', t)
    for ln in t.splitlines():
        if re.search(r'(?i)\bawd\b|w\.?o\.|walkover|anulad|annul|points? (given|awarded)|suspend|abandon|interromp|n/p', ln) and re.search(r'\d+\s*-\s*\d+|awd|n/p', ln):
            print(os.path.basename(f), '|', re.sub(r'\s+', ' ', ln).strip()[:120])
print('# pacote: jogos com resultado_especial ou observação de fora de campo')
for j in pac:
    if j['resultado_especial'] or re.search(r'(?i)awd|suspend|anulad|abandon|interromp', j['observacao']):
        print(j['temporada'], j['data'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'], j['visitante'], j['resultado_especial'], '|', j['observacao'][:90])
