"""Revisão BRRN1/BRPB1 (23/12/2026): pacote x banco local (db/futebol.db, só leitura): edições (campeão, vice,
co-campeões), jogos (temporada, fase, data, mandante, visitante, placar, resultado especial) e classificação final
(posição, clube, J, pontos, situação). Uso (raiz): python -I revisao/BRRN1/pacote_banco.py <slug>"""
import csv, sqlite3, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
L = lambda n: list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
nm = dict(c.execute('select clube_id, nome from clube'))
eds = {r[1]: r for r in c.execute('select e.edicao_id, e.temporada, e.campeao_id, e.vice_id from edicao e join competicao k using(competicao_id) where k.slug=?', (slug,))}
co = collections.defaultdict(set)
for e, cl in c.execute('select edicao_id, clube_id from edicao_co_campeao'):
    co[e].add(nm[cl])
dif = 0
for e in L('edicoes.csv'):
    b = eds.get(e['temporada'])
    pc = {x.strip() for x in e['co_campeao'].split('/') if x.strip()}
    if not b or nm.get(b[2]) != e['campeao'] or (nm.get(b[3]) or '') != e['vice'] or co[b[0]] != pc:
        dif += 1; print('edição', e['temporada'], e['campeao'], e['vice'], pc, '| banco', b and (nm.get(b[2]), nm.get(b[3]), co[b[0]]))
fase = dict(c.execute('select fase_id, nome from fase'))
chave = lambda t, f, d, m, v, gm, gv, re_: (t, f, d or '', m, v, '' if gm in (None, '') else str(gm), '' if gv in (None, '') else str(gv), re_ or '')
bj = collections.Counter()
ids = {b[0]: t for t, b in eds.items()}
for r in c.execute(f"select edicao_id, fase_id, data, mandante_id, visitante_id, gols_mandante, gols_visitante, resultado_especial from partida where edicao_id in ({','.join(map(str, ids))})"):
    bj[chave(ids[r[0]], fase.get(r[1]), r[2], nm[r[3]], nm[r[4]], r[5], r[6], r[7])] += 1
pj = collections.Counter(chave(p['temporada'], p['fase'], p['data'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'], p['resultado_especial']) for p in L('partidas.csv'))
so_p, so_b = pj - bj, bj - pj
print('jogos: pacote', sum(pj.values()), 'banco', sum(bj.values()), '| só no pacote', sum(so_p.values()), '| só no banco', sum(so_b.values()))
for k in list(so_p)[:5]: print('  só pacote', k)
for k in list(so_b)[:5]: print('  só banco', k)
bc = collections.Counter()
for r in c.execute(f"select edicao_id, posicao, clube_id, jogos, pontos, situacao from classificacao_final where edicao_id in ({','.join(map(str, ids))})"):
    bc[(ids[r[0]], str(r[1]), nm[r[2]], str(r[3] if r[3] is not None else ''), str(r[4] if r[4] is not None else ''), r[5] or '')] += 1
pcf = collections.Counter((r['temporada'], r['posicao'], r['clube'], r['jogos'], r['pontos'], r['situacao']) for r in L('classificacao_final.csv'))
print('classificação: pacote', sum(pcf.values()), 'banco', sum(bc.values()), '| diferenças', sum((pcf - bc).values()), sum((bc - pcf).values()))
for k in list(pcf - bc)[:5]: print('  só pacote', k)
for k in list(bc - pcf)[:5]: print('  só banco', k)
print('edições diferentes:', dif)
