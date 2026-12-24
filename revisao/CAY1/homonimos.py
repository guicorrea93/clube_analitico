"""Revisão CAY1 (24/12/2026): homônimos dos clubes de um pacote no banco e nos outros pacotes, pela chave sem acento, caixa,
pontuação e sem o sufixo de país entre parênteses ("Red Star (Guiana Francesa)" -> "redstar"). Diz se o nome do pacote já leva
o sufixo. Só leitura. Uso (raiz): python -I revisao/GUF1/homonimos.py <slug>"""
import csv, glob, os, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
def k(s):
    s = re.sub(r'\s*\([^)]*\)\s*$', '', s)
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
meu = list(csv.DictReader(open(f'data/coleta/{SLUG}/pacote/clubes.csv', encoding='utf-8')))
idx = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if s == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        idx.setdefault(k(r['clube']), set()).add((s, r['clube'], r.get('pais')))
        for nf in r['nomes_fonte'].split('|'):
            p = nf.split(':')
            if len(p) > 1:
                idx.setdefault(k(p[1]), set()).add((s + ' (grafia)', r['clube'] + ' <- ' + p[1], r.get('pais')))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
for n, p in con.execute('select c.nome, p.codigo from clube c join pais p using(pais_id)'):
    idx.setdefault(k(n), set()).add(('banco', n, p))
for n, p in con.execute('select cn.nome, p.codigo from clube_nome cn join clube c using(clube_id) join pais p using(pais_id)'):
    idx.setdefault(k(n), set()).add(('banco (clube_nome)', n, p))
for r in meu:
    nomes = {r['clube']} | {nf.split(':')[1] for nf in r['nomes_fonte'].split('|') if ':' in nf}
    hits = set()
    for n in nomes:
        hits |= {h for h in idx.get(k(n), set()) if h[2] != r['pais']}
    if hits:
        suf = '(com sufixo)' if '(' in r['clube'] else '(SEM sufixo)'
        print(r['clube'], suf, '->', sorted(hits)[:6])
