"""Revisão UZB1: clubes empatados em pontos na classificação do pacote: ordem do pacote (RSSSF), da Wikipédia ru, pelo
confronto direto (jogos do pacote) e pelo saldo. Uso (raiz): python -I revisao/UZB1/empates.py > revisao/UZB1/empates.txt"""
import csv, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/UZB1')
import ru
sys.stdout.reconfigure(encoding='utf-8')
cf = defaultdict(list)
for r in csv.DictReader(open('data/coleta/uzb-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
jg = defaultdict(list)
for j in csv.DictReader(open('data/coleta/uzb-1/pacote/partidas.csv', encoding='utf-8')):
    if j['gols_mandante'] != '':
        jg[j['temporada']].append(j)
for tp in sorted(cf):
    if tp in ('2018', '2026'):
        continue
    rt = {x['clube']: x['pos'] for x in ru.tabela(int(tp))}
    grupos = defaultdict(list)
    for r in cf[tp]:
        grupos[r['pontos']].append(r)
    for pts, rs in grupos.items():
        if len(rs) < 2:
            continue
        cs = [r['clube'] for r in rs]
        h2h = defaultdict(lambda: [0, 0, 0])   # pontos, saldo, gols
        for j in jg[tp]:
            if j['mandante'] in cs and j['visitante'] in cs:
                gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
                for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
                    h2h[c][0] += 3 if a > b else 1 if a == b else 0
                    h2h[c][1] += a - b; h2h[c][2] += a
        sal = {r['clube']: int(r['gols_pro'] or 0) - int(r['gols_contra'] or 0) for r in rs}
        gp = {r['clube']: int(r['gols_pro'] or 0) for r in rs}
        o_pac = cs
        o_ru = sorted(cs, key=lambda c: rt.get(c, 99))
        o_h2h = sorted(cs, key=lambda c: (-h2h[c][0], -h2h[c][1], -h2h[c][2], -sal[c]))
        o_sal = sorted(cs, key=lambda c: (-sal[c], -gp[c]))
        if o_pac != o_ru or o_pac != o_h2h:
            print(tp, pts, 'pts | pacote:', ' > '.join(o_pac), '| ru:', ' > '.join(o_ru), '| confronto:', ' > '.join(o_h2h),
                  dict((c, h2h[c]) for c in cs), '| saldo:', ' > '.join(o_sal))
