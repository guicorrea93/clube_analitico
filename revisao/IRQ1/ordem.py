"""Revisão IRQ1/JOR1 (30/12/2026): ordem dos eliminados na mesma fase (D-263): dentro de cada fase alcançada (texto da
observação antes de ", Nº no grupo"), a ordem do pacote x a ordem por pontos (ou pontos por jogo, quando os jogos diferem).
Só exemplos. Uso: python -I revisao/IRQ1/ordem.py <pasta>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')): cf[r['temporada']].append(r)
for t, rs in cf.items():
    rs.sort(key=lambda r: int(r['posicao']))
    grupos = defaultdict(list)
    for r in rs:
        m = re.match(r'(.+?), \d+º no grupo', r['observacao'])
        if m: grupos[m.group(1)].append(r)
    for fase, g in grupos.items():
        if len(g) < 2 or any(not r['jogos'] for r in g): continue
        jg = {int(r['jogos']) for r in g}
        chave = (lambda r: int(r['pontos']) / int(r['jogos'])) if len(jg) > 1 else (lambda r: int(r['pontos']))
        ruins = [(a, b) for a, b in zip(g, g[1:]) if chave(b) > chave(a) + 1e-9]
        if ruins:
            a, b = ruins[0]
            print(f"{t} '{fase}' ({'ppj' if len(jg) > 1 else 'pontos'}): {len(ruins)} inversões; ex.: {a['posicao']}º {a['clube']} {a['pontos']} em {a['jogos']} ({a['observacao']}) acima de {b['posicao']}º {b['clube']} {b['pontos']} em {b['jogos']} ({b['observacao']})")
