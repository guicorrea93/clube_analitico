"""Revisão BRU1 (02/01/2027; serve a BRU1, LAO1, MAC1, AFG1, NEP1): identidade dos clubes do pacote contra o banco (só
leitura) e contra os clubes.csv dos outros pacotes no disco. Para cada clube do pacote: mesmo nome no banco (id, país,
competições) e em outros pacotes (slug, país). Nome igual com país diferente = homônimo que o painel juntaria.
Uso (raiz): python -I revisao/BRU1/clubes_banco.py <pasta do pacote> <slug>"""
import csv, glob, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
P, SLUG = sys.argv[1].rstrip('/') + '/', sys.argv[2]


def chave(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return ''.join(ch for ch in s if ch.isalnum())


meus = list(csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')))
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {}
for cid, nome, pais in db.execute('select c.clube_id, c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id'):
    banco.setdefault(chave(nome), []).append((cid, nome, pais))
comps = {}
for cid, slug in db.execute('select distinct cf.clube_id, co.slug from classificacao_final cf join edicao e on e.edicao_id=cf.edicao_id join competicao co on co.competicao_id=e.competicao_id'):
    comps.setdefault(cid, set()).add(slug)
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = f.replace('\\', '/').split('/')[2]
    if s == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(chave(r['clube']), []).append((s, r['clube'], r['pais']))
for r in meus:
    k = chave(r['clube'])
    b = banco.get(k, [])
    o = outros.get(k, [])
    if b or o:
        bb = [(cid, n, p, sorted(comps.get(cid, []))[:6]) for cid, n, p in b]
        flag = 'HOMÔNIMO?' if any(p != r['pais'] for _, _, p in b) or any(p != r['pais'] for _, _, p in o) else 'mesmo país'
        print(f"{r['clube']} ({r['pais']}): {flag} | banco {bb} | pacotes {o[:6]}")
