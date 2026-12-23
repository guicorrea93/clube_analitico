"""Revisão BRRN1/BRPB1 (23/12/2026): conta, nas páginas da RSSSF baixadas pela coleta, as linhas de jogo com o resultado
sem placar ("X  -  Y  [X won]", "[Tie]") e compara com o número de jogos da edição no pacote. Só leitura.
Uso (raiz): python -I revisao/BRRN1/sem_placar_pagina.py <slug> <prefixo_pagina>"""
import csv, glob, html, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
slug, pre = sys.argv[1], sys.argv[2]
pj = collections.Counter(p['temporada'] for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
tot = 0
for f in sorted(glob.glob(f'data/coleta/{slug}/rsssfbrasil/{pre}[12][0-9][0-9][0-9].htm')):
    ano = re.search(r'(\d{4})\.htm', f)[1]
    s = html.unescape(re.sub(r'<[^>]+>', '', open(f, 'rb').read().decode('latin-1')))
    n = [l.strip() for l in s.split('\n') if re.match(r"^\s*[A-Za-zÀ-ú][\w .'/()-]*?\s{2,}-\s{2,}[A-Za-zÀ-ú][\w .'/()-]*?\s*\[?(?:[\w .-]+ won|Tie)\b", l)]
    if n:
        tot += len(n)
        print(ano, len(n), 'linhas "X - Y [resultado]"; jogos no pacote:', pj.get(ano, 0), '| ex.:', n[0][:70])
print('total', tot)
