"""Revisão SKN1/BER1/BRB1 (24/12/2026; ideia de revisao/ATG1/clubes_e_gols.py): (1) clubes do pacote cujo nome (chave sem
acento, caixa e pontuação, D-35) colide com clube de OUTRO país no banco ou noutro pacote; (2) homônimos que só se separam
pelo sufixo de país; (3) em que outras competições do banco o clube já joga; (4) gols com autor x placar.
Só leitura. Uso (raiz): python -I revisao/SKN1/cc_clubes.py <slug>"""
import csv, glob, os, re, sqlite3, sys, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
P = f'data/coleta/{SLUG}/pacote/'


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


def k2(s):
    return k(re.sub(r'\s*\([^)]*\)\s*$', '', s))


cl = list(csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')))
PAIS = {r['clube']: r['pais'] for r in cl}
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco, banco2 = {}, {}
for cid, nome, pais in con.execute('select c.clube_id, c.nome, p.codigo from clube c left join pais p using(pais_id)'):
    banco.setdefault(k(nome), []).append((cid, nome, pais))
    banco2.setdefault(k2(nome), []).append((cid, nome, pais))
outros, outros2 = {}, {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.setdefault(k(r['clube']), []).append((slug, r['clube'], r.get('pais')))
        outros2.setdefault(k2(r['clube']), []).append((slug, r['clube'], r.get('pais')))
q = '''select distinct co.slug from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
       where (p.mandante_id=? or p.visitante_id=?) and co.slug<>?'''
for c in sorted(PAIS):
    pa = PAIS[c]
    bb = [(n, p) for _, n, p in banco.get(k(c), []) if p != pa]
    oo = [o for o in outros.get(k(c), []) if o[2] != pa]
    if bb or oo:
        print('COLIDE (mesma chave, outro país):', c, '| banco:', bb, '| pacotes:', oo[:6])
    hh = sorted({(n, p) for _, n, p in banco2.get(k2(c), []) if p != pa} | {(o[1], o[2]) for o in outros2.get(k2(c), []) if o[2] != pa})
    if hh:
        print('   homônimo (separado pelo sufixo):', c, '->', hh[:8])
    mesmo = [(i, n) for i, n, p in banco.get(k(c), []) if p == pa]
    for i, n in mesmo:
        o = [r[0] for r in con.execute(q, (i, i, SLUG))]
        if o:
            print('   OUTRAS COMPETIÇÕES do banco:', c, o)
    if not mesmo:
        print('   não está no banco:', c)
# clubes do mesmo país já no banco com nome parecido (outra grafia do mesmo clube?)
pa0 = Counter(PAIS.values()).most_common(1)[0][0]
nomes_pac = {k(c) for c in PAIS}
for _, n, p in sum(banco.values(), []):
    if p == pa0 and k(n) not in nomes_pac:
        o = [r[0] for r in con.execute('''select distinct co.slug from partida pp join edicao e using(edicao_id) join competicao co
              using(competicao_id) join clube c on c.clube_id in (pp.mandante_id, pp.visitante_id) where c.nome=?''', (n,))]
        print('CLUBE DO PAÍS NO BANCO FORA DO PACOTE:', n, o)
J = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
g = Counter((r['partida_id'], r['clube']) for r in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')))
bad = 0
for (pid, c), n in g.items():
    j = J[pid]
    lim = j['gols_mandante'] if c == j['mandante'] else (j['gols_visitante'] if c == j['visitante'] else None)
    if lim is None:
        print('gol de clube fora do jogo', pid, c); bad += 1
    elif lim == '' or n > int(lim):
        print('autores > placar', pid, c, n, lim, j['mandante'], j['visitante']); bad += 1
print('problemas nos gols:', bad, '| jogos com autor:', len({p for p, _ in g}), '| linhas de gol:', sum(g.values()))
