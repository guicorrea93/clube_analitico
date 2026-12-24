"""Revisão DMA1 (24/12/2026): cada um dos clubes do pacote da dma-1 contra o banco inteiro (db/futebol.db, só leitura) e
contra os clubes.csv de todos os outros pacotes (data/coleta/*/pacote/): (1) chave igual (sem acento, caixa e pontuação, D-35:
o painel junta pelo nome); (2) mesmo nome sem o sufixo "(...)" ; (3) palavra distintiva igual (Harlem, Saints, Bombers...).
Uso (raiz): python -I revisao/DMA1/dma_homonimos.py"""
import csv, glob, os, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower())


def base(s):
    return re.sub(r'\s*\([^)]*\)\s*$', '', s or '').strip()


GEN = {'fc', 'sc', 'united', 'club', 'football', 'sports', 'stars', 'city', 'the', 'de', 'all', 'and', 'school', 'estate'}
dma = list(csv.DictReader(open('data/coleta/dma-1/pacote/clubes.csv', encoding='utf-8')))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = con.execute('select c.nome, p.codigo from clube c left join pais p on p.pais_id = c.pais_id').fetchall()
# competições de cada clube no banco (para dizer onde o homônimo joga)
try:
    comp = {}
    for nome, slug in con.execute('''select distinct c.nome, co.slug from clube c join partida pa on c.clube_id in (pa.mandante_id, pa.visitante_id)
                                      join edicao e on e.edicao_id = pa.edicao_id join competicao co on co.competicao_id = e.competicao_id'''):
        comp.setdefault(nome, set()).add(slug)
except Exception as ex:
    comp = {}
    print('(sem competições por clube:', ex, ')')
outros = []
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == 'dma-1':
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.append((r['clube'], r.get('pais', ''), slug))
print('banco:', len(banco), 'clubes; outros pacotes:', len(outros), 'linhas')
for r in dma:
    n = r['clube']
    kb = k(base(n))
    igual = [(a, p, sorted(comp.get(a, []))[:4]) for a, p in banco if k(a) == k(n)]
    igual_base = [(a, p, sorted(comp.get(a, []))[:4]) for a, p in banco if k(base(a)) == kb and k(a) != k(n)]
    pac_igual = [(a, p, s) for a, p, s in outros if k(a) == k(n)]
    pac_base = [(a, p, s) for a, p, s in outros if k(base(a)) == kb and k(a) != k(n)]
    pal = [w for w in re.findall(r'[A-Za-z]+', base(n)) if len(w) >= 4 and w.lower() not in GEN]
    parecidos = sorted({(a, p) for a, p in banco if p != 'DMA' and any(re.search(r'\b' + w + r'\b', a, re.I) for w in pal)})
    linha = f'{n} [{r["cidade"]}]'
    if igual:
        print('CHAVE IGUAL NO BANCO:', linha, '->', igual)
    if pac_igual:
        print('CHAVE IGUAL EM PACOTE:', linha, '->', pac_igual)
    if igual_base:
        print('  base igual no banco:', linha, '->', igual_base[:8])
    if pac_base:
        print('  base igual em pacote:', linha, '->', pac_base[:8])
    if parecidos:
        print('  palavra', pal, ':', linha, '->', parecidos[:12], '...' if len(parecidos) > 12 else '')
