"""Revisão FIJ2/NCL2/TAH2 (23/12/2026): coerência entre a 2ª divisão e a 1ª do mesmo país, lendo os PACOTES.
Para cada temporada: clubes da 2ª que também estão na 1ª no mesmo ano; o campeão/promovido da 2ª está na 1ª do ano seguinte?
quem estava na 1ª e some no ano seguinte (caiu?) aparece na 2ª? Só leitura.
Uso (raiz): python -I revisao/FIJ2/coerencia_divisoes.py fij-2 fij-1"""
import csv, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D2, D1 = sys.argv[1], sys.argv[2]


def ler(slug, n):
    return list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))


def clubes(slug):
    por = defaultdict(set)
    for j in ler(slug, 'partidas.csv'):
        por[j['temporada']] |= {j['mandante'], j['visitante']}
    for r in ler(slug, 'classificacao_final.csv'):
        por[r['temporada']].add(r['clube'])
    for r in ler(slug, 'tabelas_publicadas.csv'):
        if r['clube']:
            por[r['temporada']].add(r['clube'])
    return por


def ano(t):
    m = re.match(r'(\d{4})', t)
    return int(m.group(1))


c2, c1 = clubes(D2), clubes(D1)
e2 = {e['temporada']: e for e in ler(D2, 'edicoes.csv')}
e1 = {e['temporada']: e for e in ler(D1, 'edicoes.csv')}
cl2 = defaultdict(list)
for r in ler(D2, 'classificacao_final.csv'):
    cl2[r['temporada']].append(r)
t1 = {ano(t): t for t in c1}
t2 = {ano(t): t for t in c2}
todos1 = set().union(*c1.values())
todos2 = set().union(*c2.values())
print(f'clubes da {D2} que nunca aparecem na {D1}:', sorted(todos2 - todos1))
print()
for a in sorted(t2):
    t = t2[a]
    e = e2.get(t, {})
    linhas = []
    if a in t1:
        both = c2[t] & c1[t1[a]]
        both = {x for x in both if not re.search(r'\b(B|2|II|Reserves?)$', x)}
        if both:
            linhas.append(f'  NAS DUAS no mesmo ano ({t1[a]}): {sorted(both)}')
    else:
        linhas.append(f'  ({D1} sem a temporada {a})')
    subiu = [r['clube'] for r in cl2[t] if r['situacao'] in ('campeao', 'acesso')]
    nxt = t1.get(a + 1)
    if nxt:
        for c in subiu:
            if c not in c1[nxt]:
                linhas.append(f'  {c} ({[r["situacao"] for r in cl2[t] if r["clube"]==c][0]}) NÃO está na {D1} {nxt}')
        sobe_obs = [c for c in c1[nxt] - (c1.get(t1.get(a), set())) if c in c2[t]]
        linhas.append(f'  entraram na {D1} {nxt} vindos desta 2ª: {sorted(sobe_obs)}; marcados campeão/acesso: {subiu}')
        if a in t1:
            saiu = c1[t1[a]] - c1[nxt]
            nxt2 = t2.get(a + 1)
            linhas.append(f'  saíram da {D1} depois de {t1[a]}: {sorted(saiu)}; '
                          f'na {D2} {nxt2}: {sorted(saiu & c2[nxt2]) if nxt2 else "(sem edição)"}')
    print(f'{t}: campeão {e.get("campeao")} vice {e.get("vice")}')
    for l in linhas:
        print(l)
