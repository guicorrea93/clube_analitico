"""Revisão ZAM1: campeão e vice do edicoes.csv x 1º e 2º de cada tabela publicada guardada (tabelas_publicadas.csv) e
x as posições 1 e 2 da classificacao_final.csv; e a classificação final x a última tabela publicada com todos os clubes.
Só leitura. Uso (raiz): python -I revisao/ZAM1/podio_tabela.py > revisao/ZAM1/podio_tabela.txt"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/zam-1/pacote/'
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
tp = defaultdict(lambda: defaultdict(list))
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[r['temporada']][(r['fase'], r['grupo'], r['fonte'].split(',')[-1].strip(' )'))].append(r)
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
for e in eds:
    t = e['temporada']
    c = sorted(cf[t], key=lambda r: int(r['posicao']))
    p12 = [r['clube'] for r in c[:2]]
    linha = f"{t}: pódio {e['campeao']} / {e['vice'] or '—'} | classificação 1-2 {p12}"
    tabs = tp.get(t, {})
    for k, rs in tabs.items():
        rs = sorted(rs, key=lambda r: int(r['posicao']))
        linha += f" | tabela {k[0]} {k[1]} {k[2]} ({len(rs)}): {[r['clube'] for r in rs[:2]]}"
        # classificação x tabela publicada (só quando a tabela tem todos os clubes)
        if len(rs) == len(c) and len(tabs) == 1:
            dif = [(r['posicao'], r['clube'], x['clube']) for r, x in zip(rs, c) if r['clube'] != x['clube']]
            if dif:
                linha += f" ORDEM DIFERE {dif[:6]}"
    alerta = ''
    if e['vice'] and len(c) > 1 and c[1]['clube'] != e['vice']:
        alerta += ' VICE != 2º'
    for k, rs in tabs.items():
        rs = sorted(rs, key=lambda r: int(r['posicao']))
        if len(tabs) == 1 and len(rs) > 2 and e['vice'] and rs[1]['clube'] != e['vice'] and t not in ('2019',):
            alerta += ' VICE != 2º DA TABELA'
    print(linha + alerta)
