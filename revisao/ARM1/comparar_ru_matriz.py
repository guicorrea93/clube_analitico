"""Revisão ARM1/AZE1/MDA1 (25/12/2026): compara os placares do PACOTE com as matrizes ("Результаты матчей") das
páginas de temporada da Wikipédia russa. Os nomes do ru viram os do pacote pelo alvo do link, casado pelas linhas da
tabela final (comparar_ru.py, pelos números). Compara, por par mandante x visitante, o conjunto de placares.
Uso (raiz): python -I revisao/ARM1/comparar_ru_matriz.py <slug> <PREFIXO> [temporada,...]"""
import csv, os, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
slug, P = sys.argv[1], sys.argv[2]
so = sys.argv[3].split(',') if len(sys.argv) > 3 else None
src = open('revisao/ARM1/comparar_ru.py', encoding='utf-8').read().split('def ler(n):')[0]
ns = {}
exec(src, ns)
linhas_ru, limpa = ns['linhas_ru'], ns['limpa']
PLACAR = re.compile(r'(\d+)\s*[:\-–]\s*(\d+)|([+\-–])\s*:\s*([+\-–])')


def matrizes(txt):
    """lista de jogos (alvo_mandante, alvo_visitante, 'g:g' ou '+:-')"""
    jogos = []
    for tab in re.findall(r'\{\|(.*?)\n\|\}', txt, re.S):
        if len(re.findall(r'\|\s*\d+:\d+', tab)) < 6:
            continue
        rows = []
        pedacos = re.split(r'\n\|-[^\n]*', tab)
        cab = pedacos[1] if len(pedacos) > 1 else ''
        ncab = 0 if re.search(r'\d+:\d+', cab) else len([x for x in re.findall(r"'''[^'\n]{1,6}'''|\[\[[^\]|]*\|[^\]]{1,5}\]\]", cab) if not re.fullmatch(r"'''\d{4}'''", x)])
        for lin in pedacos[1:]:
            mt = re.search(r'\[\[([^|\]]+)(?:\|[^\]]*)?\]\]', lin)
            corpo = lin[mt.end():] if mt else lin
            cels = re.split(r'\|\||\n\|', corpo)
            vals = []
            for c in cels:
                c = re.sub(r'^\s*[a-z\-]+\s*=\s*"?[^|"]*"?\s*(?:[a-z\-]+\s*=\s*"?[^|"]*"?\s*)*\|', '', c.strip(), flags=re.I)
                c = re.sub(r'<ref.*?</ref>|<ref[^>]*/>|\{\{[^{}]*\}\}', '', c, flags=re.S)
                ps = [m.group(0).replace(' ', '') for m in PLACAR.finditer(c)]
                vals.append(ps)
            if mt:
                rows.append([mt.group(1).strip(), vals])
            elif rows and any(vals):
                while vals and not vals[0]:
                    vals = vals[1:]
                rows[-1].append(vals)
        if len(rows) < 4:
            continue
        times = [r[0] for r in rows]
        n = len(times)
        k = 2 if ncab == 2 * n else 1
        if ncab and ncab != n * k:
            print('  matriz com', n, 'linhas e', ncab, 'colunas: ignorada', file=sys.stderr)
            continue
        for i, r in enumerate(rows):
            for vals in r[1:]:
                v = [x for x in vals]
                # tira células vazias do começo (posição etc.)
                while v and not v[0] and len(v) > n * k:
                    v.pop(0)
                if len(v) == n * k - k:
                    for _ in range(k):
                        v.insert(i * k, [])
                elif k == 2 and len(v) == 2 * n - 1:
                    v.insert(i * 2, [])
                v = v[:n * k]
                for jx, ps in enumerate(v):
                    if jx // k == i:
                        continue
                    for p in ps:
                        jogos.append((times[i], times[jx // k], p))
    return jogos


def ler(n):
    return list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))


cf = defaultdict(list)
for r in ler('classificacao_final.csv'):
    cf[r['temporada']].append(r)
tp = defaultdict(list)
for r in ler('tabelas_publicadas.csv'):
    tp[r['temporada']].append(r)
pj = defaultdict(list)
for j in ler('partidas.csv'):
    pj[j['temporada']].append(j)
tot = Counter()
for t in cf:
    if so and t not in so:
        continue
    a = t.split('/')
    suf = a[0] if len(a) == 1 else f'{a[0]}-{a[0][:2]}{a[1]}'
    f = f'data/cache/revisao/{P}/ru_s_{suf}.txt'
    if not os.path.exists(f):
        continue
    txt = open(f, encoding='utf-8').read()
    # mapa alvo -> clube do pacote, pelos números (classificação e tabelas publicadas)
    mapa = {}
    linhas = [(r['clube'], tuple(int(r[k]) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')))
              for r in cf[t] + tp[t] if r['jogos'] not in ('', '0')]
    for x in linhas_ru(txt):
        for c, k in linhas:
            if (x['v'], x['e'], x['d'], x['gp'], x['gc']) == k:
                mapa.setdefault(x['alvo'], c)
    jr = matrizes(txt)
    if not jr:
        print(slug, t, 'sem matriz no ru'); continue
    sem = {a for a, b, _ in jr if a not in mapa} | {b for a, b, _ in jr if b not in mapa}
    if sem:
        print(slug, t, 'alvos sem par:', sorted(sem))
    ru = defaultdict(Counter)
    for a, b, p in jr:
        if a in mapa and b in mapa:
            ru[(mapa[a], mapa[b])][p.replace('–', '-')] += 1
    pc = defaultdict(Counter)
    for j in pj[t]:
        if j['gols_mandante'] != '':
            p = f"{j['gols_mandante']}:{j['gols_visitante']}"
        else:
            p = '?'
        pc[(j['mandante'], j['visitante'])][p] += 1
    n = Counter()
    for par, c in ru.items():
        n['jogos ru'] += sum(c.values())
        cp = pc.get(par, Counter())
        com = c & cp
        n['iguais'] += sum(com.values())
        if c != cp:
            so_ru, so_pc = c - cp, cp - c
            # W.O. "+:-" do ru contra 3:0/0:3 do pacote
            if all(k in ('+:-', '-:+') for k in so_ru) and all(k in ('3:0', '0:3', '?') for k in so_pc):
                n['W.O.'] += sum(so_ru.values()); continue
            n['diferentes'] += sum(so_ru.values())
            print(slug, t, 'PLACAR', f'{par[0]} x {par[1]}', 'ru', dict(so_ru), 'pacote', dict(so_pc))
    print(slug, t, dict(n))
    tot.update(n)
print(slug, 'TOTAL', dict(tot))
