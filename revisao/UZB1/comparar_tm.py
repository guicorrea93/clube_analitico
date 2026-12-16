"""Revisão UZB1: jogos do pacote x transfermarkt (fonte nova; 2007 a 2026, em 2018 só a primeira fase).
Casa por temporada + par (mandante, visitante) e, havendo mais de um, pela data mais perto. Lista placar, mando e data
diferentes; para as datas, diz se o pacote ficou com a data da RSSSF (observação "data da RSSSF (o ogol dá ...)").
Só leitura. Uso (raiz): python -I revisao/UZB1/comparar_tm.py > revisao/UZB1/comparar_tm.txt"""
import csv, re, sys
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/UZB1')
import tm
sys.stdout.reconfigure(encoding='utf-8')
from tm_nomes import TM
P = 'data/coleta/uzb-1/pacote/'
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
tot = Counter()
for s in range(2006, 2026):
    tp = str(s + 1)
    tms = tm.ler(f'data/cache/revisao/UZB1/tm_{s}.html')
    usados = set()
    for t in tms:
        m, v = TM.get(t['m']), TM.get(t['v'])
        if not m or not v:
            print(tp, 'NOME?', t['m'], t['v']); continue
        cands = [j for j in pac[tp] if (j['mandante'], j['visitante']) == (m, v) and id(j) not in usados]
        inv = False
        if not cands:
            cands = [j for j in pac[tp] if (j['mandante'], j['visitante']) == (v, m) and id(j) not in usados]
            inv = True
        if not cands:
            print(tp, 'SEM PAR NO PACOTE', t); tot['sem par'] += 1; continue
        if t['data']:
            cands.sort(key=lambda j: abs((date.fromisoformat(j['data']) - date.fromisoformat(t['data'])).days) if j['data'] else 999)
        j = cands[0]
        usados.add(id(j))
        tot['casados'] += 1
        pg = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
        tg = (t['gm'], t['gv']) if not inv else (t['gv'], t['gm'])
        dif = []
        if inv:
            # o par do pacote existe só com o outro mando: mando diferente se o outro jogo do par está casado também
            dif.append('MANDO')
            tot['mando'] += 1
        if t['gm'] is None:
            dif.append('TM sem placar ' + t['res'])
            tot['tm sem placar'] += 1
        elif pg != tg:
            dif.append('PLACAR tm %d-%d' % (t['gm'], t['gv']))
            tot['placar'] += 1
        if t['data'] and j['data'] and t['data'] != j['data']:
            d = (date.fromisoformat(j['data']) - date.fromisoformat(t['data'])).days
            mo = re.search(r'data da RSSSF \(o ogol dá (\d{4}-\d\d-\d\d)', j['observacao'])
            og = mo.group(1) if mo else (j['data'] if j['fonte'] == 'ogol' else '')
            dif.append('DATA tm %s (%+d)%s' % (t['data'], d, (' | o ogol dá ' + mo.group(1) + ' (pacote = RSSSF)') if mo else ''))
            tot['data'] += 1
            if mo and mo.group(1) == t['data']:
                tot['data: pacote trocou o ogol pela RSSSF e o tm = ogol'] += 1
        if dif:
            print(tp, j['data'], j['mandante'], j['gols_mandante'] + '-' + j['gols_visitante'], j['visitante'], j['fonte'],
                  '|', '; '.join(dif), '|', j['observacao'][:150])
        else:
            tot['iguais'] += 1
    resto = [j for j in pac[tp] if id(j) not in usados and (tp != '2018' or j['fase'] == 'Liga')]
    for j in resto:
        print(tp, 'SÓ NO PACOTE', j['data'], j['mandante'], j['gols_mandante'] + '-' + j['gols_visitante'], j['visitante'])
    tot['só no pacote'] += len(resto)
print(dict(tot))
