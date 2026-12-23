"""Revisão KIR1/TUV1/TGA1/ASA1 (23/12/2026): procura, para cada clube do pacote, o mesmo nome (sem acento, minúsculas,
sem pontuação) no banco (outro país) e nos clubes.csv dos outros pacotes. Só leitura.
Uso (raiz): python -I revisao/KIR1/homonimos.py <slug>"""
import csv, glob, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
def chave(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return re.sub(r"[^a-z0-9]", '', n)
meus = list(csv.DictReader(open(f'data/coleta/{S}/pacote/clubes.csv', encoding='utf-8')))
pais = meus[0]['pais']
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {}
for nome, p in con.execute('select c.nome, p.codigo from clube c left join pais p using(pais_id)'):
    banco.setdefault(chave(nome), []).append((nome, p))
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = f.replace(chr(92), '/').split('/')[2]
    if slug == S: continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(chave(r['clube']), set()).add((r['clube'], r.get('pais', ''), slug))
for r in meus:
    k = chave(r['clube'])
    b = [x for x in banco.get(k, []) if x[1] != pais]
    o = sorted(x for x in outros.get(k, set()) if x[1] != pais)
    if b or o:
        print(f"{r['clube']}: banco {b} | pacotes {o[:6]}")
