"""Revisão IRQ1/JOR1 (30/12/2026): para cada placar do pacote que a coleta deixou diferente da Wikipédia/ogol (linha
"Diferenças:" de docs/coleta/<slug>.md), testa se o placar da outra fonte fecha a tabela publicada do pacote (classificacao_final)
dos dois clubes, quando o do pacote não fecha. Uso: python -I revisao/IRQ1/wiki_fecha.py <pasta> <slug>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P, SLUG = sys.argv[1].rstrip('/') + '/', sys.argv[2]
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
nf = defaultdict(set)
for f in ler('fases.csv'): nf[f['temporada']].add(f['fase'])
jogos = defaultdict(list)
for j in ler('partidas.csv'): jogos[j['temporada']].append(j)
cf = defaultdict(dict)
for r in ler('classificacao_final.csv'):
    if r['jogos']: cf[r['temporada']][r['clube']] = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
def tabela(js):
    tb = defaultdict(lambda: [0] * 6)
    for j in js:
        if j['gols_mandante'] == '': continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, p, q in ((j['mandante'], a, b), (j['visitante'], b, a)):
            r = tb[c]; r[0] += 1; r[4] += p; r[5] += q; r[1 if p > q else 2 if p == q else 3] += 1
    return tb
doc = open(f'docs/coleta/{SLUG}.md', encoding='utf-8').read()
temp = None
for lin in doc.splitlines():
    m = re.match(r'### (\S+)', lin)
    if m: temp = m.group(1)
    if not lin.startswith('- Diferenças:') or temp not in cf or len(nf[temp]) != 1: continue
    for d, a, x, y, b, fonte, p, q in re.findall(r'(None|\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?) \((Wikipédia|ogol) (\d+)-(\d+)\)', lin):
        a = a.split('; ')[-1]
        js = jogos[temp]
        alvo = [j for j in js if j['mandante'] == a and j['visitante'] == b and (j['data'] or 'None') == d and j['gols_mandante'] == x and j['gols_visitante'] == y]
        if len(alvo) != 1: print(f'{temp} {d} {a} {x}-{y} {b}: jogo não achado ({len(alvo)})'); continue
        t0 = tabela(js)
        ok0 = all(t0[c] == cf[temp].get(c) for c in (a, b))
        alt = [dict(j) for j in js]
        for j in alt:
            if j['id'] == alvo[0]['id']: j['gols_mandante'], j['gols_visitante'] = p, q
        t1 = tabela(alt)
        ok1 = all(t1[c] == cf[temp].get(c) for c in (a, b))
        if ok1 and not ok0:
            print(f'FECHA COM A OUTRA FONTE: {temp} {d} {a} {x}-{y} {b} ({fonte} {p}-{q}) id {alvo[0]["id"]}')
        elif not ok0 and not ok1:
            print(f'nenhum fecha: {temp} {d} {a} {x}-{y} {b} ({fonte} {p}-{q})')

# 2ª parte: troca TODOS os placares da outra fonte de uma temporada e conta as linhas da tabela que fecham, antes e depois
print('== troca de todos os placares da outra fonte, por temporada (linhas da tabela iguais: pacote -> com a outra fonte)')
temp = None
for lin in doc.splitlines():
    m = re.match(r'### (\S+)', lin)
    if m: temp = m.group(1)
    if not lin.startswith('- Diferenças:') or temp not in cf or len(nf[temp]) != 1: continue
    js = [dict(j) for j in jogos[temp]]
    n = 0
    for d, a, x, y, b, fonte, p, q in re.findall(r'(None|\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?) \((Wikipédia|ogol) (\d+)-(\d+)\)', lin):
        a = a.split('; ')[-1]
        for j in js:
            if j['mandante'] == a and j['visitante'] == b and (j['data'] or 'None') == d and j['gols_mandante'] == x and j['gols_visitante'] == y:
                j['gols_mandante'], j['gols_visitante'] = p, q; n += 1; break
    t0, t1 = tabela(jogos[temp]), tabela(js)
    c0 = sum(t0[c] == v for c, v in cf[temp].items()); c1 = sum(t1[c] == v for c, v in cf[temp].items())
    print(f'  {temp}: {n} trocas; {c0} -> {c1} de {len(cf[temp])}')
