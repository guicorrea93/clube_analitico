"""Revisão do grupo de copas da Oceania (23/12/2026): lista os jogos, a classificação e as edições de um pacote, legível.
Só leitura. Uso (raiz): python -I revisao/COKC/listar_jogos.py <slug>"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
s = sys.argv[1]
P = f'data/coleta/{s}/pacote/'
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pen = f" pen {j['penaltis_mandante']}-{j['penaltis_visitante']}" if j['penaltis_mandante'] else ''
    print(j['temporada'], j['fase'][:14], j['grupo'], j['data'], '|', j['mandante'], j['gols_mandante'], '-', j['gols_visitante'], j['visitante'] + pen, j['resultado_especial'], '|', j['estadio'], j['cidade'], '|', j['gols_texto'][:40], '|', j['observacao'][:150])
if len(sys.argv) > 2:
    for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
        print('CF', r['temporada'], r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['situacao'], r['observacao'][:60])
