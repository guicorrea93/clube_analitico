"""SA18: ordem da classificacao_final x tabela publicada (tabelas_publicadas.csv, fase sem grupo), por edição pedida.
Uso: python -I -X utf8 ordem_pag.py <dir_pacote_slug> temporada..."""
import csv, sys, os, collections
D = sys.argv[1]
cf = collections.defaultdict(list); tp = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(D, 'classificacao_final.csv'), encoding='utf-8')): cf[r['temporada']].append(r)
for r in csv.DictReader(open(os.path.join(D, 'tabelas_publicadas.csv'), encoding='utf-8')): tp[r['temporada']].append(r)
for t in sys.argv[2:]:
    fases = collections.OrderedDict()
    for r in tp[t]: fases.setdefault((r['fase'], r['grupo']), []).append(r)
    print('==', t, 'tabelas:', [(k, len(v)) for k, v in fases.items()])
    c = sorted(cf[t], key=lambda r: int(r['posicao']))
    for k, v in fases.items():
        vis = set(); pub = []
        for r in v:
            if r['clube'] in vis: continue
            vis.add(r['clube']); pub.append(r)
        pub.sort(key=lambda r: int(r['posicao'] or 999))
        po = [r['clube'] for r in pub]
        co = [r['clube'] for r in c if r['clube'] in po]
        print('  fase', k, 'IGUAL' if po == co else 'DIFERE')
        if po != co:
            pp = {r['clube']: r for r in pub}; cc = {r['clube']: r for r in c}
            for i, (a, b) in enumerate(zip(po, co)):
                if a != b:
                    ra, rb = pp[a], cc[b]
                    print(f"    {i+1}: página {a} ({ra.get('pontos')} {ra.get('gols_pro')}:{ra.get('gols_contra')}) | pacote {b} (pos {rb['posicao']} {rb['jogos']}J {rb['pontos']} {rb['gols_pro']}:{rb['gols_contra']})")
