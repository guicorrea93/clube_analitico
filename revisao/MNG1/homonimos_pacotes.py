"""Revisão MNG1 (02/01/2027): procura nos clubes.csv de todos os pacotes (data/coleta/*/pacote/) os nomes dos clubes
das ligas dadas que aparecem com outro país (homônimos que o painel juntaria pelo nome). Uso (raiz):
python -I revisao/MNG1/homonimos_pacotes.py mng-1 bhu-1 ..."""
import csv, glob, os, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
mine = set(sys.argv[1:])
m = defaultdict(set)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.normpath(f).split(os.sep)[2]
    for r in csv.DictReader(open(f, encoding='utf-8')):
        m[r.get('clube') or r.get('nome')].add((slug, r.get('pais')))
for k, v in sorted(m.items()):
    if {s for s, _ in v} & mine and len({p for _, p in v}) > 1:
        print(k, sorted(v))
