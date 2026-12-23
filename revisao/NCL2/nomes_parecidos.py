"""Revisão NCL2/TAH2 (23/12/2026): nomes de clubes da 2ª parecidos com os da 1ª e da copa do país (mesma palavra principal,
nome diferente) e cidade/região diferentes para o mesmo nome. Só leitura.
Uso (raiz): python -I revisao/NCL2/nomes_parecidos.py ncl-2 ncl-1 ncl-copa"""
import csv, sys, re, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
D2, outros = sys.argv[1], sys.argv[2:]
GEN = {'as', 'fc', 'sc', 'cs', 'es', 'js', 'ac', 'us', 'usc', 'asc', 'rc', 'ca', 'sport', 'sports', 'de', 'du', 'la', 'le',
       'b', '2', 'aj', 'ass', 'club', 'olympique', 'entente', 'stade', 'union', 'atletico', 'jeunesse', 'ad'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return set(w for w in re.findall(r"[a-z0-9']+", s) if w not in GEN)


def ler(slug):
    return {r['clube']: r for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8'))}


c2 = ler(D2)
for o in outros:
    co = ler(o)
    for n, r in sorted(c2.items()):
        if n in co:
            a, b = (r.get('regiao'), r.get('cidade')), (co[n].get('regiao'), co[n].get('cidade'))
            if a != b:
                print(f'mesmo nome, região/cidade diferente: {n}: {D2} {a} x {o} {b}')
            continue
        for m in co:
            if norm(n) & norm(m):
                print(f'parecido: {D2} "{n}" ({r.get("cidade")}) x {o} "{m}" ({co[m].get("cidade")})')
