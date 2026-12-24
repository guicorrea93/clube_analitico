"""Revisão SKN1 (copiado de revisao/VIN1/ em 24/12/2026; copiado de revisao/LCA1/clubes_e_gols.py em 16/12/2026): (1) nomes dos clubes da skn-1 que colidem com o banco ou com outros pacotes (chave sem acento, caixa e
pontuação, D-35); (2) gols com autor x placar. Só leitura. Uso (raiz): python -I revisao/SKN1/clubes_e_gols.py"""
import csv, glob, os, re, sqlite3, sys, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


dom = [r['clube'] for r in csv.DictReader(open('data/coleta/skn-1/pacote/clubes.csv', encoding='utf-8'))]
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cols = [r[1] for r in con.execute('pragma table_info(clube)')] + ['pais']
banco = {}
for row in con.execute('select c.*, p.codigo from clube c left join pais p using(pais_id)'):
    d = dict(zip(cols, row))
    banco.setdefault(k(str(d.get('nome') or '')), []).append(d)
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == 'skn-1':
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(k(r['clube']), []).append((slug, r['clube'], r.get('pais')))
print('colunas de clubes no banco:', cols)
PAIS = {r['clube']: r['pais'] for r in csv.DictReader(open('data/coleta/'+SLUG+'/pacote/clubes.csv', encoding='utf-8'))}
# chave sem o sufixo de país, para achar homônimos de outros países que só se separam pelo sufixo
k2 = lambda s: k(re.sub(r'\s*\([^)]*\)\s*$', '', s))
banco2 = {}
for lst in banco.values():
    for b in lst:
        banco2.setdefault(k2(str(b.get('nome') or '')), []).append(b)
for c in dom:
    bb = [(b.get('nome'), b.get('pais')) for b in banco.get(k(c), []) if b.get('pais') != PAIS[c]]
    oo = [o for o in outros.get(k(c), []) if o[2] != PAIS[c]]
    if bb or oo:
        print('COLIDE (mesmo nome, outro país):', c, '| banco:', bb, '| pacotes:', oo[:6])
    hh = sorted({(b.get('nome'), b.get('pais')) for b in banco2.get(k2(c), []) if b.get('pais') != PAIS[c]})
    if hh:
        print('   homônimo separado pelo sufixo:', c, '->', hh[:6])
# clubes do pacote em outras competições do banco
q = '''select distinct co.slug from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
       where (p.mandante_id=? or p.visitante_id=?) and co.slug<>?'''
for c in dom:
    for b in banco.get(k(c), []):
        if b.get('pais') == PAIS[c]:
            o = [r[0] for r in con.execute(q, (b['clube_id'], b['clube_id'], SLUG))]
            if o:
                print('OUTRAS COMPETIÇÕES:', c, o)
J = {j['id']: j for j in csv.DictReader(open('data/coleta/skn-1/pacote/partidas.csv', encoding='utf-8'))}
g = Counter((r['partida_id'], r['clube']) for r in csv.DictReader(open('data/coleta/skn-1/pacote/gols.csv', encoding='utf-8')))
bad = 0
for (pid, c), n in g.items():
    j = J[pid]
    lim = j['gols_mandante'] if c == j['mandante'] else (j['gols_visitante'] if c == j['visitante'] else None)
    if lim is None:
        print('gol de clube fora do jogo', pid, c); bad += 1
    elif lim == '' or n > int(lim):
        print('autores > placar', pid, c, n, lim, j['mandante'], j['visitante']); bad += 1
print('problemas nos gols:', bad, '| jogos com autor:', len({p for p, _ in g}), '| linhas de gol:', sum(g.values()))
