"""Revisão VAN2 (23/12/2026): soma os 56 jogos do ogol de 2011/12 (edição 33111) e compara com a tabela final da RSSSF
que está no pacote (classificacao_final 2011/12). Só leitura. Uso (raiz): python -I revisao/VAN2/ogol_2011_12_tabela.py"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
AL = {'tupuji imere': 'Tupuji Imere'}
def n(x): return re.sub(r'\s+FC$', '', x.strip())
t = defaultdict(lambda: [0] * 7)
for o in csv.DictReader(open('revisao/VAN2/ogol_33111.csv', encoding='utf-8')):
    m, v = n(o['mandante']), n(o['visitante'])
    if o['gols_mandante'] == '': print('sem placar', o); continue
    a, b = int(o['gols_mandante']), int(o['gols_visitante'])
    for c, gp, gc in ((m, a, b), (v, b, a)):
        r = t[c]; r[0] += 1; r[4] += gp; r[5] += gc
        if gp > gc: r[1] += 1; r[6] += 3
        elif gp == gc: r[2] += 1; r[6] += 1
        else: r[3] += 1
iguais = 0
for p in csv.DictReader(open('data/coleta/van-2/pacote/classificacao_final.csv', encoding='utf-8')):
    if p['temporada'] != '2011/12': continue
    o = t.get(p['clube'])
    pac = [int(p[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
    ok = o == pac; iguais += ok
    print(f"{p['posicao']:>2} {p['clube']:18} RSSSF {pac}  ogol {o}  {'ok' if ok else 'DIFERENTE'}")
print('iguais:', iguais)
