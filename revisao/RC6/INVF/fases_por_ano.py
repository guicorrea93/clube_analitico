"""INVF (30/12/2026): por pacote, as edições com nome oficial, nº de jogos, fases e grupos (para achar ligas regionais ou de cidade dentro do pacote)."""
import csv, sys, os, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
P = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta'
anos = None
for s in sys.argv[1:]:
    if ':' in s:
        s, faixa = s.split(':'); a, b = faixa.split('-'); a, b = int(a), int(b)
    else:
        a, b = 0, 9999
    d = os.path.join(P, s, 'pacote')
    ed = {e['temporada']: e for e in csv.DictReader(open(os.path.join(d, 'edicoes.csv'), encoding='utf-8'))}
    por = collections.defaultdict(lambda: [0, collections.Counter(), collections.Counter()])
    for p in csv.DictReader(open(os.path.join(d, 'partidas.csv'), encoding='utf-8')):
        x = por[p['temporada']]; x[0] += 1; x[1][p['fase']] += 1
        if p['grupo']: x[2][p['grupo']] += 1
    print('##', s)
    for t, e in ed.items():
        try: ai = int(e['ano_inicio'])
        except: ai = 0
        if not (a <= ai <= b): continue
        x = por.get(t, [0, {}, {}])
        print(f"  {t} | {e['nome_oficial']} | {e['num_clubes']} clubes | {e['formato']} | jogos {x[0]} | fases {dict(x[1])} | grupos {dict(x[2])} | camp {e['campeao']} | obs {e['observacao'][:160]}")
