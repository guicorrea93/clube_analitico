"""Revisão KUW1/OMA1 (30/12/2026): pares de grafias do mesmo jogador no mesmo clube e temporada (gols.csv do pacote
extraído do commit). Só leitura. Uso (raiz): python -I revisao/KUW1/variantes_nomes.py <pasta do pacote>"""
import csv, sys, difflib, collections, unicodedata, re
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'


def k(s):
    return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).replace('al ', 'al').strip()


js = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
por = collections.defaultdict(collections.Counter)
for g in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')):
    por[(js[g['partida_id']]['temporada'], g['clube'])][g['jogador']] += 1
n = 0
for (tp, cl), c in sorted(por.items()):
    ns = sorted(c)
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            a, b = k(ns[i]), k(ns[j])
            if a == b or difflib.SequenceMatcher(None, a, b).ratio() > 0.84 or (a.split()[-1:] == b.split()[-1:] and a.split()[:1] == b.split()[:1]):
                print(f'{tp} | {cl} | {ns[i]} ({c[ns[i]]}) | {ns[j]} ({c[ns[j]]})'); n += 1
print('total de pares', n)
