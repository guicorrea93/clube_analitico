"""Revisão UZB1: 2001 (e 2000) jogo a jogo, pacote x matriz da Wikipédia ru: pares repetidos, pares que faltam, placar
diferente. Uso (raiz): python -I revisao/UZB1/caso2001.py [ano] > revisao/UZB1/caso2001.txt"""
import csv, sys, re
from collections import defaultdict
sys.path.insert(0, 'revisao/UZB1')
import ru
sys.stdout.reconfigure(encoding='utf-8')
for tp in sys.argv[1:] or ['2001', '2000']:
    mz = ru.matriz(int(tp))
    js = [j for j in csv.DictReader(open('data/coleta/uzb-1/pacote/partidas.csv', encoding='utf-8')) if j['temporada'] == tp]
    por = defaultdict(list)
    for j in js:
        por[(j['mandante'], j['visitante'])].append(j)
    print('=====', tp, 'pacote', len(js), 'jogos; matriz ru', len(mz))
    for par, lst in sorted(por.items()):
        r = mz.get(par)
        ok = [j for j in lst if r and re.sub(r'\s', '', r).replace('-', ':') == j['gols_mandante'] + ':' + j['gols_visitante']]
        if len(lst) > 1 or not ok:
            inv = mz.get((par[1], par[0]))
            tem_inv = bool(por.get((par[1], par[0])))
            for j in lst:
                print('  rodada %-3s %-10s %s %s-%s %s | ru %s x %s: %s | ru %s x %s: %s (pacote tem esse jogo: %s)%s' % (
                    j['rodada'], j['data'] or '-', j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'],
                    par[0], par[1], r, par[1], par[0], inv, 'sim' if tem_inv else 'NÃO', ' [' + j['resultado_especial'] + ']' if j['resultado_especial'] else ''))
    falta = [(k, v) for k, v in mz.items() if k not in por]
    print('  pares da matriz ru que o pacote não tem (%d):' % len(falta), '; '.join('%s %s %s' % (k[0], v, k[1]) for k, v in falta))
