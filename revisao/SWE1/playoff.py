"""Revisão SWE1: play-off 1982-1990 e Mästerskapsserien 1991-1992 no pacote (ordem da classificação x fase alcançada, D-02).
Uso (raiz): python -I revisao/SWE1/playoff.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/swe-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
pj = ler('partidas.csv'); cf = ler('classificacao_final.csv'); ed = {e['temporada']: e for e in ler('edicoes.csv')}
for t in [str(a) for a in range(1982, 1993)]:
    e = ed[t]
    print(f"== {t} campeão {e['campeao']} vice {e['vice']} | formato: {e['formato'][:150]}")
    print('   obs:', e['observacao'][:300])
    js = [j for j in pj if j['temporada'] == t and j['fase'] != 'Liga' and j['fase'] != 'Fase regular']
    for j in js:
        print(f"   {j['fase']:28} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} {j['penaltis_mandante']}{'-' if j['penaltis_mandante'] else ''}{j['penaltis_visitante']} {j['resultado_especial']} {j['observacao'][:80]}")
    for r in sorted([r for r in cf if r['temporada'] == t], key=lambda r: int(r['posicao'])):
        print(f"   {r['posicao']:>2} {r['clube']:22} {r['jogos']:>2} {r['vitorias']:>2}-{r['empates']:>2}-{r['derrotas']:>2} {r['gols_pro']}-{r['gols_contra']} {r['pontos']:>3} aj{r['ajuste_pontos']} {r['situacao']} | {r['observacao'][:90]}")
