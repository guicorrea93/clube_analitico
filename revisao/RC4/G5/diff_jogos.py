# diff dos jogos de uma edição: pacote antes (rev) x hoje, por fase e por jogo (mandante, visitante, placar)
import sys, subprocess, csv, io
from base import *
from collections import Counter
s, t, rev = sys.argv[1], sys.argv[2], sys.argv[3]
o = [r for r in csv.DictReader(io.StringIO(subprocess.run(['git','-C',RAIZ,'show',f'{rev}:data/coleta/{s}/pacote/partidas.csv'],capture_output=True).stdout.decode('utf-8'))) if r['temporada']==t]
n = [r for r in pac(s,'partidas') if r['temporada']==t]
print('fases antes', Counter(r['fase'] for r in o)); print('fases hoje ', Counter(r['fase'] for r in n))
k = lambda r: (r['mandante'], r['visitante'], r['gols_mandante'], r['gols_visitante'])
a = Counter(map(k,o)); b = Counter(map(k,n))
print('só antes', sum((a-b).values()), list((a-b))[:8]); print('só hoje', sum((b-a).values()), list((b-a))[:8])
print('fonte antes', Counter(r['fonte'] for r in o), 'hoje', Counter(r['fonte'] for r in n))
