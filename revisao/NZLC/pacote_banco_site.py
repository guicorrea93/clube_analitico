"""Revisão NZLC (23/12/2026; baseado em revisao/LCA1/pacote_banco_site.py, copiado, não editado): compara o banco local
(db/futebol.db, só leitura) com o pacote atual da nzl-copa e com as versões antigas do pacote (extraídas por git show em
data/cache/revisao/NZLC/pacote_<hash>/), para dizer qual versão o banco tem e o que mudou desde a carga.
Jogos casados por temporada + fase + data + mandante + visitante + placar (nunca pelo partida_id). Só leitura.
Uso (raiz): python -I revisao/NZLC/pacote_banco_site.py"""
import csv, os, sqlite3, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
VERSOES = [('e5a7c3af', 'data/cache/revisao/NZLC/pacote_e5a7c3af/'), ('89b2c888', 'data/cache/revisao/NZLC/pacote_89b2c888/'),
           ('14a3c3a7', 'data/cache/revisao/NZLC/pacote_14a3c3a7/'), ('88c708c3', 'data/cache/revisao/NZLC/pacote_88c708c3/'),
           ('7371f691', 'data/cache/revisao/NZLC/pacote_7371f691/'), ('atual cb2070ad', 'data/coleta/nzl-copa/pacote/')]
s = lambda v: '' if v is None else str(v)


def ler(p, n):
    return list(csv.DictReader(open(p + n, encoding='utf-8')))


con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = con.execute("select competicao_id from competicao where slug='nzl-copa'").fetchone()[0]
nome = dict(con.execute('select clube_id, nome from clube'))
bed = {r[0]: (s(nome.get(r[1])), s(nome.get(r[2])), s(nome.get(r[3])), s(r[4])) for r in con.execute(
    'select temporada, campeao_id, vice_id, co_campeao_id, observacao from edicao where competicao_id=?', (cid,))}
bj = Counter()
for r in con.execute('select e.temporada, f.nome, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, '
                     'p.penaltis_mandante, p.penaltis_visitante, p.resultado_especial from partida p join edicao e using(edicao_id) '
                     'left join fase f using(fase_id) where e.competicao_id=?', (cid,)):
    bj[(r[0], s(r[1]), s(r[2]), nome[r[3]], nome[r[4]], s(r[5]), s(r[6]), s(r[7]), s(r[8]), s(r[9]))] += 1
bc = {}
for r in con.execute('select e.temporada, c.clube_id, c.posicao, c.jogos, c.vitorias, c.empates, c.derrotas, c.gols_pro, '
                     'c.gols_contra, c.pontos, c.situacao from classificacao_final c join edicao e using(edicao_id) '
                     'where e.competicao_id=?', (cid,)):
    bc[(r[0], nome[r[1]])] = tuple(s(x) for x in r[2:])
bgols = con.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) '
                    'where e.competicao_id=?', (cid,)).fetchone()[0]
bclubes = {nome[x] for k in bj for x in []}
bclubes = {k[3] for k in bj} | {k[4] for k in bj}
print(f'BANCO: {len(bed)} edições, {sum(bj.values())} jogos, {len(bc)} linhas de classificação, {bgols} gols com autor, '
      f'{len(bclubes)} clubes com jogo')

for h, p in VERSOES:
    pe = {r['temporada']: (r['campeao'], r['vice'], r['co_campeao'], r['observacao']) for r in ler(p, 'edicoes.csv')}
    pj = Counter((j['temporada'], j['fase'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'],
                  j['penaltis_mandante'], j['penaltis_visitante'], j['resultado_especial']) for j in ler(p, 'partidas.csv'))
    pc = {(r['temporada'], r['clube']): (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'],
                                         r['gols_contra'], r['pontos'], r['situacao']) for r in ler(p, 'classificacao_final.csv')}
    so_p, so_b = pj - bj, bj - pj
    ed_dif = [t for t in set(pe) | set(bed) if pe.get(t, ('', '', '', ''))[:3] != bed.get(t, ('', '', '', ''))[:3]]
    cl_dif = [k for k in set(pc) | set(bc) if pc.get(k) != bc.get(k)]
    print(f'\n== versão {h}: {len(pe)} edições, {sum(pj.values())} jogos | jogos só no pacote {sum(so_p.values())}, só no banco '
          f'{sum(so_b.values())} | campeão/vice diferentes {len(ed_dif)} | classificação diferente {len(cl_dif)} linhas')

# detalhe: banco x pacote atual
p = VERSOES[-1][1]
pe = {r['temporada']: (r['campeao'], r['vice'], r['co_campeao'], r['observacao']) for r in ler(p, 'edicoes.csv')}
pj = Counter((j['temporada'], j['fase'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'],
              j['penaltis_mandante'], j['penaltis_visitante'], j['resultado_especial']) for j in ler(p, 'partidas.csv'))
pc = {(r['temporada'], r['clube']): (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'],
                                     r['gols_contra'], r['pontos'], r['situacao']) for r in ler(p, 'classificacao_final.csv')}
print('\n==== DETALHE banco x pacote atual')
for t in sorted(set(pe) | set(bed)):
    a, b = pe.get(t), bed.get(t)
    if not a or not b or a[:3] != b[:3]:
        print('EDIÇÃO', t, 'pacote', a and a[:3], '| banco', b and b[:3])
    elif a[3] != b[3]:
        print('OBS', t, '| pacote:', a[3][:100], '| banco:', b[3][:100])
so_p, so_b = pj - bj, bj - pj
print(f'jogos só no pacote ({sum(so_p.values())}):')
for k in sorted(so_p.elements()):
    print('  P', k)
print(f'jogos só no banco ({sum(so_b.values())}):')
for k in sorted(so_b.elements()):
    print('  B', k)
cl = sorted(k for k in set(pc) | set(bc) if pc.get(k) != bc.get(k))
print(f'classificação diferente ({len(cl)}):')
for k in cl:
    print('  ', k, 'pacote', pc.get(k), '| banco', bc.get(k))
pcl = {r['clube'] for r in ler(p, 'clubes.csv')}
print('clubes só no pacote:', sorted(pcl - bclubes))
print('clubes com jogo no banco e fora do pacote:', sorted(bclubes - pcl))
print('gols com autor: pacote', len(ler(p, 'gols.csv')), 'banco', bgols)
print('painel/dados/nzl-copa.js existe:', os.path.exists('painel/dados/nzl-copa.js'))
t = open('data/cache/revisao/NZLC/site_nzl-copa.js', 'rb').read(200)
print('site dados/nzl-copa.js (baixado 23/12):', 'página inicial (não está no site)' if t.lstrip().lower().startswith(b'<!doctype') else 'tem dados')
