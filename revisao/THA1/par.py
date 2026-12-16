"""Revisão THA1: os jogos de um par de clubes numa temporada no pacote, no Soccerway e no transfermarkt.
Uso (raiz): python -I revisao/THA1/par.py <temporada> "<clube A>" "<clube B>"   (nomes do pacote)"""
import csv, functools, glob, sys
sys.path.insert(0, 'revisao/THA1')
import sw_ler, tm
from nomes import SW, TM, pacote_nome
from comparar_jogos import tp_sw, tp_tm
sys.stdout.reconfigure(encoding='utf-8')


@functools.lru_cache(None)
def _pacote():
    return list(csv.DictReader(open('data/coleta/tha-1/pacote/partidas.csv', encoding='utf-8')))


@functools.lru_cache(None)
def _sw(f):
    return sw_ler.jogos(f)


@functools.lru_cache(None)
def _tm(f):
    return tm.ler(f)


def jogos_par(tp, a, b):
    par = {a, b}
    out = []
    for j in _pacote():
        if j['temporada'] == tp and {j['mandante'], j['visitante']} == par:
            out.append(('pacote', j['data'], j['mandante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['visitante'],
                        j['fonte'] + ' ' + j['rodada'] + ' ' + j['observacao'][:80]))
    for f in glob.glob('data/cache/revisao/THA1/sw_[0-9]*.html'):
        if tp_sw(f.split('sw_')[1][:-5]) != tp:
            continue
        for x in _sw(f):
            m, v = pacote_nome(SW.get(x['m'], x['m']), tp), pacote_nome(SW.get(x['v'], x['v']), tp)
            if {m, v} == par:
                out.append(('soccerway', x['data'], m, f"{x['g'][0]}-{x['g'][1]}" if x['g'] else '?', v, x['rodada']))
    for f in glob.glob('data/cache/revisao/THA1/tm_20*.html'):
        s = f.split('tm_')[1][:-5]
        if s == '2010' or tp_tm(s) != tp:
            continue
        for x in _tm(f):
            m, v = pacote_nome(TM.get(x['m'], x['m']), tp), pacote_nome(TM.get(x['v'], x['v']), tp)
            if {m, v} == par:
                out.append(('transfermarkt', x['data'], m, x['res'], v, str(x['rodada'])))
    return sorted(out, key=lambda r: (r[1] or '', r[0]))


if __name__ == '__main__':
    for r in jogos_par(*sys.argv[1:4]):
        print(*r, sep=' | ')
