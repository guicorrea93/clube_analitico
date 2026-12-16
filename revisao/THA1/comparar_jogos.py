"""Revisão THA1: jogos do pacote tha-1 x Soccerway (2000 a 2025/26, ~2º turno) e x transfermarkt (2013 a 2025/26,
temporada inteira). Casa pelo par de clubes e pela data mais perto; diz placar, mando e data diferentes.
Só leitura. Uso (raiz): python -I revisao/THA1/comparar_jogos.py > revisao/THA1/comparar_jogos.txt"""
import csv, datetime, glob, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/THA1')
import sw_ler, tm
from nomes import SW, TM, pacote_nome
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/tha-1/pacote/'
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
D = datetime.date.fromisoformat


def tp_sw(r):
    if r == '2020':
        return '2020/21'
    if '-' in r:
        a, b = r.split('-')
        return f'{a}/{b[2:]}'
    return r


def tp_tm(s):
    s = int(s)
    return str(s + 1) if s <= 2018 else f'{s}/{str(s + 1)[2:]}'


def comparar(rotulo, tp, jogos, nomes, saida, tot):
    for j in jogos:
        if j['g'] is None or not j['data']:
            continue
        m, v = nomes.get(j['m']), nomes.get(j['v'])
        if not m or not v:
            saida.append((tp, 'NOME?', j)); continue
        m, v = pacote_nome(m, tp), pacote_nome(v, tp)
        cands = pj.get((tp, frozenset((m, v))), [])
        if not cands:
            tot['fora do pacote'] += 1
            continue
        c = min(cands, key=lambda x: abs((D(x['data']) - D(j['data'])).days))
        dd = (D(c['data']) - D(j['data'])).days
        inv = c['mandante'] != m
        gp = (int(c['gols_mandante']), int(c['gols_visitante']))
        gs = j['g'][::-1] if inv else j['g']
        tot['casados'] += 1
        prob = []
        if inv:
            prob.append('MANDO')
        if gp != tuple(gs):
            prob.append('PLACAR')
        if dd:
            prob.append('DATA1' if abs(dd) == 1 else 'DATA')
        for p in prob:
            tot[p] += 1
        if not prob:
            tot['iguais'] += 1
        if prob and prob != ['DATA1']:
            saida.append((tp, '+'.join(prob), f"pacote {c['data']} {c['mandante']} {c['gols_mandante']}-{c['gols_visitante']} {c['visitante']} ({c['fonte']}) | {rotulo} {j['data']} {m} {j['g'][0]}-{j['g'][1]} {v}"))


def principal():
    fontes = []
    for f in sorted(glob.glob('data/cache/revisao/THA1/sw_[0-9]*.html')):
        r = f.split('sw_')[1][:-5]
        fontes.append(('soccerway', tp_sw(r), sw_ler.jogos(f), SW))
    for f in sorted(glob.glob('data/cache/revisao/THA1/tm_20*.html')):
        s = f.split('tm_')[1][:-5]
        if s == '2010':
            continue
        js = [dict(data=x['data'], m=x['m'], v=x['v'], g=(x['gm'], x['gv']) if x['gm'] is not None else None) for x in tm.ler(f)]
        fontes.append(('transfermarkt', tp_tm(s), js, TM))
    resumo = defaultdict(Counter)
    for rot, tp, js, nm in fontes:
        saida = []
        comparar(rot, tp, js, nm, saida, resumo[(rot, tp)])
        for s in saida:
            print(rot, *s)
    print()
    print('RESUMO (fonte, temporada: casados, iguais em tudo, placar diferente, mando invertido, data a 1 dia, data a mais de 1 dia)')
    for (rot, tp), c in sorted(resumo.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f"{rot:13} {tp:8} casados {c['casados']:4} iguais {c['iguais']:4} placar {c['PLACAR']:3} mando {c['MANDO']:3} data1 {c['DATA1']:3} data>1 {c['DATA']:3} fora {c['fora do pacote']}")


if __name__ == "__main__":
    principal()
