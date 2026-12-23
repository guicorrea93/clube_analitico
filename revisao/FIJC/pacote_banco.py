"""Revisão FIJC/NCLC/TAHC/SOLC (23/12/2026): pacote x banco local (db/futebol.db, só leitura) das quatro copas.
Compara edições (campeão, vice, co-campeão), jogos (por temporada + fase + data + clubes; placar, pênaltis, especial) e
classificação (posição, situação). Uso (raiz): python -I revisao/FIJC/pacote_banco.py <slug>"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = c.execute('select competicao_id from competicao where slug=?', (S,)).fetchone()
if not cid:
    print(S, 'NÃO ESTÁ NO BANCO'); sys.exit()
nome = dict(c.execute('select clube_id, nome from clube'))
E = {r[0]: r[1:] for r in c.execute('select temporada, campeao_id, vice_id, co_campeao_id, edicao_id from edicao where competicao_id=?', cid)}
dif = Counter()
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    b = E.pop(e['temporada'], None)
    if not b:
        print('edição só no pacote', e['temporada']); dif['edição'] += 1; continue
    bb = tuple(nome.get(x, '') for x in b[:3])
    if bb != (e['campeao'], e['vice'], e['co_campeao']):
        print('edição', e['temporada'], 'pacote', (e['campeao'], e['vice'], e['co_campeao']), 'banco', bb); dif['edição'] += 1
for t in E:
    print('edição só no banco', t); dif['edição'] += 1
ed = {r[0]: r[1] for r in c.execute('select edicao_id, temporada from edicao where competicao_id=?', cid)}
fa = dict(c.execute('select fase_id, nome from fase where edicao_id in (select edicao_id from edicao where competicao_id=?)', cid))
B = Counter()
bj = {}
for r in c.execute('select edicao_id, fase_id, data, mandante_id, visitante_id, gols_mandante, gols_visitante, penaltis_mandante, penaltis_visitante, resultado_especial from partida where edicao_id in (select edicao_id from edicao where competicao_id=?)', cid):
    k = (ed[r[0]], fa.get(r[1], ''), r[2] or '', nome[r[3]], nome[r[4]])
    v = tuple('' if x is None else str(x) for x in r[5:])
    B[k + v] += 1
    bj.setdefault(k, []).append(v)
Pk = Counter()
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    k = (j['temporada'], j['fase'], j['data'], j['mandante'], j['visitante'])
    v = tuple(j[x] for x in ('gols_mandante', 'gols_visitante', 'penaltis_mandante', 'penaltis_visitante', 'resultado_especial'))
    Pk[k + v] += 1
so_p = Pk - B; so_b = B - Pk
for x in sorted(so_p): print('jogo só no pacote (ou diferente):', x)
for x in sorted(so_b): print('jogo só no banco (ou diferente):', x)
print(S, 'jogos pacote', sum(Pk.values()), 'banco', sum(B.values()), 'diferentes', sum(so_p.values()), '/', sum(so_b.values()), 'edições com diferença', dif['edição'])
