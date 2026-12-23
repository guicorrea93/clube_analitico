"""Revisão VAN2/SAM2/ASA2/TGA2 (23/12/2026): coerência da 2ª divisão com a 1ª do país (pacotes; só leitura).
Para cada edição da 2ª, os clubes que também estão numa edição da 1ª com ano em comum; nomes da 2ª que não existem na 1ª
(clubes.csv) e cidade/região diferentes entre os dois clubes.csv. Uso (raiz): python -I revisao/TGA2/coerencia_1a.py van-2 van-1"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
s2, s1 = sys.argv[1], sys.argv[2]
def ler(s, n):
    return list(csv.DictReader(open(f'data/coleta/{s}/pacote/{n}', encoding='utf-8')))
def clubes_por_ed(s):
    eds = {e['temporada']: e for e in ler(s, 'edicoes.csv')}
    cl = defaultdict(set)
    for r in ler(s, 'classificacao_final.csv'):
        cl[r['temporada']].add(r['clube'])
    for j in ler(s, 'partidas.csv'):
        cl[j['temporada']].update([j['mandante'], j['visitante']])
    try:
        for t in ler(s, 'tabelas_publicadas.csv'):
            cl[t['temporada']].add(t['clube'])
    except Exception:
        pass
    return eds, cl
e2, c2 = clubes_por_ed(s2)
e1, c1 = clubes_por_ed(s1)
def anos(e):
    return set(range(int(e['ano_inicio']), int(e['ano_fim']) + 1))
for t2, e in e2.items():
    for t1, f in e1.items():
        if anos(e) & anos(f):
            comum = sorted(c2[t2] & c1[t1])
            print(f'{s2} {t2} x {s1} {t1}: {len(c2[t2])} x {len(c1[t1])} clubes; nos dois: {comum}')
k1 = {r['clube']: r for r in ler(s1, 'clubes.csv')}
k2 = {r['clube']: r for r in ler(s2, 'clubes.csv')}
print('--- clubes da 2ª que estão no clubes.csv da 1ª, com cidade/região diferente:')
for n, r in k2.items():
    if n in k1 and (r['cidade'], r['regiao']) != (k1[n]['cidade'], k1[n]['regiao']):
        print(f"  {n}: 2ª {r['cidade']}/{r['regiao']} x 1ª {k1[n]['cidade']}/{k1[n]['regiao']}")
print('--- clubes da 2ª que não estão no clubes.csv da 1ª:', sorted(set(k2) - set(k1)))
