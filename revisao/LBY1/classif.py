"""Revisão LBY1: mostra a classificação final do pacote lby-1 (e as tabelas publicadas guardadas) de uma temporada.
Só leitura. Uso (raiz): python -I revisao/LBY1/classif.py 2013/14 [t]"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/lby-1/pacote/'
temp = sys.argv[1]
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['temporada'] == temp:
        print(r['posicao'].rjust(2), r['clube'].ljust(28), r['jogos'], r['vitorias'], r['empates'], r['derrotas'],
              f"{r['gols_pro']}-{r['gols_contra']}", r['pontos'], 'aj', r['ajuste_pontos'], r['situacao'], '|', r['fonte'][:60], '|', r['observacao'][:150])
if len(sys.argv) > 2:
    print('--- tabelas publicadas')
    for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
        if r['temporada'] == temp:
            print(r['fase'], r['grupo'], r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['fonte'])
