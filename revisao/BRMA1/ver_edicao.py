"""Revisão BRMA1/BRSE1 (23/12/2026): mostra uma edição do pacote (edição, fases, jogos das fases pedidas, classificação
final). Só leitura. Uso (raiz): python -I revisao/BRMA1/ver_edicao.py <slug> <ano> [fase-contém ...] [--todos]"""
import csv, sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
slug, ano = sys.argv[1], sys.argv[2]
filtros = [a for a in sys.argv[3:] if not a.startswith('--')]
P = RAIZ / 'data' / 'coleta' / slug / 'pacote'


def ler(n):
    return list(csv.DictReader(open(P / n, encoding='utf-8')))


e = next(x for x in ler('edicoes.csv') if x['temporada'] == ano)
print({k: e[k] for k in ('temporada', 'num_clubes', 'formato', 'campeao', 'vice', 'co_campeao', 'fontes', 'observacao')})
print('fases:', [(f['ordem'], f['fase'], f['tipo']) for f in ler('fases.csv') if f['temporada'] == ano])
js = [j for j in ler('partidas.csv') if j['temporada'] == ano]
print('jogos:', len(js))
for j in js:
    if '--todos' in sys.argv or any(f.lower() in j['fase'].lower() for f in filtros):
        print(' ', j['id'], j['data'], j['fase'], j['grupo'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'],
              j['visitante'], j['penaltis_mandante'], j['penaltis_visitante'], j['resultado_especial'], j['fonte'], j['observacao'][:90])
print('classificação:')
for r in ler('classificacao_final.csv'):
    if r['temporada'] == ano:
        print(' ', r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'],
              r['pontos'], r['situacao'], r['fonte'], r['observacao'][:80])
