"""Revisão QAT1 (26/12/2026): gols por jogador dos autores do transfermarkt no pacote da qat-1 (pasta extraída do commit
084313d39) x a lista dos 20 artilheiros do site da liga (qsl.qa, data/coleta/qat-1/qsl/arquivo_<fim>.json), 2011/12 a
2025/26 (a soma do jogador em todos os clubes da temporada). Nomes casados pelo clube e pela semelhança (difflib), ou pelo sobrenome.
Uso (raiz): python -I revisao/QAT1/autores_qsl.py <pasta do pacote>"""
import csv, difflib, json, re, sys, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/QAT1')
from comparar_enwiki import clube
P = sys.argv[1].rstrip('/') + '/'
js = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
soma = defaultdict(Counter)
soma_j = defaultdict(Counter)   # por jogador, todos os clubes (troca de clube no meio da temporada)
for g in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')):
    if g['fonte'] == 'transfermarkt' and g['tipo'] != 'contra':
        soma[js[g['partida_id']]['temporada']][(g['jogador'], g['clube'])] += 1
        soma_j[js[g['partida_id']]['temporada']][g['jogador']] += 1
norm = lambda s: re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
tot = Counter()
for fim in range(2012, 2027):
    t = f'{fim-1}/{str(fim)[2:]}'
    q = json.load(open(f'data/coleta/qat-1/qsl/arquivo_{fim}.json', encoding='utf-8'))['artilheiros']
    c = Counter(); difs = []
    for a in q:
        cl = clube(a['clube'])
        cand = [(k, v) for k, v in soma[t].items() if k[1] == cl]
        best = max(cand, key=lambda kv: difflib.SequenceMatcher(None, norm(kv[0][0]), norm(a['jogador'])).ratio(), default=None)
        r = difflib.SequenceMatcher(None, norm(best[0][0]), norm(a['jogador'])).ratio() if best else 0
        sob = best and (set(norm(a['jogador']).split()) & set(norm(best[0][0]).split()))
        if not best or (r < 0.6 and not sob):
            c['sem par'] += 1; difs.append((a['jogador'], cl, a['gols'], 'sem par no transfermarkt')); continue
        d = soma_j[t][best[0][0]] - a['gols']
        c['igual' if d == 0 else ('-1' if d == -1 else ('+1' if d == 1 else 'dif>1'))] += 1
        if d:
            difs.append((a['jogador'], cl, a['gols'], best[0][0], soma_j[t][best[0][0]]))
    print(t, dict(c))
    for x in difs:
        if len(x) == 5 and abs(x[4] - x[2]) > 1 or len(x) == 4:
            print('    ', x)
    tot.update(c)
print('total', dict(tot))
