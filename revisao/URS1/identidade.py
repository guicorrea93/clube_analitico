"""Identidade dos clubes da urs-1 e da rus-1 contra os outros pacotes e o banco (só leitura).
Uso: python -I revisao/URS1/identidade.py urs-1|rus-1"""
import csv, glob, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
meus = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')))
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = f.replace('\\', '/').split('/')[2]
    if s == slug:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(r['clube'], []).append((s, r['pais'], r['cidade']))
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {}
for nome, pais, cid, s in c.execute(
        "select distinct c.nome,p.codigo,c.cidade,co.slug from clube c join pais p on p.pais_id=c.pais_id "
        "join partida pa on pa.mandante_id=c.clube_id join edicao e on e.edicao_id=pa.edicao_id "
        "join competicao co on co.competicao_id=e.competicao_id"):
    banco.setdefault(nome, set()).add((s, pais, cid))
for r in meus:
    o = outros.get(r['clube'], [])
    b = banco.get(r['clube'], set())
    pk = sorted(set(s for s, _, _ in o))
    ps = sorted(set(p for _, p, _ in o) | set(p for _, p, _ in b))
    cs = sorted(set(ci for _, _, ci in o if ci) | set(ci for _, _, ci in b if ci))
    print(f"{r['clube']} | {r['pais']} | {r['cidade']} | pacotes: {','.join(pk)} | banco: {','.join(sorted(set(s for s,_,_ in b)))} | paises: {ps} | cidades: {cs}")
