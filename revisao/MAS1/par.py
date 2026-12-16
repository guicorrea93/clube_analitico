"""Revisão MAS1: todos os jogos de um par de clubes numa temporada, em cada fonte (pacote, RSSSF e ogol da coleta,
lidos pelo código da coleta só para leitura; transfermarkt da revisão).
Uso (raiz): python -I revisao/MAS1/par.py 2010 "Johor FA" "Terengganu"   (ou importe jogos_par())"""
import csv, glob, sys
sys.path.insert(0, 'revisao/MAS1')
sys.path.insert(0, 'coleta/mas-1')
import tm
from nomes import TM, tp_tm
import fontes as F

_cache = {}


def _tm(tp):
    if 'tm' not in _cache:
        d = {}
        for f in glob.glob('data/cache/revisao/MAS1/tm_20*.html'):
            s = f.replace('\\', '/').split('tm_')[1][:-5]
            if s in ('2010', '2023'):
                continue
            d[tp_tm(s)] = tm.ler(f)
        _cache['tm'] = d
    return _cache['tm'].get(tp, [])


def _pac():
    if 'pac' not in _cache:
        _cache['pac'] = list(csv.DictReader(open('data/coleta/mas-1/pacote/partidas.csv', encoding='utf-8')))
    return _cache['pac']


def jogos_par(tp, a, b):
    par = {a, b}
    out = []
    for j in _pac():
        if j['temporada'] == tp and {j['mandante'], j['visitante']} == par:
            out.append(('pacote', j['data'], j['mandante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['visitante'], j['fonte']))
    for nome, fn in (('rsssf', F.rsssf_jogos), ('ogol', F.ogol)):
        try:
            js = _cache.setdefault((nome, tp), fn(tp))
        except Exception as e:  # noqa
            js = []
        for j in js:
            if {j['mandante'], j['visitante']} == par:
                out.append((nome, j['data'], j['mandante'], f"{j['gm']}-{j['gv']}", j['visitante'], ''))
    for x in _tm(tp):
        if {TM.get(x['m']), TM.get(x['v'])} == par:
            out.append(('transfermarkt', x['data'], TM[x['m']], f"{x['gm']}-{x['gv']}", TM[x['v']], ''))
    return sorted(out, key=lambda r: (r[1] or '', r[0]))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for r in jogos_par(*sys.argv[1:4]):
        print(*r, sep=' | ')
