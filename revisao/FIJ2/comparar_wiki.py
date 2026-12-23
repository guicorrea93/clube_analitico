"""Revisão FIJ2 (23/12/2026): matrizes de resultados da Wikipédia en (2020, 2024, 2026 Fiji Senior League; cache
data/cache/revisao/FIJ2/sl<ano>.json) x jogos do PACOTE da fij-2 (placar de campo quando há "awd").
Uso (raiz): python -I revisao/FIJ2/comparar_wiki.py"""
import csv, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
CAN = {'Northland Tailevu': 'Tailevu North', 'Tailevu North': 'Tailevu North'}
part = list(csv.DictReader(open('data/coleta/fij-2/pacote/partidas.csv', encoding='utf-8')))
pac = defaultdict(list)
for j in part:
    if j['fase'] != 'Primeira fase':
        continue
    gm, gv = j['gols_mandante'], j['gols_visitante']
    m = re.search(r'placar em campo (\d+)-(\d+)', j['observacao'])
    if j['resultado_especial'] == 'awd' and m:
        gm, gv = m[1], m[2]
    pac[(j['temporada'], j['mandante'], j['visitante'])].append((gm, gv, j['resultado_especial']))
tot = ok = 0
for ano in ('2020', '2024', '2026'):
    t = json.load(open(f'data/cache/revisao/FIJ2/sl{ano}.json', encoding='utf-8'))['parse']['wikitext']
    for b in re.split(r'\{\{#invoke:sports results', t, flags=re.I)[1:]:
        b = b.split('\n}}')[0]
        nomes = {m[1]: m[2] for m in re.finditer(r'\|\s*name_(\w+)\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', b)}
        for m in re.finditer(r'\|\s*match_([A-Z]+)_([A-Z]+)\s*=\s*(\d+)\s*[-–]\s*(\d+)', b):
            mand, vis = (CAN.get(nomes[m[1]], nomes[m[1]]), CAN.get(nomes[m[2]], nomes[m[2]]))
            tot += 1
            cand = pac.get((ano, mand, vis), [])
            if any((a, b2) == (m[3], m[4]) for a, b2, _ in cand):
                ok += 1
            else:
                print(f'{ano} {mand} x {vis}: wiki {m[3]}-{m[4]}; pacote {cand}')
print(f'matriz da Wikipédia: {tot} jogos, {ok} iguais ao pacote')
