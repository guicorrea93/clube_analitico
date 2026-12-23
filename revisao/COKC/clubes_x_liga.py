"""Revisão COKC/SAMC/ASAC/TGAC/TUVC (23/12/2026): clubes de cada copa x clubes da 1ª divisão (pacote da liga e banco).
Só leitura. Uso (raiz): python -I revisao/COKC/clubes_x_liga.py"""
import csv, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
PARES = [('cok-copa', 'cok-1'), ('sam-copa', 'sam-1'), ('asa-copa', 'asa-1'), ('tga-copa', 'tga-1'), ('tuv-copa', 'tuv-1')]
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
def ler(s, n):
    return list(csv.DictReader(open(f'data/coleta/{s}/pacote/{n}', encoding='utf-8')))
for copa, liga in PARES:
    cc = {r['clube']: r for r in ler(copa, 'clubes.csv')}
    lc = {r['clube']: r for r in ler(liga, 'clubes.csv')}
    jogos = ler(copa, 'partidas.csv')
    usados = {x for j in jogos for x in (j['mandante'], j['visitante'])} | {e[k] for e in ler(copa, 'edicoes.csv') for k in ('campeao', 'vice') if e[k]}
    print(f'== {copa} x {liga}: {len(cc)} clubes na copa, {len(lc)} na liga; usados {len(usados)}')
    for n in sorted(usados - set(cc)):
        print('  usado e fora do clubes.csv:', n)
    for n, r in sorted(cc.items()):
        if n not in lc:
            print('  só na copa:', n, '|', r['cidade'], r['regiao'], '|', r['nomes_fonte'][:120])
        else:
            l = lc[n]
            if (r['cidade'], r['regiao'], r['pais']) != (l['cidade'], l['regiao'], l['pais']):
                print('  cidade/região diferente:', n, (r['cidade'], r['regiao'], r['pais']), 'x liga', (l['cidade'], l['regiao'], l['pais']))
    # homônimos no banco (mesmo nome, outro país)
    for n in sorted(cc):
        rs = db.execute("select c.clube_id, c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id where c.nome=?", (n,)).fetchall() if True else []
        outros = [x for x in rs if x[2] and x[2] != cc[n]['pais']]
        if outros:
            print('  HOMÔNIMO no banco:', n, outros)
