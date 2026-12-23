"""Revisão BRRN1/BRPB1 (23/12/2026): clubes do pacote x banco local (só leitura) x outros pacotes: (1) nome igual (sem
acento/caixa/pontuação, D-35) a clube de outra UF ou cidade em outro pacote; (2) nome parecido (sem o sufixo -UF);
(3) em que competições do banco o clube aparece. Uso (raiz): python -I revisao/BRRN1/clubes_cruzados.py <slug>"""
import csv, glob, re, sqlite3, sys, unicodedata, collections
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]


def n(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())


def base(s):
    return n(re.sub(r'\s*[-(].*$', '', s))


meus = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')))
outros = collections.defaultdict(set)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = f.replace(chr(92), '/').split('/')[2]
    if s == slug:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros[n(r['clube'])].add((s, r['clube'], r.get('regiao', ''), r.get('cidade', '')))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
comp = collections.defaultdict(set)
for nome, sl in con.execute('''select distinct c.nome, k.slug from partida p join edicao e on e.edicao_id=p.edicao_id
     join competicao k on k.competicao_id=e.competicao_id join clube c on c.clube_id in (p.mandante_id, p.visitante_id)
     where k.slug like 'bra-%' '''):
    comp[nome].add(sl)
bases = collections.defaultdict(set)
for k, v in outros.items():
    for x in v:
        bases[base(x[1])].add(x)
for r in meus:
    c = r['clube']
    iguais = [x for x in outros.get(n(c), set()) if (x[2], x[3]) != (r['regiao'], r['cidade'])]
    parecidos = [x for x in bases.get(base(c), set()) if n(x[1]) != n(c) and x[2] == r['regiao']]
    outras = sorted(comp.get(c, set()) - {slug})
    if iguais or parecidos or outras:
        print(f"{c} ({r['cidade']}) | banco: {', '.join(outras) or '-'}"
              + (f" | MESMO NOME noutra cidade/UF: {sorted(iguais)[:4]}" if iguais else '')
              + (f" | parecido na mesma UF: {sorted(parecidos)[:4]}" if parecidos else ''))
