"""RC6/AS3: rodadas de 2011 e 2012 do pacote (base e atual) x feed do Soccerway (cache THA1). Só leitura.
Uso (raiz): python -I revisao/RC6/AS3/rodadas_sw_2011.py <partidas_base.csv> <partidas_atual.csv>"""
import csv, sys, re
sys.path.insert(0, 'revisao/THA1')
from sw_ler import jogos
from nomes import SW
sys.stdout.reconfigure(encoding='utf-8')
def sw_nome(n, tp):
    p = SW.get(n, n)
    if p == 'Uthai Thani' and int(tp[:4]) < 2019: p = 'Air Force United'
    if p in ('Esan United', 'Sisaket United'): p = 'Sisaket'
    return p
for tp in ('2011', '2012'):
    sw = {}
    for j in jogos(f'data/cache/revisao/THA1/sw_{tp}.html'):
        sw[(sw_nome(j['m'], tp), sw_nome(j['v'], tp))] = j
    for rot, f in (('base', sys.argv[1]), ('atual', sys.argv[2])):
        ok = dif = sem = 0; ex = []
        for p in csv.DictReader(open(f, encoding='utf-8')):
            if p['temporada'] != tp: continue
            m = {'Esan United': 'Sisaket', 'Sisaket United': 'Sisaket'}.get(p['mandante'], p['mandante'])
            v = {'Esan United': 'Sisaket', 'Sisaket United': 'Sisaket'}.get(p['visitante'], p['visitante'])
            j = sw.get((m, v))
            if not j: sem += 1; continue
            r = re.sub(r'\D', '', j['rodada'])
            if r == p['rodada']: ok += 1
            else:
                dif += 1
                if rot == 'atual': ex.append((p['data'], m, v, p['rodada'], j['rodada'], j['data']))
        print(tp, rot, 'igual', ok, 'diferente', dif, 'sem par', sem)
        for e in ex: print('   ', e)
