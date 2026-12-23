"""Revisão BRPI1/BRAC1 (23/12/2026): clubes do pacote x cadastro do banco (só leitura). Para cada clube do pacote: se já existe no
db/futebol.db, a cidade/UF de lá e as competições em que joga; e homônimos (mesmo nome sem o sufixo -UF) de outros estados.
Uso (raiz): python -I revisao/BRAC1/clubes_banco.py <slug>"""
import csv, re, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')):
    n = r['clube']
    b = c.execute('select clube_id, regiao, cidade from clube where nome=?', (n,)).fetchone()
    comps = []
    if b:
        comps = [x[0] for x in c.execute('''select distinct co.slug from partida p join edicao e on p.edicao_id=e.edicao_id
              join competicao co on co.competicao_id=e.competicao_id where p.mandante_id=? or p.visitante_id=?''', (b[0], b[0]))]
    base = re.sub(r'-(PI|AC)$', '', n)
    hom = [f'{x[0]} ({x[1]}, {x[2]})' for x in c.execute("select nome, regiao, cidade from clube where (nome=? or nome like ?) and nome<>?",
                                                       (base, base + '-%', n))]
    print(f"{n}\t{r['regiao']}/{r['cidade']}\t{'NOVO' if not b else 'banco: %s/%s %s' % (b[1], b[2], ','.join(comps))}\t{'homônimos: ' + '; '.join(hom) if hom else ''}\t{r['nomes_fonte'][:150]}")
