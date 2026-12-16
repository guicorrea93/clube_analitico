"""Revisão VIN1 (16/12/2026): jogos de 2003/04 e 2004/05 do pacote da vin-1 que também estão na grade de 2005/06 (mesmo par
e mesmo placar, sem olhar o mando, porque a grade não tem mando). Só leitura. Uso (raiz): python -I revisao/VIN1/duplicados_2004.py"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
pj = list(csv.DictReader(open('data/coleta/vin-1/pacote/partidas.csv', encoding='utf-8')))
g06 = [j for j in pj if j['temporada'] == '2005/06']
def chave(j):
    a = (j['mandante'], j['gols_mandante']); b = (j['visitante'], j['gols_visitante'])
    return tuple(sorted((a, b)))
k06 = {}
for j in g06:
    k06.setdefault(chave(j), []).append(j)
n = 0
for t in ('2003/04', '2004/05'):
    for j in pj:
        if j['temporada'] != t: continue
        par = [x for x in g06 if {x['mandante'], x['visitante']} == {j['mandante'], j['visitante']}]
        igual = chave(j) in k06
        n += igual
        print(t, j['data'], j['mandante'], j['gols_mandante'] + '-' + j['gols_visitante'], j['visitante'], '| 2005/06:',
              '; '.join(f"{x['mandante']} {x['gols_mandante'] or ''}-{x['gols_visitante'] or ''} {x['visitante']} {x['resultado_especial']}" for x in par),
              '| IGUAL' if igual else '')
print('iguais (mesmo par e placar):', n)
