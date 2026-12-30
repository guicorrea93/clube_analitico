# Varreduras simples no pacote 95cd0159e (SA13): 0-0 com autores no gols_texto; nº de autores x placar; observação com
# inglês/colchete; clube x ele mesmo; jogo repetido; data fora da temporada; 'wo' sem vencedor.
# uso: python revisao/RC6/SA13/varreduras.py <SCRATCH/RC6/SA13>
import csv, sys, os, re, collections
D = sys.argv[1]
SL = ['ven-1', 'ven-2', 'ven-3', 'ven-copa', 'col-1', 'col-2', 'ecu-1', 'ecu-3', 'ecu-2']
for s in SL:
    P = list(csv.DictReader(open(os.path.join(D, 'novo', s, 'partidas.csv'), encoding='utf-8')))
    B = list(csv.DictReader(open(os.path.join(D, 'base', s, 'partidas.csv'), encoding='utf-8')))
    out = collections.defaultdict(list)
    for r in P:
        gm, gv = r['gols_mandante'], r['gols_visitante']
        if r['gols_texto'] and gm == '0' and gv == '0':
            out['0-0 com gols_texto'].append('%s %s x %s: %s' % (r['id'], r['mandante'], r['visitante'], r['gols_texto'][:60]))
        if r['mandante'] == r['visitante']:
            out['clube x ele mesmo'].append(r['id'])
        if r['resultado_especial'] == 'wo' and gm == gv:
            out['wo sem vencedor'].append(r['id'])
        if re.search(r'\b(pen|aet|awd|abandoned|postponed|played|originally)\b|\]|\[', r['observacao'] or '', re.I):
            out['observação com inglês/colchete'].append('%s: %s' % (r['id'], r['observacao'][:80]))
    rep = collections.Counter((r['temporada'], r['data'], r['mandante'], r['visitante']) for r in P if r['data'])
    for k, v in rep.items():
        if v > 1:
            out['jogo repetido'].append(str(k))
    bobs = {r['id']: r['observacao'] for r in B}
    print('=' * 8, s, 'jogos', len(P))
    for k, v in out.items():
        novos = v
        if k == 'observação com inglês/colchete':
            novos = [x for x in v if bobs.get(x.split(':')[0]) != next(r['observacao'] for r in P if r['id'] == x.split(':')[0])]
            print('  %s: %d (novos/mudados desde a base: %d)' % (k, len(v), len(novos)))
            for x in novos[:8]:
                print('     ', x)
            continue
        print('  %s: %d' % (k, len(v)))
        for x in v[:8]:
            print('     ', x)
