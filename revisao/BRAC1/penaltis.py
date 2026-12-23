"""Revisão BRPI1/BRAC1 (23/12/2026): linhas de jogo com pênaltis nas páginas da RSSSF ("pen", "on penalties") x jogos do pacote
com penaltis_mandante preenchido. Só leitura. Uso (raiz): python -I revisao/BRAC1/penaltis.py <slug>"""
import csv, os, re, sys
from glob import glob
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
n = 0
for f in sorted(glob(f'data/coleta/{slug}/rsssfbrasil/*.htm')):
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    for ln in t.splitlines():
        if re.search(r'(?i)\bpen\b|\bpen\.|penalt|p[êe]naltis', ln) and re.search(r'\d+\s*-\s*\d+', ln) and 'regulamento' not in ln.lower():
            n += 1
            print(os.path.basename(f), '|', ln.strip()[:110])
print('# linhas nas páginas:', n)
pj = [j for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')) if j['penaltis_mandante']]
print('# jogos do pacote com pênaltis:', len(pj))
for j in pj:
    print(j['data'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'], j['visitante'], f"({j['penaltis_mandante']}-{j['penaltis_visitante']})", j['fonte'])
