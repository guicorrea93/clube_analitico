"""Revisão IRQ1/JOR1 (30/12/2026): nomes dos clubes do pacote (pasta dada) que colidem com o banco ou com clubes de outro
país em outros pacotes (data/coleta/*/pacote/clubes.csv no disco). Uso: python -I revisao/IRQ1/nomes.py <pasta> <slug>"""
import csv, glob, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
P, SLUG = sys.argv[1].rstrip('/') + '/', sys.argv[2]
def ch(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', re.sub(r"^(al|el)[- ]", '', s))
nos = [r for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8'))]
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = f.replace(chr(92), '/').split('/')[2]
    if s == SLUG: continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(ch(r['clube']), []).append((s, r['clube'], r.get('pais', '')))
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
for r in db.execute('select cl.nome, p.codigo from clube cl join pais p using(pais_id)'):
    outros.setdefault(ch(r[0]), []).append(('banco', r[0], r[1]))
for r in nos:
    k = ch(r['clube'])
    hit = [o for o in outros.get(k, []) if o[2] != r['pais'] or o[1] == r['clube']]
    if hit:
        exato = [o for o in hit if o[1] == r['clube']]
        print(('IGUAL ' if exato else 'parecido ') + f"{r['clube']} ({r['pais']}) <-> " + '; '.join(f'{a}:{b} ({c})' for a, b, c in sorted(set(hit))[:6]))
