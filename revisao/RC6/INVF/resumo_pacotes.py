"""INVF (30/12/2026): resumo dos pacotes da CAF (anos, nomes oficiais, fases, grupos) para cruzar com o inventário."""
import csv, sys, os, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
P = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico'
ordem = sys.argv[1]
rows = [x for x in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';') if x['conf'] == 'CAF']
slugs = sorted({x['slug'] for x in rows if x['slug']})
for s in slugs:
    d = os.path.join(P, 'data', 'coleta', s, 'pacote')
    if not os.path.isdir(d):
        print('##', s, 'SEM PACOTE'); continue
    ed = list(csv.DictReader(open(os.path.join(d, 'edicoes.csv'), encoding='utf-8')))
    anos = [int(e['ano_inicio']) for e in ed if e['ano_inicio'].isdigit()]
    nomes = collections.Counter(e['nome_oficial'] for e in ed)
    fases = collections.Counter(); grupos = collections.Counter()
    for p in csv.DictReader(open(os.path.join(d, 'partidas.csv'), encoding='utf-8')):
        fases[p['fase']] += 1
        if p['grupo']: grupos[p['grupo']] += 1
    print('##', s, len(ed), 'edições', min(anos) if anos else '', max(anos) if anos else '')
    print('  nomes:', '; '.join(f'{k} ({v})' for k, v in nomes.most_common()))
    print('  fases:', '; '.join(f'{k} ({v})' for k, v in fases.most_common(25)))
    if grupos: print('  grupos:', '; '.join(f'{k} ({v})' for k, v in grupos.most_common(40)))
