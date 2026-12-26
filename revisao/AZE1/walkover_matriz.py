"""Revisão AZE1 (25/12/2026): placares da matriz da Wikipédia marcados como [[Walkover|...]] (resultado técnico) e como
eles estão no pacote (resultado_especial). Lê o cache da coleta (data/coleta/aze-1/wikipedia/). Só leitura.
Uso (raiz): python -I revisao/AZE1/walkover_matriz.py"""
import os, re, csv, sys
sys.stdout.reconfigure(encoding='utf-8')
d = 'data/coleta/aze-1/wikipedia/'
pj = list(csv.DictReader(open('data/coleta/aze-1/pacote/partidas.csv', encoding='utf-8')))
for f in sorted(os.listdir(d)):
    s = open(d + f, encoding='utf-8', errors='replace').read()
    nomes = dict(re.findall(r'\|\s*name_(\w+)\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', s))
    for a, b, p in re.findall(r'match_(\w+?)_(\w+?)\s*=\s*\[\[(?:Walkover|Forfeit)\|([^\]]*)\]\]', s):
        t = f.split(' ')[0].replace('–', '/').replace('1999/2000', '1999/00')
        t = t if len(t) <= 7 else t
        g = re.match(r'(\d+)\D+(\d+)', p)
        cand = [j for j in pj if j['temporada'] == t and j['gols_mandante'] == (g.group(1) if g else '') and j['gols_visitante'] == (g.group(2) if g else '')]
        print(t, a, 'x', b, p, '| nomes:', nomes.get(a, '?'), 'x', nomes.get(b, '?'), '| jogos do pacote com esse placar:', len(cand),
              '| awd entre eles:', sum(1 for j in cand if j['resultado_especial']))
