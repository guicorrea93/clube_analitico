"""Revisão NCA1 (24/12/2026; cópia de revisao/ATG1/clubes_e_gols.py, que veio de PUR1 e GUY1; slug no 1º argumento): (1) nomes dos clubes da atg-1 que colidem com o banco ou com outros pacotes (chave sem acento, caixa e
pontuação, D-35); (2) gols com autor x placar. Só leitura. Uso (raiz): python -I revisao/NCA1/clubes_e_gols.py <slug>"""
import csv, glob, os, re, sqlite3, sys, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


dom = [r['clube'] for r in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/clubes.csv', encoding='utf-8'))]
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cols = [r[1] for r in con.execute('pragma table_info(clube)')] + ['pais']
banco = {}
for row in con.execute('select c.*, p.codigo from clube c left join pais p using(pais_id)'):
    d = dict(zip(cols, row))
    banco.setdefault(k(str(d.get('nome') or '')), []).append(d)
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(k(r['clube']), []).append((slug, r['clube'], r.get('pais')))
print('colunas de clubes no banco:', cols)
for c in dom:
    if k(c) in banco or k(c) in outros:
        print('COLIDE:', c, '| banco:', [(b.get('nome'), b.get('pais')) for b in banco.get(k(c), [])], '| pacotes:', outros.get(k(c), [])[:5])
J = {j['id']: j for j in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/partidas.csv', encoding='utf-8'))}
g = Counter((r['partida_id'], r['clube']) for r in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/gols.csv', encoding='utf-8')))
bad = 0
for (pid, c), n in g.items():
    j = J[pid]
    lim = j['gols_mandante'] if c == j['mandante'] else (j['gols_visitante'] if c == j['visitante'] else None)
    if lim is None:
        print('gol de clube fora do jogo', pid, c); bad += 1
    elif lim == '' or n > int(lim):
        print('autores > placar', pid, c, n, lim, j['mandante'], j['visitante']); bad += 1
print('problemas nos gols:', bad, '| jogos com autor:', len({p for p, _ in g}), '| linhas de gol:', sum(g.values()))
