"""Revisão SKN1 (24/12/2026): D-02 na skn-1. Para cada edição com "Fase final": a tabela da fase final (dos jogos do pacote
e a publicada em tabelas_publicadas.csv), a ordem do 3º para baixo no classificacao_final.csv, e se os números da
classificação são a soma de todos os jogos da edição (D-02) ou só os da 1ª fase. Só leitura.
Uso (raiz): python -I revisao/SKN1/d02.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/skn-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
J = defaultdict(list)
for j in ler('partidas.csv'): J[j['temporada']].append(j)
CF = defaultdict(list)
for r in ler('classificacao_final.csv'): CF[r['temporada']].append(r)
TP = defaultdict(list)
for r in ler('tabelas_publicadas.csv'): TP[(r['temporada'], r['fase'])].append(r)
ED = {e['temporada']: e for e in ler('edicoes.csv')}

def tabela(js, pv):
    t = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])
    for j in js:
        if j['gols_mandante'] == '' or j['resultado_especial'] in ('abd', 'n/p'):
            continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, gp, gc in ((j['mandante'], a, b), (j['visitante'], b, a)):
            x = t[c]; x[0] += 1; x[4] += gp; x[5] += gc
            if gp > gc: x[1] += 1; x[6] += pv
            elif gp == gc: x[2] += 1; x[6] += 1
            else: x[3] += 1
    return t

for tmp, js in J.items():
    ff = [j for j in js if j['fase'] == 'Fase final']
    if not ff: continue
    pv = int(ED[tmp]['pontos_vitoria'])
    t = tabela(ff, pv)
    ordem = sorted(t, key=lambda c: (-t[c][6], -(t[c][4] - t[c][5]), -t[c][4]))
    pub = [r['clube'] for r in sorted(TP.get((tmp, 'Fase final'), []), key=lambda r: int(r['posicao'] or 99))]
    cf = sorted(CF[tmp], key=lambda r: int(r['posicao']))
    fin = {r['clube'] for r in cf[:2]}
    ord_ff = [c for c in (pub or ordem) if c not in fin]
    ord_cf = [r['clube'] for r in cf[2:2 + len(ord_ff)]]
    tot = tabela([j for j in js if j['fase'] != 'Final' or True], pv)
    p1 = tabela([j for j in js if j['fase'] == 'Primeira fase'], pv)
    nums = []
    for r in cf[:4]:
        c = r['clube']
        nums.append(f"{c[:18]}: cf {r['jogos']}j {r['pontos']}p | soma {tot[c][0]}j {tot[c][6]}p | 1ªf {p1[c][0]}j")
    flag = 'OK ' if ord_ff == ord_cf else 'DIF'
    print(f"{flag} {tmp}: fase final (3º em diante) {ord_ff} | classificação {ord_cf}  [{'publicada' if pub else 'dos jogos'}]")
    print('      ' + ' ; '.join(nums))
