"""Revisão TAH2 (23/12/2026; cópia da revisao/NCL2/coerencia_divisoes.py, que é a versão da revisao/FIJ2/coerencia_divisoes.py que casa as temporadas pelo NOME, porque a ncl
e a tah têm "2002" e "2002/03"): clubes da 2ª que estão na 1ª na mesma temporada (fora as fases com a 1ª: barragem,
playoff misto) e times B; quem entra na 1ª na temporada seguinte e vem da 2ª; quem sai da 1ª e aparece na 2ª seguinte.
Só leitura. Uso (raiz): python -I revisao/NCL2/coerencia_divisoes.py ncl-2 ncl-1 "Barragem,Playoff misto" """
import csv, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D2, D1 = sys.argv[1], sys.argv[2]
FORA = set(x.strip() for x in (sys.argv[3] if len(sys.argv) > 3 else '').split(',') if x.strip())


def ler(slug, n):
    return list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))


def clubes(slug, fora=()):
    por = defaultdict(set)
    for j in ler(slug, 'partidas.csv'):
        if not any(j['fase'].startswith(f) for f in fora):
            por[j['temporada']] |= {j['mandante'], j['visitante']}
    for r in ler(slug, 'classificacao_final.csv'):
        por[r['temporada']].add(r['clube'])
    for r in ler(slug, 'tabelas_publicadas.csv'):
        if r['clube'] and not any(r['fase'].startswith(f) for f in fora):
            por[r['temporada']].add(r['clube'])
    return por


c2, c1 = clubes(D2, FORA), clubes(D1)
ordem1 = [e['temporada'] for e in ler(D1, 'edicoes.csv')]
ordem2 = [e['temporada'] for e in ler(D2, 'edicoes.csv')]
B = re.compile(r'\b(B|2|II|Reserves?)$')
print(f'clubes da {D2} que nunca aparecem na {D1}:', len(set().union(*c2.values()) - set().union(*c1.values())))
for t in ordem2:
    out = []
    if t in c1:
        both = {x for x in c2[t] & c1[t] if not B.search(x)}
        if both:
            out.append(f'  NAS DUAS na mesma temporada: {sorted(both)}')
        bs = sorted(x for x in c2[t] if B.search(x) and re.sub(r'\s+' + B.pattern, '', x) not in c1[t])
        if bs:
            out.append(f'  time B/2 sem o principal na {D1}: {bs}')
        i = ordem1.index(t)
        if i + 1 < len(ordem1):
            nxt = ordem1[i + 1]
            entra = sorted(c1[nxt] - c1[t])
            out.append(f'  entram na {D1} {nxt}: {entra}; vindos desta 2ª: {sorted(set(entra) & c2[t])}')
            sai = c1[t] - c1[nxt]
            j = ordem2.index(t)
            n2 = ordem2[j + 1] if j + 1 < len(ordem2) else None
            out.append(f'  saem da {D1} depois de {t}: {sorted(sai)}; na {D2} {n2}: {sorted(sai & c2[n2]) if n2 else "-"}')
    else:
        out.append(f'  ({D1} sem a temporada {t})')
    print(t)
    print('\n'.join(out))
