"""Funções comuns da revisão EUB (tur-1, gre-1, cyp-1): lê pacote, banco (só leitura) e painel."""
import csv, json, sqlite3, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def pacote(slug, arq):
    with open(os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote', arq + '.csv'), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def painel(slug, local=True):
    p = os.path.join(RAIZ, 'painel', 'dados', slug + '.js')
    s = open(p, encoding='utf-8').read()
    return json.loads(s[s.index('=') + 1:].strip().rstrip(';'))


def banco():
    return sqlite3.connect('file:' + os.path.join(RAIZ, 'db', 'futebol.db') + '?mode=ro', uri=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    slug = sys.argv[1]
    ed = pacote(slug, 'edicoes')
    pa = {e['t']: e for e in painel(slug)['ED']}
    c = banco()
    q = c.execute("""select e.temporada, c1.nome, c2.nome, e.oficial from edicao e join competicao k using(competicao_id)
       left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id where k.slug=?""", (slug,))
    db = {r[0]: r for r in q}
    for e in ed:
        t = e['temporada']
        p = pa.get(t, {})
        d = db.get(t)
        marca = ''
        if (p.get('campeao') or '') != e['campeao'] or (p.get('vice') or '') != e['vice']:
            marca += ' PAINEL!=PACOTE'
        if d is None or (d[1] or '') != e['campeao'] or (d[2] or '') != e['vice']:
            marca += ' BANCO!=PACOTE'
        print(f"{t}\t{e['campeao']}\t{e['vice']}\t{e.get('co_campeao','')}\toficial={e.get('oficial','')}\tpainel={p.get('campeao','?')}/{p.get('vice','?')}{marca}")
