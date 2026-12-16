"""Revisão AUS1: jogos do ozfootball (páginas "Results", 1977 a 1993/94: fase regular e fase final) x jogos do pacote.
Casa pelo par de clubes (sem mando) e pela data mais perto (dentro de 60 dias); diz placar, mando e data diferentes, e
quantos jogos o ozfootball tem que o pacote não tem (por temporada e fase). Saída: revisao/AUS1/comparar_oz.txt
Uso (raiz): python -I revisao/AUS1/comparar_oz.py"""
import csv, re, sys
from collections import Counter, defaultdict
from datetime import date
sys.path.insert(0, 'revisao/AUS1')
import oz
from oz_tabelas import ARQ, nome

P = defaultdict(list)
for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8')):
    P[p['temporada']].append(p)


def dias(a, b):
    try:
        return (date.fromisoformat(a) - date.fromisoformat(b)).days
    except (ValueError, TypeError):
        return None


out, tot = [], Counter()
for tp, a in ARQ.items():
    js = oz.jogos('ark_NSL_' + a.replace('/', '_') + 'NSLResults.html')
    pac = P[tp]
    usados = set()
    c = Counter()
    falta = Counter()
    for j in js:
        reg = bool(re.match(r'Round ', j['secao']))
        m, v = nome(j['mandante'], tp), nome(j['visitante'], tp)
        cands = [p for p in pac if {p['mandante'], p['visitante']} == {m, v} and id(p) not in usados
                 and (p['fase'] in ('Liga', 'Grupo do título')) == reg]
        cands = [p for p in cands if not p['data'] or p['data'].startswith('0000') or abs(dias(p['data'], j['data'])) <= 60]
        if not cands:
            falta['regular' if reg else 'fase final'] += 1
            if not reg:
                out.append(f"{tp} fase final só no ozfootball: {j['data']} {j['secao']}: {m} {j['gm']}-{j['gv']} {v} {j['notas'][:80]}")
            continue
        p = min(cands, key=lambda p: abs(dias(p['data'], j['data']) or 0) if p['data'] and not p['data'].startswith('0000') else 999)
        usados.add(id(p))
        c['casados'] += 1
        pm, pv = int(p['gols_mandante']), int(p['gols_visitante'])
        mesmo = p['mandante'] == m
        x, y = (pm, pv) if mesmo else (pv, pm)
        dd = dias(p['data'], j['data']) if p['data'] and not p['data'].startswith('0000') else None
        prob = []
        if (x, y) != (j['gm'], j['gv']):
            prob.append('PLACAR')
        if not mesmo:
            prob.append('MANDO')
        if dd is None:
            prob.append('SEM DATA no pacote')
        elif dd:
            prob.append(f'DATA {dd:+d}')
        for k in prob:
            c[k.split()[0]] += 1
        if prob:
            out.append(f"{tp} {'/'.join(prob)}: pacote {p['data']} {p['fase']} {p['mandante']} {pm}-{pv} {p['visitante']} "
                       f"[{p['resultado_especial']}] | oz {j['data']} {j['secao'][:30]} {m} {j['gm']}-{j['gv']} {v} | {j['notas'][:90]}")
        else:
            c['iguais'] += 1
    resto = [p for p in pac if id(p) not in usados]
    out.append(f"== {tp}: oz {len(js)}, pacote {len(pac)}, {dict(c)}; só no oz: {dict(falta)}; só no pacote: {len(resto)}")
    for p in resto[:5]:
        out.append(f"   só no pacote: {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
    for k, x in c.items():
        tot[k] += x
    for k, x in falta.items():
        tot['só no oz ' + k] += x
    tot['oz'] += len(js)
out.append(f'TOTAL {dict(tot)}')
open('revisao/AUS1/comparar_oz.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(l for l in out if l.startswith(('==', 'TOTAL', '   só'))))
