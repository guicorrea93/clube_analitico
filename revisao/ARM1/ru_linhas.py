"""Revisão ARM1/AZE1/MDA1: mostra as linhas de tabela que o comparar_ru.py lê numa temporada do ru, ao lado do pacote.
Uso (raiz): python -I revisao/ARM1/ru_linhas.py <slug> <PREFIXO> <temporada>"""
import csv, sys
sys.argv = [sys.argv[0]] + sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8')
slug, P, t = sys.argv[1:4]
sys.argv = [sys.argv[0], slug, P]
import importlib.util
spec = importlib.util.spec_from_file_location('c', 'revisao/ARM1/comparar_ru.py')
src = open('revisao/ARM1/comparar_ru.py', encoding='utf-8').read().split('def ler(n):')[0]
ns = {}
exec(src, ns)
a = t.split('/')
suf = a[0] if len(a) == 1 else f'{a[0]}-{a[0][:2]}{a[1]}'
for x in ns['linhas_ru'](open(f'data/cache/revisao/{P}/ru_s_{suf}.txt', encoding='utf-8').read()):
    print('ru', x['fmt'], x['pos'], x['time'], x['v'], x['e'], x['d'], x['gp'], x['gc'], 'REB' if x['reb'] else '')
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    if r['temporada'] == t:
        print('pc', r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'], r['situacao'], r['observacao'][:90])
