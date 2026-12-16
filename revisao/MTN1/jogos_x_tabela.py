"""Revisão MTN1 (cópia de revisao/BOT1): tabela calculada com os jogos do pacote x classificacao_final.csv (J V E D GP GC), por edição, para as
edições com jogos. 'emp' conta empate sem gols, 'wo' vitória sem gols, 'awd' com placar conta o placar, 'awd' sem placar
conta derrota para os dois; 'abd' e 'n/p' não contam. Só a fase de liga (sem 'Desempate').
Uso (raiz): python -I revisao/MTN1/jogos_x_tabela.py [temporada ...] > revisao/MTN1/jogos_x_tabela.txt"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mtn-1/pacote/'
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
T = defaultdict(lambda: defaultdict(lambda: [0] * 6))
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if 'Desempate' in j['fase']:
        continue
    re_ = j['resultado_especial']
    if re_ in ('abd', 'n/p'):
        continue
    m, v, t = j['mandante'], j['visitante'], j['temporada']
    a, b = T[t][m], T[t][v]
    a[0] += 1; b[0] += 1
    if j['gols_mandante'] == '':
        obs = j['observacao']
        if re_ == 'emp':
            a[2] += 1; b[2] += 1
        elif re_ == 'wo':
            if ('vitória do ' + m) in obs:
                a[1] += 1; b[3] += 1
            else:
                b[1] += 1; a[3] += 1
        else:
            a[3] += 1; b[3] += 1
        continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    a[4] += gm; a[5] += gv; b[4] += gv; b[5] += gm
    if gm > gv: a[1] += 1; b[3] += 1
    elif gm < gv: b[1] += 1; a[3] += 1
    else: a[2] += 1; b[2] += 1
alvo = sys.argv[1:] or sorted(T)
for t in alvo:
    difs = []
    for c, x in sorted(T[t].items()):
        r = cf[t].get(c)
        if not r:
            difs.append(f'  {c}: fora da classificação; jogos {x}'); continue
        if r['jogos'] == '' or r['vitorias'] == '':
            continue
        tb = [int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
        if tb != x:
            difs.append(f"  {r['posicao']:>2} {c}: tabela {tb} jogos {x}")
    print(f'{t}: {len(T[t])} clubes nos jogos; {len(difs)} diferenças')
    for d in difs:
        print(d)
