"""Revisão AS24 (02/01/2027): pares de grafias do mesmo autor no mesmo clube e temporada que o PACOTE (extraído do commit)
não juntou (mesmas palavras em outra ordem, nome parecido > 0,85, nome de uma palavra contido no outro). Candidatos para
conferir um a um (há falsos positivos). Uso (raiz): python -I revisao/<P>/grafias.py <pasta do pacote>"""
import csv, sys, collections, difflib
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
js = {j['id']: j['temporada'] for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
d = collections.defaultdict(collections.Counter)
for g in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')):
    d[(g['clube'], js[g['partida_id']])][g['jogador']] += 1
n = 0
for (cl, t), c in sorted(d.items()):
    ns = sorted(c)
    for i, a in enumerate(ns):
        for b in ns[i + 1:]:
            A, B = a.lower().replace('.', ''), b.lower().replace('.', '')
            if not A.split() or not B.split(): continue
            if (sorted(A.split()) == sorted(B.split()) or difflib.SequenceMatcher(None, A, B).ratio() > 0.85
                    or (len(A.split()) == 1 and A in B.split()) or (len(B.split()) == 1 and B in A.split())):
                n += 1; print(f"{t}\t{cl}\t{a} ({c[a]})\t{b} ({c[b]})")
print('pares no mesmo clube e temporada:', n)
