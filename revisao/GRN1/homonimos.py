"""Revisão GRN1 (24/12/2026; ideia de revisao/VIN1/homonimos.py e clubes_e_gols.py): os 35 nomes da grn-1 contra o banco
inteiro (db/futebol.db, só leitura) e contra os clubes.csv de todos os outros pacotes. O painel junta clubes pelo NOME: chave
sem acento, caixa e pontuação (D-35). Mostra (1) chave igual; (2) chave igual sem o sufixo "(Granada)" ou sem FC/SC/United;
(3) mesma 1ª palavra (4+ letras). Uso (raiz): python -I revisao/GRN1/homonimos.py"""
import csv, glob, os, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
def base(s):
    s = re.sub(r'\s*\(.*?\)', '', s)
    s = re.sub(r'\b(FC|SC|F\.C\.|S\.C\.|United|Sports?|Football Club|Club)\b', '', s, flags=re.I)
    return k(s)
grn = [r['clube'] for r in csv.DictReader(open('data/coleta/grn-1/pacote/clubes.csv', encoding='utf-8'))]
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
todos = [(a, p, 'banco') for a, p in con.execute('select c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id')]
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == 'grn-1':
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        todos.append((r['clube'], r.get('pais'), slug))
print('clubes no banco + outros pacotes:', len(todos))
for n in grn:
    eq = [t for t in todos if k(t[0]) == k(n)]
    bs = [t for t in todos if base(t[0]) == base(n) and base(n) and t not in eq]
    w = k(re.sub(r'\s*\(.*?\)', '', n).split()[0])
    pw = [t for t in todos if len(w) >= 4 and k(t[0].split()[0]) == w and t not in eq and t not in bs]
    print(f'\n## {n}')
    if eq: print('  CHAVE IGUAL:', sorted(set(eq))[:12])
    if bs: print('  BASE IGUAL :', sorted(set(bs))[:12])
    if pw: print('  1ª palavra :', sorted(set(pw))[:10], '...' if len(set(pw)) > 10 else '')
