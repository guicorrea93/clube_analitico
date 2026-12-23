"""Revisão BRPI1/BRAC1 (23/12/2026): mostra uma edição do pacote (fases, jogos, classificação, conferência). Só leitura.
Uso (raiz): python -I revisao/BRAC1/edicao.py <slug> <temporada> [fase-filtro]"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
slug, ano = sys.argv[1], sys.argv[2]
filt = sys.argv[3] if len(sys.argv) > 3 else None
P = f'data/coleta/{slug}/pacote/'
L = lambda n: [r for r in csv.DictReader(open(P + n, encoding='utf-8')) if r['temporada'] == ano]
for e in L('edicoes.csv'):
    print({k: v for k, v in e.items() if v})
for c in L('conferencia.csv'):
    print('CONF', dict(c))
for f in L('fases.csv'):
    print('FASE', f['ordem'], f['fase'], f['tipo'], f['formato_serie'], f['criterio'])
for j in L('partidas.csv'):
    if filt and filt not in j['fase']:
        continue
    print(j['id'], j['fase'], j['grupo'], j['rodada'], j['data'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'], j['visitante'], j['resultado_especial'], j['fonte'], '|', j['observacao'][:120])
for r in L('classificacao_final.csv'):
    print('CF', r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'], r['situacao'], r['observacao'][:80])
