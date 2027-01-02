"""Revisão MNG1 (02/01/2027): para os clubes do pacote de uma liga, procura no banco (só leitura) clubes com o mesmo nome
(em qualquer país) e os clubes do mesmo país que já estão no banco, com as competições em que jogaram. Serve para ver
homônimos e a coerência com as outras competições do banco. Uso (raiz): python -I revisao/MNG1/clubes_banco.py <clubes.csv> <código do país>"""
import csv, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
cl, pais = sys.argv[1], sys.argv[2]
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
def comps(cid):
    q = '''select distinct co.slug from partida p join edicao e on e.edicao_id=p.edicao_id join competicao co on co.competicao_id=e.competicao_id
           where p.mandante_id=? or p.visitante_id=?'''
    try:
        return [r[0] for r in c.execute(q, (cid, cid))]
    except Exception as ex:
        return [str(ex)]
nomes = [r.get('clube') or r.get('nome') for r in csv.DictReader(open(cl, encoding='utf-8'))]
print('clubes no pacote:', len(nomes))
for n in nomes:
    rs = c.execute('select c.clube_id,c.nome,p.codigo from clube c left join pais p on p.pais_id=c.pais_id where c.nome=?', (n,)).fetchall()
    for r in rs:
        print('  MESMO NOME NO BANCO:', n, '->', r, comps(r[0]))
print('clubes do país', pais, 'no banco:')
for r in c.execute('select c.clube_id,c.nome from clube c join pais p on p.pais_id=c.pais_id where p.codigo=?', (pais,)):
    print('  ', r, comps(r[0]))
