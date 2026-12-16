"""Revisão LBY1: 1983/84, grupo A: tabela de confrontos da própria página (lib84, linhas 164-172) x jogos do pacote x
tabela final (linha 152). Só leitura. Uso (raiz): python -I revisao/LBY1/matriz_1984.py"""
import csv, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
SIG = {'DHA': 'Al-Dhahra', 'HIL': 'Al-Hilal de Benghazi', 'ITT': 'Al-Ittihad de Trípoli', 'KUD': 'Al-Kudos',
       'MAD': 'Al-Madina de Trípoli', 'NAS': 'Al-Nasr de Benghazi', 'REM': 'Al-Remal', 'DAR': 'Darnes'}
LIN = {'Al-Dhahra': 'DHA', 'Al-Hilal': 'HIL', 'Al-Ittihad': 'ITT', 'Al-Kudos': 'KUD', 'Al-Madina': 'MAD',
       'Al-Nasr': 'NAS', 'Al-Remal': 'REM', 'Darnes': 'DAR'}
MATRIZ = """Al-Dhahra         1-0    1-1    6-1    1-0    0-3    2-0    3-0
Al-Hilal   1-0           2-1    1-1    1-1    1-2    1-0    0-0
Al-Ittihad 3-3    1-0           2-0    0-1    2-1    2-0    1-0
Al-Kudos   0-3    1-5    0-2           1-1    0-4    0-0    1-0
Al-Madina  2-1    0-0    0-2    9-1           0-1    3-1    1-0
Al-Nasr    0-1    2-1    1-1    1-0    0-0           2-0    3-1
Al-Remal   1-2    1-3    0-3    2-2    0-2    0-5           3-1
Darnes     0-3    1-2    0-1    4-1    0-2    0-2    0-0"""
cols = ['DHA', 'HIL', 'ITT', 'KUD', 'MAD', 'NAS', 'REM', 'DAR']
mat = {}
for l in MATRIZ.split('\n'):
    nome = re.match(r'(Al-\w+|Darnes)', l).group(1)
    r = LIN[nome]
    vals = re.findall(r'\d+-\d+', l)
    outros = [c for c in cols if c != r]
    for c, v in zip(outros, vals):
        a, b = map(int, v.split('-'))
        mat[(SIG[r], SIG[c])] = (a, b)
pac = {}
for j in csv.DictReader(open('data/coleta/lby-1/pacote/partidas.csv', encoding='utf-8')):
    if j['temporada'] == '1983/84' and j['fase'] == 'Primeira fase' and j['grupo'] == 'A':
        g = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] else None
        pac.setdefault((j['mandante'], j['visitante']), []).append((j['data'], g, j['resultado_especial'], j['fonte_id']))
for k, v in sorted(mat.items()):
    p = pac.get(k)
    if not p or p[0][1] != v:
        print('difere', k, 'matriz', v, 'pacote', p)


def tab(res):
    t = defaultdict(lambda: [0] * 6)
    for (m, vi), (a, b) in res.items():
        for x, y, ga, gb in ((m, vi, a, b), (vi, m, b, a)):
            r = t[x]; r[0] += 1; r[4] += ga; r[5] += gb; r[1 if ga > gb else 2 if ga == gb else 3] += 1
    return t
tm = tab(mat)
print('tabela pela matriz:')
for c, r in sorted(tm.items(), key=lambda kv: -(2 * kv[1][1] + kv[1][2])):
    print('  ', c, r, 2 * r[1] + r[2])
