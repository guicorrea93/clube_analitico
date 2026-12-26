"""Revisão QAT1 (26/12/2026): placares e mandos do pacote da qat-1 (pasta extraída do commit 084313d39) x as matrizes de
resultados da Wikipédia en ({{#invoke:Sports results}} / match_XXX_YYY; data/cache/revisao/QAT1/en_*.json). Em temporada de
turno e returno cada par mandante x visitante é um jogo só. Jogos "awd": a matriz pode dar o placar de campo.
Uso (raiz): python -I revisao/QAT1/comparar_matriz.py <pasta do pacote>"""
import csv, glob, json, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/QAT1')
from comparar_enwiki import clube
P = sys.argv[1].rstrip('/') + '/'
jogos = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Liga':
        jogos[(j['temporada'], j['mandante'], j['visitante'])].append(j)
tot = Counter()
for f in sorted(glob.glob('data/cache/revisao/QAT1/en_20*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if 'error' in d:
        continue
    w = re.sub(r'<!--.*?-->', '', d['parse']['wikitext']['*'], flags=re.S)
    t = f'{f[-12:-8]}/{f[-7:-5]}'
    ms = re.findall(r'\|\s*match_([A-Z]+)_([A-Z]+)\s*=\s*([^\n|]*)', w)
    if not ms:
        continue
    nomes = {}
    for c, x in re.findall(r'\|\s*name_([A-Z]+)\s*=\s*(\[\[[^\]]*\]\]|[^\n|]*)', w):
        nomes.setdefault(c, clube(x))
    c = Counter()
    for a, b, s in ms:
        m = re.search(r'(\d+)\s*[–-]\s*(\d+)', re.sub(r'\[\[[^|\]]*\|', '', s))
        if not m:
            continue
        gm, gv = m.group(1), m.group(2)
        k = (t, nomes.get(a, '?' + a), nomes.get(b, '?' + b))
        l = jogos.get(k, [])
        if len(l) != 1:
            c['par com %d jogos no pacote' % len(l)] += 1
            if len(l) == 0:
                print('  ', t, k[1], 'x', k[2], 'en', s.strip(), '| não está no pacote com esse mando')
            continue
        j = l[0]
        if (j['gols_mandante'], j['gols_visitante']) == (gm, gv):
            c['igual'] += 1
        elif j['resultado_especial'] == 'awd':
            c['awd (en dá o de campo)'] += 1
        else:
            c['diferente'] += 1
            print('  ', t, j['id'], j['data'], j['mandante'], j['gols_mandante'], '-', j['gols_visitante'], j['visitante'], '| en', s.strip()[:40], '| fonte', j['fonte'], '|', j['observacao'][:60])
    print(t, dict(c))
    tot.update(c)
print('total', dict(tot))
