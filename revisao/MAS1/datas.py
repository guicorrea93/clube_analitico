"""Revisão MAS1: datas do pacote que o transfermarkt dá diferente (mesmo jogo: par, mando e placar). Para cada uma, a data
da RSSSF (lida pelo código da coleta, só leitura) e do ogol: diz quem fica com 2 fontes.
Uso (raiz): python -I revisao/MAS1/datas.py > revisao/MAS1/datas.txt"""
import datetime, sys
from collections import Counter
sys.path.insert(0, 'revisao/MAS1')
sys.stdout.reconfigure(encoding='utf-8')
import comparar_jogos as C
from nomes import TM
from par import jogos_par

D = datetime.date.fromisoformat
cont = Counter()
for rot, tp, js, nm in C.fontes():
    if rot != 'transfermarkt':
        continue
    if tp == '2010':   # o transfermarkt troca o Johor FA e o Johor FC em 2010 (ver comparar_jogos.txt)
        nm = dict(nm); nm['Johor FA'], nm['Johor FC'] = nm['Johor FC'], nm['Johor FA']
    for j in js:
        if not j['g'] or not j['data']:
            continue
        m, v = nm.get(j['m']), nm.get(j['v'])
        cs = [c for c in C.pj.get((tp, frozenset((m, v))), []) if c['mandante'] == m]
        if not cs:
            continue
        c = min(cs, key=lambda x: abs((D(x['data']) - D(j['data'])).days))
        if c['data'] == j['data']:
            continue
        outras = jogos_par(tp, m, v)
        rs = [r for r in outras if r[0] == 'rsssf' and r[2] == m]
        og = [r for r in outras if r[0] == 'ogol' and r[2] == m]
        rd = min((r[1] for r in rs if r[1]), key=lambda d: abs((D(d) - D(j['data'])).days), default=None)
        od = min((r[1] for r in og if r[1]), key=lambda d: abs((D(d) - D(j['data'])).days), default=None)
        if rd == j['data']:
            cls = 'PACOTE ERRADO (RSSSF = transfermarkt)'
        elif rd == c['data']:
            cls = 'pacote = RSSSF (transfermarkt sozinho)'
        else:
            cls = 'sem 2ª fonte'
        cont[cls] += 1
        print(f"{cls} | {tp} | pacote {c['data']} {m} {c['gols_mandante']}-{c['gols_visitante']} {v} ({c['fonte']}) | tm {j['data']} | rsssf {rd} | ogol {od}")
print(dict(cont))
