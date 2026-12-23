"""Revisão VAN2/SAM2/ASA2/TGA2 (23/12/2026): trânsito entre a 1ª e a 2ª divisão (pacotes; só leitura).
Para cada edição da 2ª: quem vem da edição anterior da 1ª (e como estava marcado lá) e quem está na edição seguinte da 1ª
(e como está marcado na 2ª). Uso (raiz): python -I revisao/TGA2/entre_niveis.py sam-2 sam-1"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
s2, s1 = sys.argv[1], sys.argv[2]
def ler(s, n):
    return list(csv.DictReader(open(f'data/coleta/{s}/pacote/{n}', encoding='utf-8')))
def por_ed(s):
    eds = ler(s, 'edicoes.csv')
    cl = defaultdict(set); sit = defaultdict(dict)
    for r in ler(s, 'classificacao_final.csv'):
        cl[r['temporada']].add(r['clube']); sit[r['temporada']][r['clube']] = r['situacao'] or '-'
    for j in ler(s, 'partidas.csv'):
        cl[j['temporada']].update([j['mandante'], j['visitante']])
    for t in ler(s, 'tabelas_publicadas.csv'):
        cl[t['temporada']].add(t['clube'])
    return eds, cl, sit
e2, c2, si2 = por_ed(s2)
e1, c1, si1 = por_ed(s1)
for e in e2:
    t = e['temporada']; ai, af = int(e['ano_inicio']), int(e['ano_fim'])
    ant = [f for f in e1 if int(f['ano_fim']) <= ai and f['temporada'] != t]
    seg = [f for f in e1 if int(f['ano_inicio']) >= af and f['temporada'] != t]
    a = ant[-1]['temporada'] if ant else None
    b = seg[0]['temporada'] if seg else None
    vem = sorted(c2[t] & c1[a]) if a else []
    vai = sorted(c2[t] & c1[b]) if b else []
    print(f"{s2} {t} (campeão {e['campeao'] or '-'}):")
    print(f"   da 1ª {a}: " + ', '.join(f"{x} [{si1[a].get(x, 'fora da classif.')}]" for x in vem))
    print(f"   para a 1ª {b}: " + ', '.join(f"{x} [{si2[t].get(x, 'fora da classif.')}]" for x in vai))
    mar = [x for x, s in si2[t].items() if s == 'acesso' and x not in c1.get(b, set())]
    if mar:
        print(f"   marcado acesso e fora da 1ª {b}: {mar}")
