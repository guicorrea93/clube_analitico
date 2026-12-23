"""Revisão ASA1/TGA1 (copiado de revisao/LCA1/pacote_banco_site.py em 23/12/2026; slug no argumento): compara o pacote da lca-1 (data/coleta/lca-1/pacote/) com o banco local (db/futebol.db, só
leitura) e com os dados do painel (painel/dados/lca-1.js e a cópia do site em data/cache/revisao/LCA1/site_lca-1.js).
Jogos casados por temporada + data + mandante + visitante (nunca pelo partida_id). Só leitura.
Uso (raiz): python -I revisao/TGA1/pacote_banco_site.py <slug>"""
import csv, json, sqlite3, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
P = f'data/coleta/{SLUG}/pacote/'


def ler(n):
    return list(csv.DictReader(open(P + n, encoding='utf-8')))


def js(f):
    t = open(f, encoding='utf-8').read()
    return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))


con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = con.execute("select competicao_id from competicao where slug=?", (SLUG,)).fetchone()[0]
nome = dict(con.execute('select clube_id, nome from clube'))
ed = {r[0]: r for r in con.execute('select temporada, edicao_id, campeao_id, vice_id, num_clubes, formato, observacao '
                                   'from edicao where competicao_id=?', (cid,))}
pe = {r['temporada']: r for r in ler('edicoes.csv')}
print('edições: pacote', len(pe), 'banco', len(ed), '| só no pacote:', sorted(set(pe) - set(ed)), '| só no banco:', sorted(set(ed) - set(pe)))
dif = 0
for t, r in pe.items():
    b = ed.get(t)
    if not b:
        continue
    if (nome.get(b[2]) or '') != r['campeao'] or (nome.get(b[3]) or '') != r['vice']:
        print('CAMPEÃO/VICE', t, 'pacote', r['campeao'], r['vice'], '| banco', nome.get(b[2]), nome.get(b[3])); dif += 1
    if (b[6] or '') != r['observacao']:
        print('OBS', t, '| pacote:', r['observacao'][:80], '| banco:', (b[6] or '')[:80]); dif += 1

# jogos
pj = Counter()
for j in ler('partidas.csv'):
    pj[(j['temporada'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial'], j['fase'], j['grupo'])] += 1
bj = Counter()
for r in con.execute('select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, '
                     'p.resultado_especial, f.nome, p.grupo from partida p join edicao e using(edicao_id) '
                     'left join fase f using(fase_id) where e.competicao_id=?', (cid,)):
    s = lambda v: '' if v is None else str(v)
    bj[(r[0], s(r[1]), nome[r[2]], nome[r[3]], s(r[4]), s(r[5]), s(r[6]), s(r[7]), s(r[8]))] += 1
print('jogos: pacote', sum(pj.values()), 'banco', sum(bj.values()))
so_p, so_b = pj - bj, bj - pj
print('  diferentes (pacote -> banco):', sum(so_p.values()), sum(so_b.values()))
gr = Counter((k[0], k[8]) for k in so_b.elements())
print('  grupos no banco que o pacote não tem:', dict(gr))
outros = [k for k in so_p.elements() if not any(k[:8] == b[:8] for b in so_b)]
print('  diferença além do grupo:', len(outros), outros[:5])
# classificação
pc = {(r['temporada'], r['clube']): r for r in ler('classificacao_final.csv')}
bc = {}
for r in con.execute('select e.temporada, c.clube_id, c.posicao, c.jogos, c.vitorias, c.empates, c.derrotas, c.gols_pro, '
                     'c.gols_contra, c.pontos, c.ajuste_pontos, c.situacao from classificacao_final c join edicao e '
                     'using(edicao_id) where e.competicao_id=?', (cid,)):
    bc[(r[0], nome[r[1]])] = r[2:]
print('classificação: pacote', len(pc), 'banco', len(bc))
s = lambda v: '' if v is None else str(v)
for k, r in pc.items():
    b = bc.get(k)
    vp = (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'] or '0', r['situacao'])
    vb = tuple(s(x) for x in b) if b else None
    if vb and vb[8] == '':
        vb = vb[:8] + ('0',) + vb[9:]
    if vp != vb:
        print('  CLASSIF', k, 'pacote', vp, 'banco', vb)
gp = len(ler('gols.csv'))
gb = con.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
print('gols com autor: pacote', gp, 'banco', gb)

# painel e site: o site (cópia em data/cache/revisao/<P>/site_<slug>.js) = painel/dados/<slug>.js?
import os
pref = 'ASA1' if SLUG == 'asa-1' else 'TGA1'
loc, sit = f'painel/dados/{SLUG}.js', f'data/cache/revisao/{pref}/site_{SLUG}.js'
print('painel local = site:', open(loc, 'rb').read() == open(sit, 'rb').read())
d = js(sit)
for e in d['ED']:
    t = e.get('t') or str(e['ano'])
    r = pe.get(t) or {x['ano_inicio']: x for x in pe.values()}.get(str(e['ano']))
    if not r:
        print('SITE: edição sem par no pacote', t); continue
    if (e.get('campeao') or '') != r['campeao'] or (e.get('vice') or '') != r['vice']:
        print('SITE x PACOTE campeão/vice', t, e.get('campeao'), e.get('vice'), '|', r['campeao'], r['vice'])
eds = {(x.get('t') or str(x['ano'])): x for x in d['EDS']}
for t, r in pe.items():
    x = eds.get(t) or eds.get(r['ano_inicio'])
    if not x:
        print('SITE: falta a edição', t); continue
    if (x.get('nota') or '').rstrip('.') != (r['observacao'][:1].upper() + r['observacao'][1:]).rstrip('.') and r['observacao']:
        print('SITE nota diferente', t, '| site:', (x.get('nota') or '')[:90], '| pacote:', r['observacao'][:90])
print('diferenças de edição pacote x banco:', dif)
