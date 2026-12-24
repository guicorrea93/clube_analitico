"""Revisão SKN1/BER1/BRB1 (24/12/2026): D-02 nas edições com fase final de liga. Calcula a tabela da última fase de liga
pelos jogos do pacote e compara com a ordem do 3º em diante no classificacao_final.csv (campeão e vice pela final).
Diz também se os números da classificação são a soma de todos os jogos. Só leitura.
Uso (raiz): python -I revisao/SKN1/cc_d02.py <slug> [fase_final]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]; FF = sys.argv[2] if len(sys.argv) > 2 else 'Fase final'
P = f'data/coleta/{S}/pacote/'
L = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
ed = {e['temporada']: e for e in L('edicoes.csv')}
J = defaultdict(list)
for j in L('partidas.csv'):
    J[j['temporada']].append(j)
C = defaultdict(list)
for r in L('classificacao_final.csv'):
    C[r['temporada']].append(r)
def tab(js, pv):
    t = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])
    for j in js:
        m, v = j['mandante'], j['visitante']
        if j['gols_mandante'] == '':
            if j['resultado_especial'] == 'wo':   # vitória do 1º sem placar (bt)
                w = m if 'do ' + m in j['observacao'] else v
                l = v if w == m else m
                t[w][0] += 1; t[w][1] += 1; t[w][6] += pv; t[l][0] += 1; t[l][3] += 1
            continue
        if j['resultado_especial'] == 'abd':
            continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for x, gp, gc in ((m, a, b), (v, b, a)):
            t[x][0] += 1; t[x][4] += gp; t[x][5] += gc
            if gp > gc: t[x][1] += 1; t[x][6] += pv
            elif gp == gc: t[x][2] += 1; t[x][6] += 1
            else: t[x][3] += 1
    return t
for t0, e in ed.items():
    js = [j for j in J[t0] if j['fase'] == FF]
    if not js:
        continue
    pv = int(e['pontos_vitoria'] or 3)
    t = tab(js, pv)
    ordem = sorted(t, key=lambda x: (-t[x][6], -(t[x][4] - t[x][5]), -t[x][4]))
    cl = sorted(C[t0], key=lambda r: int(r['posicao']))
    top = {e['campeao'], e['vice']}
    ff = [x for x in ordem if x not in top]
    pac = [r['clube'] for r in cl if r['clube'] not in top][:len(ff)]
    soma = tab(J[t0], pv)
    nums = all((r['jogos'] == '' or int(r['jogos']) == soma[r['clube']][0]) for r in cl)
    flag = 'OK' if ff == pac else 'DIFERENTE'
    print(f"{t0}: {flag} | fase final (pacote) {[(x, t[x][6], t[x][4]-t[x][5]) for x in ordem]} | classificação 3º..: {pac} | números = soma de todos os jogos: {nums}")
