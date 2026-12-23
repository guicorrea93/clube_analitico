"""Revisão BRMA1/BRSE1 (23/12/2026): cada clube do pacote contra o banco (só leitura): o nome já existe? de que país/UF/cidade
e em quais competições? Nome parecido (sem sufixo/acentos) de outro clube? Também os pacotes de coleta ainda não carregados
(data/coleta/*/pacote/clubes.csv) com o mesmo nome. Uso (raiz): python -I revisao/BRMA1/clubes_banco.py bra-ma-1|bra-se-1"""
import csv, glob, re, sqlite3, sys, unicodedata
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
SLUG = sys.argv[1]
con = sqlite3.connect('file:' + str(RAIZ / 'db' / 'futebol.db').replace('\\', '/') + '?mode=ro', uri=True)
cols = [r[1] for r in con.execute('pragma table_info(clube)')]


def k(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'-[a-z]{2}\b|\(.*?\)', '', s)
    return re.sub(r'[^a-z]', '', s)


banco = {}
for row in con.execute('select * from clube'):
    d = dict(zip(cols, row))
    banco[d['nome']] = d
pais = {r[0]: r[1] for r in con.execute('select pais_id, nome from pais')}
comps = defaultdict(set)
for cid, slug in con.execute('''select distinct c.clube_id, k.slug from partida p join edicao e on e.edicao_id=p.edicao_id
                                 join competicao k on k.competicao_id=e.competicao_id
                                 join clube c on c.clube_id in (p.mandante_id, p.visitante_id)'''):
    comps[cid].add(slug)
por_chave = defaultdict(list)
for n, d in banco.items():
    por_chave[k(n)].append(n)
outros = defaultdict(list)
for f in glob.glob(str(RAIZ / 'data' / 'coleta' / '*' / 'pacote' / 'clubes.csv')):
    s = Path(f).parts[-3]
    if s == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros[r['clube']].append((s, r.get('cidade', ''), r.get('pais', '')))
for r in csv.DictReader(open(RAIZ / 'data' / 'coleta' / SLUG / 'pacote' / 'clubes.csv', encoding='utf-8')):
    n = r['clube']
    d = banco.get(n)
    lin = f"{n} [{r['cidade']}]"
    if d:
        lin += f" | NO BANCO: país {pais.get(d.get('pais_id'))} cidade {d.get('cidade')} comps {sorted(comps[d['clube_id']])}"
    else:
        lin += ' | novo no banco'
    par = [x for x in por_chave.get(k(n), []) if x != n]
    if par:
        lin += ' | PARECIDOS NO BANCO: ' + '; '.join(f"{x} ({pais.get(banco[x].get('pais_id'))}, {banco[x].get('cidade')}, {sorted(comps[banco[x]['clube_id']])[:4]})" for x in par)
    if outros.get(n):
        lin += ' | MESMO NOME EM OUTRO PACOTE: ' + '; '.join(f'{s} ({c}, {p})' for s, c, p in outros[n])
    print(lin)
