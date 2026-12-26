"""Revisão QAT1 (26/12/2026; adaptado de revisao/LCA1/pacote_banco_site.py): compara o pacote da qat-1 NO COMMIT
084313d39 (git show, não o disco) com o banco local (db/futebol.db, só leitura) e com os dados do painel
(painel/dados/qat-1.js e a cópia do site em data/cache/revisao/QAT1/site_qat-1.js).
Jogos casados por temporada + data + mandante + visitante (nunca pelo partida_id). Só leitura.
Uso (raiz): python -I revisao/QAT1/pacote_banco_site.py"""
import csv, io, json, sqlite3, subprocess, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
COMMIT = '084313d39'


def ler(n):
    t = subprocess.run(['git', 'show', f'{COMMIT}:data/coleta/qat-1/pacote/{n}'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))


s = lambda v: '' if v is None else str(v)
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = con.execute("select competicao_id from competicao where slug='qat-1'").fetchone()[0]
nome = dict(con.execute('select clube_id, nome from clube'))
ed = {r[0]: r for r in con.execute('select temporada, edicao_id, campeao_id, vice_id, num_clubes, formato, observacao '
                                   'from edicao where competicao_id=?', (cid,))}
pe = {r['temporada']: r for r in ler('edicoes.csv')}
print('edições: pacote', len(pe), 'banco', len(ed), '| só no pacote:', sorted(set(pe) - set(ed)), '| só no banco:', sorted(set(ed) - set(pe)))
for t, r in pe.items():
    b = ed.get(t)
    if not b:
        continue
    if (nome.get(b[2]) or '') != r['campeao'] or (nome.get(b[3]) or '') != r['vice']:
        print('CAMPEÃO/VICE', t, 'pacote', r['campeao'], r['vice'], '| banco', nome.get(b[2]), nome.get(b[3]))
    if (b[6] or '') != r['observacao']:
        print('OBS', t, '| pacote:', r['observacao'][:150], '\n      | banco: ', (b[6] or '')[:150])

pj = {}
for j in ler('partidas.csv'):
    pj.setdefault((j['temporada'], j['mandante'], j['visitante']), []).append(j)
bj = {}
for r in con.execute('select e.temporada, p.data, p.hora, m.nome, v.nome, p.gols_mandante, p.gols_visitante, '
                     'p.resultado_especial, f.nome, p.observacao, p.partida_id, '
                     '(select count(*) from gol g where g.partida_id=p.partida_id) '
                     'from partida p join edicao e using(edicao_id) left join fase f using(fase_id) '
                     'join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id '
                     'where e.competicao_id=?', (cid,)):
    bj.setdefault((r[0], r[3], r[4]), []).append(r)
print('jogos: pacote', sum(map(len, pj.values())), 'banco', sum(map(len, bj.values())))
gpp = Counter(g['partida_id'] for g in ler('gols.csv'))
dif = Counter()
exemplos = {}
for k, lp in pj.items():
    lb = list(bj.get(k, []))
    for j in lp:
        # casa pela data; se não houver, pelo placar
        m = [b for b in lb if s(b[1]) == j['data']] or [b for b in lb if (s(b[5]), s(b[6])) == (j['gols_mandante'], j['gols_visitante'])]
        if not m:
            dif['só no pacote'] += 1; exemplos.setdefault('só no pacote', []).append((k, j['data'])); continue
        b = m[0]; lb.remove(b)
        for nomec, vp, vb in (('data', j['data'], s(b[1])), ('hora', j['hora'], s(b[2])),
                              ('placar', (j['gols_mandante'], j['gols_visitante']), (s(b[5]), s(b[6]))),
                              ('res_esp', j['resultado_especial'], s(b[7])), ('fase', j['fase'], s(b[8])),
                              ('obs', j['observacao'], s(b[9])), ('n_gols_autor', gpp.get(j['id'], 0), b[11])):
            if vp != vb:
                dif[nomec] += 1
                exemplos.setdefault(nomec, []).append((k[0], j['id'], k[1], k[2], vp if nomec != 'obs' else vp[:90], vb if nomec != 'obs' else vb[:90]))
    for b in lb:
        dif['só no banco'] += 1; exemplos.setdefault('só no banco', []).append((k, b[1]))
for k in bj:
    if k not in pj:
        for b in bj[k]:
            dif['só no banco'] += 1; exemplos.setdefault('só no banco', []).append((k, b[1]))
print('diferenças de jogo pacote x banco:', dict(dif))
for k, v in exemplos.items():
    por_t = Counter(x[0] if isinstance(x[0], str) else x[0][0] for x in v)
    print(' ', k, 'por temporada:', dict(sorted(por_t.items())))
    for x in v[:4]:
        print('     ', x)

pc = {(r['temporada'], r['clube']): r for r in ler('classificacao_final.csv')}
bc = {}
for r in con.execute('select e.temporada, c.clube_id, c.posicao, c.jogos, c.vitorias, c.empates, c.derrotas, c.gols_pro, '
                     'c.gols_contra, c.pontos, c.ajuste_pontos, c.situacao from classificacao_final c join edicao e '
                     'using(edicao_id) where e.competicao_id=?', (cid,)):
    bc[(r[0], nome[r[1]])] = r[2:]
print('classificação: pacote', len(pc), 'banco', len(bc))
nd = 0
for k, r in pc.items():
    b = bc.get(k)
    vp = (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'] or '0', r['situacao'])
    vb = tuple(s(x) for x in b) if b else None
    if vb and vb[8] in ('', 'None'):
        vb = vb[:8] + ('0',) + vb[9:]
    if vp != vb:
        nd += 1
        if nd <= 10:
            print('  CLASSIF', k, 'pacote', vp, 'banco', vb)
print('  linhas de classificação diferentes:', nd)
gp = len(ler('gols.csv'))
gb = con.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
print('gols com autor: pacote', gp, 'banco', gb)
ap = Counter((r['temporada']) for r in ler('artilheiros.csv'))
ab = Counter(r[0] for r in con.execute('select e.temporada from artilheiro a join edicao e using(edicao_id) where e.competicao_id=?', (cid,)))
print('artilheiros (linhas): pacote', sum(ap.values()), 'em', len(ap), 'edições | banco', sum(ab.values()), 'em', len(ab), 'edições')
print('  edições com artilheiro só no pacote:', sorted(set(ap) - set(ab)), '| só no banco:', sorted(set(ab) - set(ap)))


def js(f):
    t = open(f, encoding='utf-8').read()
    return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))


a, b = js('painel/dados/qat-1.js'), js('data/cache/revisao/QAT1/site_qat-1.js')
print('painel/dados/qat-1.js == site:', a == b)
