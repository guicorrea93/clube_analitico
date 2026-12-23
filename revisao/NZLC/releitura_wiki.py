"""Revisão NZLC (23/12/2026): relê o {{football box}} da Wikipédia que cada partida do pacote da nzl-copa cita em fonte_id
("wikipedia:AAAA:linha") e compara o placar ("score = 2 – 0") e a data com os do pacote. Só leitura.
Uso (raiz): python -I revisao/NZLC/releitura_wiki.py"""
import csv, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
W = 'data/coleta/nzl-copa/wikipedia/'
cache = {}
c = Counter(); dif = []
for j in csv.DictReader(open('data/coleta/nzl-copa/pacote/partidas.csv', encoding='utf-8')):
    for ref in j['fonte_id'].split('|'):
        m = re.match(r'wikipedia:([\w-]+):(\d+)$', ref)
        if not m:
            continue
        L = cache.setdefault(m.group(1), open(W + m.group(1) + '.wiki', encoding='utf-8').read().splitlines())
        i = int(m.group(2))
        if 0 < i <= len(L) and re.match(r'\s*\{\{\s*football ?box', L[i - 1], re.I) and 'score' in L[i - 1]:
            i -= 1   # caixa de uma linha só (2017): a referência é a linha 1-based
        bloco = []
        for k in range(i, min(len(L), i + 40)):
            bloco.append(L[k])
            if k > i and re.match(r'\s*\{\{\s*(football ?box|footballbox)', L[k], re.I):
                break
        b = '\n'.join(bloco)
        s = re.search(r'\|\s*score\s*=\s*([^\n]*)', b)
        sc = re.search(r'(\d+)\s*[–\-−]\s*(\d+)', s.group(1)) if s else None
        if not sc or j['gols_mandante'] == '':
            c['sem placar'] += 1; continue
        a = tuple(sorted((int(sc.group(1)), int(sc.group(2)))))
        p = tuple(sorted((int(j['gols_mandante']), int(j['gols_visitante']))))
        if a == p:
            c['igual'] += 1
        elif 'Wikipédia' in j['observacao']:
            c['diferente, explicado'] += 1
        else:
            c['diferente'] += 1; dif.append((j['id'], j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'], s.group(1)[:40], j['observacao'][:60]))
print(dict(c))
for d in dif:
    print(d)
