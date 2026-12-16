"""Revisão MAS1: jogos do pacote mas-1 x transfermarkt (2003 a 2025/26, temporada inteira; 2011 não tem) e x Soccerway
(quando baixado). Casa pelo par de clubes e pela data mais perto; diz placar, mando e data diferentes.
Só leitura. Uso (raiz): python -I revisao/MAS1/comparar_jogos.py > revisao/MAS1/comparar_jogos.txt"""
import csv, datetime, glob, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/MAS1')
import tm
from nomes import TM, tp_tm, SW, tp_sw
try:
    import sw_ler
except ImportError:
    sw_ler = None
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mas-1/pacote/'
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
D = datetime.date.fromisoformat
usados = defaultdict(set)


def comparar(rotulo, tp, jogos, nomes, saida, tot):
    for j in jogos:
        if j['g'] is None or not j['data']:
            continue
        m, v = nomes.get(j['m']), nomes.get(j['v'])
        if not m or not v:
            saida.append((tp, 'NOME?', str(j))); continue
        cands = pj.get((tp, frozenset((m, v))), [])
        if not cands:
            tot['fora do pacote'] += 1
            continue
        c = min(cands, key=lambda x: (abs((D(x['data']) - D(j['data'])).days), x['mandante'] != m))
        usados[rotulo].add(c['id'])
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


def fontes():
    out = []
    for f in sorted(glob.glob('data/cache/revisao/MAS1/tm_20*.html')):
        s = f.replace('\\', '/').split('tm_')[1][:-5]
        if s in ('2010', '2023'):
            continue
        js = [dict(data=x['data'], m=x['m'], v=x['v'], g=(x['gm'], x['gv']) if x['gm'] is not None else None) for x in tm.ler(f)]
        out.append(('transfermarkt', tp_tm(s), js, TM))
    if sw_ler:
        for f in sorted(glob.glob('data/cache/revisao/MAS1/sw_[0-9]*.html')):
            r = f.replace('\\', '/').split('sw_')[1][:-5]
            out.append(('soccerway', tp_sw(r), sw_ler.jogos(f), SW))
    return out


def principal():
    resumo = defaultdict(Counter)
    for rot, tp, js, nm in fontes():
        saida = []
        comparar(rot, tp, js, nm, saida, resumo[(rot, tp)])
        for s in saida:
            print(rot, *s)
    print()
    print('RESUMO (fonte, temporada: casados, iguais em tudo, placar diferente, mando invertido, data a 1 dia, data a mais de 1 dia)')
    for (rot, tp), c in sorted(resumo.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f"{rot:13} {tp:8} casados {c['casados']:4} iguais {c['iguais']:4} placar {c['PLACAR']:3} mando {c['MANDO']:3} data1 {c['DATA1']:3} data>1 {c['DATA']:3} fora {c['fora do pacote']}")
    tot = Counter()
    for c in resumo.values():
        tot.update(c)
    print('TOTAL', dict(tot))
    print('jogos do pacote casados com alguma fonte:', len(set().union(*usados.values())) if usados else 0)


if __name__ == "__main__":
    principal()
