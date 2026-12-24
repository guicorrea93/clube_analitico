"""Revisão GUF1 (24/12/2026): tabelas das páginas de temporada da Wikipédia fr ("Championnat de Guyane de football AAAA-AAAA", cache
data/cache/revisao/GUF1/wiki_fr_<ano>.json, modelo {{Foot classement|pos|clube|pts|J|V|E|D|GP|GC}}) contra a classificacao_final.csv
do pacote. Só leitura. Uso (raiz): python -I revisao/GUF1/wiki_fr_tabelas.py"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/guf-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
APEL = {'etoiledematoury': 'AS Etoile Matoury', 'cscayenne': 'CSC de Cayenne', 'asgrandsanti': 'ASU Grand Santi', 'usdematoury': 'US Matoury'}
def acha(nome, clubes):
    n = k(nome)
    for a, c in APEL.items():
        if a in n and c in clubes:
            return c
    for c in clubes:
        kc = k(c)
        if kc == n or kc in n or n in kc:
            return c
    pal = [p for p in re.split(r'\W+', unicodedata.normalize('NFKD', nome).encode('ascii', 'ignore').decode()) if len(p) > 3 and p.lower() not in ('club', 'sportif', 'culturel', 'association', 'sportive', 'culturelle', 'union', 'football')]
    for c in clubes:
        if pal and k(pal[-1]) in k(c):
            return c
    return None
tot = [0, 0]
for f in sorted(glob.glob('data/cache/revisao/GUF1/wiki_fr_20*.json')):
    y = int(re.search(r'(\d{4})', f).group(1))
    t = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    temp = f'{y}/{(y + 1) % 100:02d}'
    pac = cf[temp]
    clubes = [r['clube'] for r in pac]
    ok = 0; n = 0
    for m in re.finditer(r'\{\{Foot classement\|(\d+)\|(.*?)\|(-?\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)', t):
        pos, nome = int(m[1]), re.sub(r'\{\{[^}]*\}\}', '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', m[2])).strip()
        pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[2:])
        c = acha(nome, clubes)
        r = next((r for r in pac if r['clube'] == c), None)
        n += 1
        wi = (pos, j, v, e, d, gp, gc, pts)
        pr = tuple(int(r[x]) if r[x] not in ('', None) else None for x in ('posicao', 'jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')) if r else None
        if pr == wi:
            ok += 1
        else:
            print('   ', temp, nome, '->', c, '| wiki', wi, '| pacote', pr)
    tot[0] += ok; tot[1] += n
    print(temp, f'linhas iguais {ok}/{n} (pacote {len(pac)})')
print('TOTAL', tot)
