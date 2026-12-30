"""Revisão SGP1/VIE1 (30/12/2026): os clubes do pacote (extraído do commit) que já existem no banco pelo nome; o país e as
competições de cada um no banco. Só leitura. Uso (raiz): python -I revisao/SGP1/clubes_banco.py <pasta do pacote>"""
import csv, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    q = c.execute('select c.clube_id, c.nome, p.codigo, c.cidade from clube c join pais p using(pais_id) where c.nome=?', (r['clube'],)).fetchall()
    q2 = c.execute('select distinct cn.clube_id, cn.nome from clube_nome cn where cn.nome=? or cn.nome_chave=lower(?)', (r['clube'], r['clube'])).fetchall()
    if q or q2:
        for cid, nome, pais, cid_ in q:
            comps = c.execute('select distinct co.slug from partida pa join edicao e using(edicao_id) join competicao co using(competicao_id) where pa.mandante_id=? or pa.visitante_id=?', (cid, cid)).fetchall()
            cf = c.execute('select distinct co.slug from classificacao_final f join edicao e using(edicao_id) join competicao co using(competicao_id) where f.clube_id=?', (cid,)).fetchall()
            print(f"{r['clube']} | pacote {r['pais']} {r['cidade']} | banco {cid} {pais} {cid_} | {sorted({x[0] for x in comps + cf})}")
        if not q:
            print(f"{r['clube']} | só em clube_nome: {q2}")
