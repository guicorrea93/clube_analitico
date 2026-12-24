"""Revisão NCA1 (24/12/2026; cópia de revisao/ATG1/pacote_banco_site.py, que veio de PUR1/GUY1): compara o pacote de uma liga
(data/coleta/<slug>/pacote/) com o banco local (db/futebol.db, só leitura) e com o site (arquivo baixado de
https://clubeanalitico.pages.dev/dados/<slug>.js, passado como 2º argumento; o painel/dados/<slug>.js local também).
Jogos casados por temporada + data + mandante + visitante (nunca pelo partida_id). Só leitura.
Uso (raiz): python -I revisao/NCA1/pacote_banco_site.py <slug> [<site.js>] [<commit do pacote para comparar com o banco>]"""
import csv, io, json, os, sqlite3, subprocess, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
SITE = sys.argv[2] if len(sys.argv) > 2 else ''
COMMIT = sys.argv[3] if len(sys.argv) > 3 else ''
P = f'data/coleta/{SLUG}/pacote/'
s = lambda v: '' if v is None else str(v)


def ler(n, commit=''):
    if commit:
        t = subprocess.run(['git', 'show', f'{commit}:{P}{n}'], capture_output=True).stdout.decode('utf-8')
        return list(csv.DictReader(io.StringIO(t)))
    return list(csv.DictReader(open(P + n, encoding='utf-8')))


def js(f):
    t = open(f, encoding='utf-8').read()
    return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))


con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
r = con.execute("select competicao_id from competicao where slug=?", (SLUG,)).fetchone()
nome = dict(con.execute('select clube_id, nome from clube'))


def compara_banco(commit):
    print(f'=== pacote {commit or "atual"} x banco ===')
    cid = r[0]
    ed = {x[0]: x for x in con.execute('select temporada, edicao_id, campeao_id, vice_id, num_clubes, formato, observacao '
                                       'from edicao where competicao_id=?', (cid,))}
    pe = {x['temporada']: x for x in ler('edicoes.csv', commit)}
    print('edições: pacote', len(pe), 'banco', len(ed), '| só no pacote:', sorted(set(pe) - set(ed)), '| só no banco:', sorted(set(ed) - set(pe)))
    for t, x in pe.items():
        b = ed.get(t)
        if not b:
            continue
        if (nome.get(b[2]) or '') != x['campeao'] or (nome.get(b[3]) or '') != x['vice']:
            print('  CAMPEÃO/VICE', t, 'pacote', x['campeao'], x['vice'], '| banco', nome.get(b[2]), nome.get(b[3]))
        if (b[6] or '') != x['observacao']:
            print('  OBS', t, '| pacote:', x['observacao'][:100], '| banco:', (b[6] or '')[:100])
    pj = Counter()
    for j in ler('partidas.csv', commit):
        pj[(j['temporada'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial'], j['fase'])] += 1
    bj = Counter()
    for x in con.execute('select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, '
                         'p.resultado_especial, f.nome from partida p join edicao e using(edicao_id) '
                         'left join fase f using(fase_id) where e.competicao_id=?', (cid,)):
        bj[(x[0], s(x[1]), nome[x[2]], nome[x[3]], s(x[4]), s(x[5]), s(x[6]), s(x[7]))] += 1
    print('jogos: pacote', sum(pj.values()), 'banco', sum(bj.values()))
    so_p, so_b = pj - bj, bj - pj
    print('  só no pacote:', sum(so_p.values()), '| só no banco:', sum(so_b.values()))
    print('  só no pacote por temporada:', dict(Counter(k[0] for k in so_p.elements())))
    print('  só no banco por temporada:', dict(Counter(k[0] for k in so_b.elements())))
    # o que muda além da data (placar, W.O., fase)
    sem_data_p = Counter(k[:1] + k[2:] for k in so_p.elements())
    sem_data_b = Counter(k[:1] + k[2:] for k in so_b.elements())
    print('  diferença além da data: só no pacote', sum((sem_data_p - sem_data_b).values()), '| só no banco', sum((sem_data_b - sem_data_p).values()))
    for k in list((sem_data_p - sem_data_b).elements())[:15]:
        print('    P', k)
    for k in list((sem_data_b - sem_data_p).elements())[:15]:
        print('    B', k)
    pc = {(x['temporada'], x['clube']): x for x in ler('classificacao_final.csv', commit)}
    bc = {}
    for x in con.execute('select e.temporada, c.clube_id, c.posicao, c.jogos, c.vitorias, c.empates, c.derrotas, c.gols_pro, '
                         'c.gols_contra, c.pontos, c.ajuste_pontos, c.situacao from classificacao_final c join edicao e '
                         'using(edicao_id) where e.competicao_id=?', (cid,)):
        bc[(x[0], nome[x[1]])] = x[2:]
    print('classificação: pacote', len(pc), 'banco', len(bc))
    nd = 0
    for k, x in pc.items():
        b = bc.get(k)
        vp = (x['posicao'], x['jogos'], x['vitorias'], x['empates'], x['derrotas'], x['gols_pro'], x['gols_contra'], x['pontos'], x['ajuste_pontos'] or '0', x['situacao'])
        vb = tuple(s(y) for y in b) if b else None
        if vb and vb[8] == '':
            vb = vb[:8] + ('0',) + vb[9:]
        if vp != vb:
            nd += 1
            if nd <= 30:
                print('  CLASSIF', k, 'pacote', vp, 'banco', vb)
    print('  linhas de classificação diferentes:', nd)
    gb = con.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
    print('gols com autor: pacote', len(ler('gols.csv', commit)), 'banco', gb)


if r:
    compara_banco('')
    if COMMIT:
        compara_banco(COMMIT)
else:
    print('a competição não está no banco')

if SITE and os.path.exists(SITE):
    t = open(SITE, encoding='utf-8').read()
    if not t.startswith('window.DADOS_COMP'):
        print('=== site: devolve a página inicial (não está no site) ===')
    else:
        d = js(SITE)
        loc = f'painel/dados/{SLUG}.js'
        print('=== site x pacote atual ===', '(site igual ao painel local)' if os.path.exists(loc) and open(loc, encoding='utf-8').read() == t else '(site DIFERENTE do painel local)')
        pe = {x['temporada']: x for x in ler('edicoes.csv')}
        cl = {}
        for x in ler('classificacao_final.csv'):
            cl.setdefault(x['temporada'], []).append(x)
        nj = Counter(j['temporada'] for j in ler('partidas.csv') if j['gols_mandante'] != '')
        eds = {e['id']: e for e in d['EDS']}
        print('edições: pacote', len(pe), 'site', len(eds), '| só no pacote:', sorted(set(pe) - set(eds)), '| só no site:', sorted(set(eds) - set(pe)))
        edm = {}
        for e in d['ED']:
            edm[e['t'] if e.get('t') else (str(e['ano']) + (' ' + e['comp'] if e['comp'] else ''))] = e
        for t_, x in pe.items():
            e = eds.get(t_)
            if not e:
                continue
            cp = sorted(cl.get(t_, []), key=lambda y: int(y['posicao']))
            ps = [(y['clube'], y['posicao'], y['jogos'], y['vitorias'], y['empates'], y['derrotas'], y['gols_pro'], y['gols_contra']) for y in cp]
            st = [(y[0], str(y[1])) + tuple(s(v) for v in y[2:8]) for y in e['tab']]
            if [y[:2] for y in ps] != [y[:2] for y in st]:
                print('  ORDEM', t_, 'pacote', [y[:2] for y in ps][:8], '| site', [y[:2] for y in st][:8])
            else:
                difs = [(a, b) for a, b in zip(ps, st) if a[2:] != b[2:] and a[2] != '']
                if difs:
                    print('  NÚMEROS', t_, len(difs), difs[:3])
            if e['j'] != nj.get(t_, 0):
                print('  JOGOS', t_, 'pacote (com placar)', nj.get(t_, 0), 'site', e['j'])
            em = edm.get(t_)
            if em and ((em.get('campeao') or '') != x['campeao'] or (em.get('vice') or '') != x['vice']):
                print('  CAMPEÃO/VICE', t_, 'pacote', x['campeao'], x['vice'], '| site', em.get('campeao'), em.get('vice'))
