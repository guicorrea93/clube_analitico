"""BOL2-008: os 30 jogos do mata-mata de 2026 no pacote atual x Soccerway (revisao/BOL2/sw_saida.txt, 1ª revisão)."""
import csv, re, sys
P = sys.argv[1]
sw = {}
for l in open('revisao/BOL2/sw_saida.txt', encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) >= 7 and c[0] == '2026' and c[1] in ('mando', 'sem data no pacote'):
        m = re.search(r'pacote (2026-\d+)', c[6])
        if m:
            sw[m.group(1)] = (c[2], c[3], c[4], c[5])
rows = {r['id']: r for r in csv.DictReader(open(P, encoding='utf-8'))}
ok = mando = data = pl = 0
for i, (d, m, v, _) in sorted(sw.items()):
    r = rows[i]
    st = []
    if r['data'] != d: st.append(f"data {r['data']!r} x sw {d}"); data += 1
    if (r['mandante'], r['visitante']) != (m, v): st.append(f"mando {r['mandante']} x {r['visitante']} | sw {m} x {v}"); mando += 1
    if not st: ok += 1
    else: print(i, r['fase'], '; '.join(st))
print(f'{len(sw)} jogos: iguais ao Soccerway {ok}; data diferente {data}; mando diferente {mando}')
