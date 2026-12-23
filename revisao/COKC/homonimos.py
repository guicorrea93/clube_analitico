"""Revisão do grupo de copas da Oceania (23/12/2026): homônimos dos clubes das 5 copas em TODOS os pacotes (outro país).
Só leitura. Uso (raiz): python -I revisao/COKC/homonimos.py"""
import csv, glob, collections, os, sys
sys.stdout.reconfigure(encoding='utf-8')
idx = collections.defaultdict(set)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.normpath(f).split(os.sep)[2]
    try:
        for r in csv.DictReader(open(f, encoding='utf-8')):
            idx[r['clube']].add((r.get('pais', ''), slug))
    except Exception:
        pass
for s in ['cok-copa', 'sam-copa', 'asa-copa', 'tga-copa', 'tuv-copa']:
    for r in csv.DictReader(open(f'data/coleta/{s}/pacote/clubes.csv', encoding='utf-8')):
        ps = {p for p, _ in idx[r['clube']]}
        if len(ps) > 1:
            print(s, r['clube'], sorted(idx[r['clube']]))
print('fim')
