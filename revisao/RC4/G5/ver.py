# uso: python ver.py slug temporada [arquivo]  -> mostra classificacao do pacote, edicao, e a do site
import sys
from base import *
s, t = sys.argv[1], sys.argv[2]
what = sys.argv[3] if len(sys.argv) > 3 else 'cf'
if what == 'cf':
    e = [x for x in pac(s, 'edicoes') if x['temporada'] == t][0]
    print('ED pac:', e['campeao'], '|', e['vice'], '|', e['num_clubes'], '|', e['formato'], '|', e['observacao'][:300])
    for r in pac(s, 'classificacao_final'):
        if r['temporada'] == t:
            print(' ', r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], 'P', r['pontos'], 'aj', r['ajuste_pontos'], r['situacao'], '|', r['fonte'][:60], '|', r['observacao'][:120])
    d = site(s)
    x = [x for x in d['EDS'] if x['id'] == t][0]
    ed = [y for y in d['ED'] if (str(y['ano']) + (' ' + y['comp'] if y.get('comp') else '')) == t or str(y['ano']) == t]
    print('SITE ED:', ed)
    pv = x['pv']
    print('SITE tab (clube,pos,J,V,E,D,GP,GC,aj,...) pts=pv*V+E+aj:')
    for r in x['tab']:
        print('   ', r, 'pts=', pv * r[3] + r[4] + r[8])
    print('SITE disputa:', x['disputa'], 'j', x['j'], 'nota', x['nota'][:200])
elif what == 'fases':
    for r in pac(s, 'fases'):
        if r['temporada'] == t: print(r)
elif what == 'art':
    for r in pac(s, 'artilheiros'):
        if r['temporada'] == t: print(r)
    d = site(s); x = [x for x in d['EDS'] if x['id'] == t][0]; print('SITE artof', x['artof'], 'art', x['art'][:3])
elif what == 'tp':
    for r in pac(s, 'tabelas_publicadas'):
        if r['temporada'] == t: print({k: v for k, v in r.items()})
elif what.startswith('p:'):
    filt = what[2:]
    for r in pac(s, 'partidas'):
        if r['temporada'] == t and (not filt or re.search(filt, ' '.join(r.values()))):
            print(r['id'], r['fase'], r['grupo'], r['rodada'], r['data'], r['mandante'], r['gols_mandante'], 'x', r['gols_visitante'], r['visitante'], r['resultado_especial'], r['fonte_id'], '|', r['observacao'][:100])
