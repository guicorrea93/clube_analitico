"""Revisão BRB1 (24/12/2026): os 51 clubes da brb-1 contra o banco inteiro e contra os clubes.csv de todos os outros pacotes
(nome base, sem o sufixo de país entre parênteses, chave sem acento/caixa/pontuação), e as competições do banco onde o
homônimo joga. Só leitura. Uso (raiz): python -I revisao/BRB1/homonimos_pacotes.py"""
import csv, glob, re, sqlite3, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
def k(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
def b(s): return k(re.sub(r'\s*\(.*\)', '', s))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
brb = [r['clube'] for r in csv.DictReader(open('data/coleta/brb-1/pacote/clubes.csv', encoding='utf-8'))]
banco = con.execute("""select c.clube_id, c.nome, p.codigo from clube c left join pais p on p.pais_id = c.pais_id""").fetchall()
def comps(cid):
    return [r[0] for r in con.execute("""select distinct co.slug from partida pa join edicao e on e.edicao_id = pa.edicao_id
        join competicao co on co.competicao_id = e.competicao_id where pa.mandante_id = ? or pa.visitante_id = ?""", (cid, cid))]
print('banco: país BRB?', con.execute("select count(*) from pais where codigo = 'BRB'").fetchone()[0])
for n in brb:
    iguais = [(nome, p, comps(cid)) for cid, nome, p in banco if b(nome) == b(n)]
    exato = [x for x in iguais if k(x[0]) == k(n)]
    pac = []
    for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
        slug = Path(f).parts[-3]
        if slug == 'brb-1':
            continue
        for r in csv.DictReader(open(f, encoding='utf-8')):
            if b(r['clube']) == b(n):
                pac.append((slug, r['clube'], r.get('pais')))
    print(('MESMO NOME NO BANCO ' if exato else 'ok ') + n, '| banco:', iguais, '| outros pacotes:', pac)
