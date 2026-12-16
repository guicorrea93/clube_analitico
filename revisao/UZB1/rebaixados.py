"""Revisão UZB1: quem sai da 1ª divisão de um ano para o outro (pacote) x rebaixado marcado no pacote x "выбывшие команды"
da caixa da Wikipédia ru. Uso (raiz): python -I revisao/UZB1/rebaixados.py > revisao/UZB1/rebaixados.txt"""
import csv, sys, re
from collections import defaultdict
sys.path.insert(0, 'revisao/UZB1')
import ru
sys.stdout.reconfigure(encoding='utf-8')
cf = defaultdict(list)
for r in csv.DictReader(open('data/coleta/uzb-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[int(r['temporada'])].append(r)
for a in range(1992, 2026):
    cl = [r['clube'] for r in cf[a]]
    prox = {r['clube'] for r in cf[a + 1]}
    sai = [c for c in cl if c not in prox]
    reb = [r['clube'] for r in cf[a] if r['situacao'] == 'rebaixado']
    ib = ru.infobox(a)
    vib = ib.get('выбывшие команды', '')
    rus = sorted({ru.clube(x, a) for x in re.findall(r'\[\[[^\]]+\]\]', vib)}) if vib else []
    n = len(cl)
    pos = {r['clube']: r['posicao'] for r in cf[a]}
    marca = '' if set(sai) == set(reb) and (not rus or set(rus) == set(reb)) else '  <<<'
    print(a, '| saem:', ', '.join('%s (%s)' % (c, pos[c]) for c in sai), '| marcados:', ', '.join(reb), '| ru выбывшие:', ', '.join(rus) or '-', marca)
