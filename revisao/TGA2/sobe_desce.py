"""Revisão VAN2/SAM2/ASA2/TGA2 (23/12/2026): sobe e desce entre edições seguidas do pacote (só leitura).
Quem sai de uma edição para a seguinte sem marca de rebaixado/acesso, quem é marcado e continua, e quem entra.
Uso (raiz): python -I revisao/TGA2/sobe_desce.py van-2 [van-1]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
s = sys.argv[1]
s1 = sys.argv[2] if len(sys.argv) > 2 else None
def ler(s, n):
    return list(csv.DictReader(open(f'data/coleta/{s}/pacote/{n}', encoding='utf-8')))
def por_ed(s):
    eds = [e['temporada'] for e in ler(s, 'edicoes.csv')]
    cl = defaultdict(set); sit = defaultdict(dict)
    for r in ler(s, 'classificacao_final.csv'):
        cl[r['temporada']].add(r['clube']); sit[r['temporada']][r['clube']] = r['situacao']
    for j in ler(s, 'partidas.csv'):
        cl[j['temporada']].update([j['mandante'], j['visitante']])
    for t in ler(s, 'tabelas_publicadas.csv'):
        cl[t['temporada']].add(t['clube'])
    return eds, cl, sit
eds, cl, sit = por_ed(s)
if s1:
    e1, c1, si1 = por_ed(s1)
for a, b in zip(eds, eds[1:]):
    sai = cl[a] - cl[b]; entra = cl[b] - cl[a]
    print(f'{a} -> {b}:')
    for x in sorted(sai):
        print(f'   sai  {x:28} situação em {a}: {sit[a].get(x, "(fora da classificação)")}')
    for x in sorted(cl[a] & cl[b]):
        if sit[a].get(x) in ('rebaixado', 'acesso'):
            print(f'   FICA {x:28} mas marcado {sit[a][x]} em {a}')
    for x in sorted(entra):
        print(f'   entra {x}')
