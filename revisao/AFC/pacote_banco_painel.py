"""Compara pacote x banco x painel (local e site) para as competições do grupo AFC.
python -I revisao/AFC/pacote_banco_painel.py"""
import csv, sqlite3, os, json, sys, urllib.request
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = ['tan-1', 'ang-1', 'cod-1', 'sdn-1', 'mli-1']
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
def lecsv(slug, nome):
    with open(os.path.join('data', 'coleta', slug, 'pacote', nome), encoding='utf-8') as f:
        return list(csv.DictReader(f))
def painel(slug):
    s = open(f'painel/dados/{slug}.js', encoding='utf-8').read()
    return json.loads(s[s.index('=')+1:].strip().rstrip(';'))
def site(slug):
    p = f'data/cache/revisao/AFC/site_{slug}.js'
    if not os.path.exists(p):
        import time; time.sleep(2)
        req = urllib.request.Request(f'https://clubeanalitico.pages.dev/dados/{slug}.js', headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
    s = open(p, encoding='utf-8').read()
    return json.loads(s[s.index('=')+1:].strip().rstrip(';'))
for slug in SLUGS:
    cid = db.execute('select competicao_id from competicao where slug=?', (slug,)).fetchone()[0]
    ed = lecsv(slug, 'edicoes.csv'); pa = lecsv(slug, 'partidas.csv'); cl = lecsv(slug, 'clubes.csv')
    nb_ed = db.execute('select count(*) from edicao where competicao_id=?', (cid,)).fetchone()[0]
    nb_j = db.execute('select count(*) from partida p join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
    nb_jp = db.execute('select count(*) from partida p join edicao e using(edicao_id) where e.competicao_id=? and gols_mandante is not null', (cid,)).fetchone()[0]
    pac_jp = sum(1 for p in pa if p['gols_mandante'] != '')
    P = painel(slug); S = site(slug)
    pj = sum(len(e['jogos']) for e in P['EDS']); sj = sum(len(e['jogos']) for e in S['EDS'])
    print(f"{slug}: edições pacote {len(ed)} banco {nb_ed} painel {len(P['EDS'])} site {len(S['EDS'])}; jogos pacote {len(pa)} (com placar {pac_jp}) banco {nb_j} (com placar {nb_jp}) painel {pj} site {sj}; clubes pacote {len(cl)}")
    print('   painel==site:', json.dumps(P, sort_keys=True) == json.dumps(S, sort_keys=True))
    pac = Counter((p['temporada'], p['data'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'], p['fase']) for p in pa)
    ban = Counter()
    for r in db.execute('''select e.temporada, coalesce(p.data,''), m.nome, v.nome, coalesce(p.gols_mandante,''), coalesce(p.gols_visitante,''), f.nome
        from partida p join edicao e using(edicao_id) join fase f using(fase_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
        where e.competicao_id=?''', (cid,)):
        ban[tuple(str(x) for x in r)] += 1
    print('   jogos só pacote', sum((pac-ban).values()), 'só banco', sum((ban-pac).values()), list(pac-ban)[:2], list(ban-pac)[:2])
    pc = Counter((c['temporada'], c['posicao'], c['clube'], c['jogos'], c['pontos']) for c in lecsv(slug, 'classificacao_final.csv'))
    bc = Counter()
    for r in db.execute('''select e.temporada, coalesce(c.posicao,''), k.nome, coalesce(c.jogos,''), coalesce(c.pontos,'') from classificacao_final c join edicao e using(edicao_id)
        join clube k using(clube_id) where e.competicao_id=?''', (cid,)):
        bc[tuple(str(x) for x in r)] += 1
    print('   classif só pacote', sum((pc-bc).values()), 'só banco', sum((bc-pc).values()), list(pc-bc)[:3], list(bc-pc)[:3])
    # campeão/vice pacote x painel
    camp = {e['temporada']: (e['campeao'], e['vice']) for e in ed}
    dif = []
    for e in P['ED']:
        t = e.get('t') or str(e['ano'])
    pe = {}
    for e in P['EDS']:
        pe[e['id']] = e
    for e in P['ED']:
        pass
    edp = {(str(e['ano']) if not e.get('t') else e['t']): (e.get('campeao') or '', e.get('vice') or '') for e in P['ED']}
    for t, (c, v) in camp.items():
        x = edp.get(t)
        if x is None or x[0] != c or (x[1] != v):
            dif.append((t, c, v, x))
    print('   campeão/vice pacote x painel diferentes:', dif[:10])
