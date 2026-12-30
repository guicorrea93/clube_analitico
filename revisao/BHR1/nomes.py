"""Revisão BHR1/TKM1 (30/12/2026): nomes dos clubes do pacote (pasta dada) contra o banco (só leitura) e os outros
pacotes do disco. Uso (raiz): python -I revisao/BHR1/nomes.py <slug> <pasta do pacote>"""
import csv, glob, os, sqlite3, sys, unicodedata, re
sys.stdout.reconfigure(encoding='utf-8')
slug, P = sys.argv[1], sys.argv[2]
def chave(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(al|el|fc|fk|sc|club|de)\b', ' ', s)
    return re.sub(r'[^a-z0-9]', '', s)
meus = [r for r in csv.DictReader(open(os.path.join(P, 'clubes.csv'), encoding='utf-8'))]
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {}
for cid, nome, pais in c.execute('select c.clube_id, c.nome, p.codigo from clube c left join pais p using(pais_id)') if 'codigo' in [r[1] for r in c.execute('pragma table_info(pais)')] else []:
    banco.setdefault(chave(nome), []).append(f'banco:{nome} ({pais})')
outros = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = __import__('pathlib').Path(f).parts[2]
    if s == slug: continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(chave(r['clube']), []).append(f"{s}:{r['clube']} ({r.get('pais','')})")
for r in meus:
    k = chave(r['clube'])
    hit = banco.get(k, []) + outros.get(k, [])
    exato = [h for h in hit if h.split(':', 1)[1].rsplit(' (', 1)[0] == r['clube']]
    if hit:
        print(('EXATO ' if exato else 'parecido ') + r['clube'], '->', '; '.join(sorted(set(hit))[:8]))
print('clubes:', len(meus))
