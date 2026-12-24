"""Revisão do grupo de 24/12/2026 (adaptado de revisao/ATG1/wiki_tabelas.py): cada tabela {{#invoke:Sports table}} das
páginas de temporada da Wikipédia en no cache (data/cache/revisao/<PREFIXO>/wiki_en_*.json, pares página=temporada dados
na linha de comando) contra a campanha que os JOGOS do pacote dão em cada fase (V, E, D, GP, GC). A tabela casa com a
fase do pacote em que mais linhas batem. Clubes por nome sem acento e pelos nomes_fonte do clubes.csv. Só leitura.
Uso (raiz): python -I revisao/ARU1/wiki_tabelas.py <slug> <arquivo.json>=<temporada> [...]"""
import csv, json, re, sys, unicodedata
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = re.sub(r'\b(fc|f c|sc|sv|s v|football club|sports club|soccer club|cf)\b', ' ', s)
    return re.sub(r'[^a-z0-9]', '', s)


alias = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    alias[k(r['clube'])] = r['clube']
    for nf in r['nomes_fonte'].split('|'):
        if ':' in nf:
            alias.setdefault(k(nf.split(':')[1]), r['clube'])
camp = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0, 0]))   # (temporada, fase) -> clube -> V E D GP GC
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['gols_mandante'] == '':
        continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        x = camp[(j['temporada'], j['fase'])][c]
        x[0 if a > b else (1 if a == b else 2)] += 1
        x[3] += a; x[4] += b
tot = ig = 0
for par in sys.argv[2:]:
    arq, temp = par.split('=')
    d = json.load(open(arq, encoding='utf-8'))
    if 'parse' not in d:
        print(temp, 'sem página'); continue
    w = d['parse']['wikitext']['*']
    blocos = re.findall(r'\{\{#invoke:\s*[Ss]ports table.*?\n\}\}', w, flags=re.S)
    for b in blocos:
        b2 = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', b)
        nomes = {s: v.strip() for s, v in re.findall(r'\|\s*name_(\w+)\s*=\s*([^|\n<]+)', b2)}
        linhas = []
        for s, nome in nomes.items():
            g = lambda c: re.search(rf'\|\s*{c}_{s}\s*=\s*(-?\d+)', b)
            if g('win'):
                linhas.append((nome, tuple(int(g(c)[1]) if g(c) else None for c in ('win', 'draw', 'loss', 'gf', 'ga'))))
        if not linhas:
            continue
        fases = [f for (t, f) in camp if t == temp]
        melhor = max(fases, key=lambda f: sum(1 for n, ww in linhas if tuple(camp[(temp, f)].get(alias.get(k(n), ''), ())) == ww), default=None)
        n_ok = 0
        for nome, ww in linhas:
            c = alias.get(k(nome))
            pw = tuple(camp[(temp, melhor)].get(c, ())) if melhor else ()
            tot += 1
            if pw == ww:
                n_ok += 1; ig += 1
            else:
                print('   DIFERENTE', temp, melhor, nome, '->', c, 'pacote (jogos)', pw, 'wiki', ww)
        print(f'{temp}: tabela de {len(linhas)} linhas casada com "{melhor}": {n_ok} iguais')
print('TOTAL', S, 'linhas', tot, 'iguais', ig)
