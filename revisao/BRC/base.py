"""Revisão BRC (4ª rodada): leitura comum de pacote, banco (só leitura) e painel.

Uso: python -I revisao/BRC/base.py  (na raiz do projeto) -> compara pacote x banco x painel das 4 competições.
"""
import csv, json, sqlite3, collections, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SLUGS = ['bra-al-1', 'bra-pa-1', 'bra-mt-1', 'bra-am-1']


def pacote(slug, arq):
    with open(os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote', arq), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def painel(slug):
    t = open(os.path.join(RAIZ, 'painel', 'dados', slug + '.js'), encoding='utf-8').read()
    i = t.index('=')
    return json.loads(t[i + 1:].strip().rstrip(';'))


def banco():
    return sqlite3.connect('file:' + os.path.join(RAIZ, 'db', 'futebol.db').replace('\\', '/') + '?mode=ro', uri=True)


def edicoes_banco(con, slug):
    q = '''select e.edicao_id, e.temporada, c1.nome, c2.nome, c3.nome, e.num_clubes, e.pontos_vitoria, e.oficial,
                  (select count(*) from partida p where p.edicao_id=e.edicao_id)
           from edicao e join competicao k on k.competicao_id=e.competicao_id
           left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id
           left join clube c3 on c3.clube_id=e.co_campeao_id
           where k.slug=? order by e.ano_inicio, e.temporada'''
    return con.execute(q, (slug,)).fetchall()


if __name__ == '__main__':
    con = banco()
    for slug in SLUGS:
        ed = pacote(slug, 'edicoes.csv')
        pt = pacote(slug, 'partidas.csv')
        cf = pacote(slug, 'classificacao_final.csv')
        pj = collections.Counter(p['temporada'] for p in pt)
        eb = edicoes_banco(con, slug)
        pn = painel(slug)
        print('==', slug, 'pacote: edições', len(ed), 'jogos', len(pt), '| banco: edições', len(eb),
              'jogos', sum(r[8] for r in eb), '| painel ED', len(pn['ED']), 'EDS', len(pn['EDS']),
              'jogos EDS', sum(len(e['jogos']) for e in pn['EDS']))
        bmap = {r[1]: r for r in eb}
        pmap = {str(e['id']): e for e in pn['EDS']}
        edmap = {str(e['ano']) + (e.get('comp') or ''): e for e in pn['ED']}
        dif = 0
        for e in ed:
            t = e['temporada']
            b = bmap.get(t)
            p = pmap.get(t)
            if not b:
                print('  falta no banco', t); dif += 1; continue
            if (b[2] or '') != e['campeao'] or (b[3] or '') != e['vice'] or (b[4] or '') != (e.get('co_campeao') or ''):
                print('  campeão/vice', t, 'pacote', e['campeao'], e['vice'], e.get('co_campeao'), 'banco', b[2:5]); dif += 1
            if b[8] != pj.get(t, 0):
                print('  jogos', t, 'pacote', pj.get(t, 0), 'banco', b[8]); dif += 1
            if p is None:
                print('  falta no painel', t); dif += 1; continue
            if len(p['jogos']) != pj.get(t, 0):
                print('  jogos painel', t, 'pacote', pj.get(t, 0), 'painel', len(p['jogos'])); dif += 1
            ep = edmap.get(t)
            if ep and (ep.get('campeao') != e['campeao'] or (ep.get('vice') or '') != e['vice']):
                print('  painel ED', t, ep.get('campeao'), ep.get('vice'), 'pacote', e['campeao'], e['vice']); dif += 1
        print('  diferenças:', dif)
