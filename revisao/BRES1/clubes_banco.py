"""Clubes do pacote contra o banco (só leitura) e os outros pacotes de estaduais: nome que já existe no banco com outra
UF/cidade (homônimo juntado), nome que existe em outro pacote com outra UF, e nomes do pacote que diferem só por
acento/caixa/sufixo de outro clube do banco. Uso (raiz): python -I revisao/BRES1/clubes_banco.py <slug>"""
import csv, glob, os, sqlite3, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote, ch, RAIZ

SLUG = sys.argv[1]
con = sqlite3.connect('file:' + os.path.join(RAIZ, 'db', 'futebol.db').replace(os.sep, '/') + '?mode=ro', uri=True)
banco = {}
for nome, reg, cid, pais in con.execute('select c.nome, c.regiao, c.cidade, p.nome from clube c left join pais p on p.pais_id=c.pais_id'):
    banco.setdefault(nome, []).append((reg, cid, pais))
outros = {}
for f in glob.glob(os.path.join(RAIZ, 'data', 'coleta', '*', 'pacote', 'clubes.csv')):
    s = f.split(os.sep)[-3]
    if s == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(r['clube'], []).append((s, r['regiao'], r['cidade']))
por_ch = {}
for n in banco:
    por_ch.setdefault(ch(n), []).append(n)
for r in pacote(SLUG, 'clubes.csv'):
    n = r['clube']
    b = banco.get(n)
    if b:
        for reg, cid, pais in b:
            if reg != r['regiao'] or (cid or '') != (r['cidade'] or ''):
                print('BANCO\t%s\tpacote %s/%s\tbanco %s/%s/%s' % (n, r['regiao'], r['cidade'], reg, cid, pais))
    for s, reg, cid in outros.get(n, []):
        if reg != r['regiao'] or cid != r['cidade']:
            print('PACOTE\t%s\tpacote %s/%s\t%s %s/%s' % (n, r['regiao'], r['cidade'], s, reg, cid))
    parecidos = [x for x in por_ch.get(ch(n), []) if x != n]
    if parecidos:
        print('PARECIDO\t%s\t%s' % (n, parecidos))
    if not b:
        print('NOVO\t%s\t%s/%s' % (n, r['regiao'], r['cidade']))
