# calcula V-E-D de cada clube numa edição (opcional fase) a partir dos jogos do pacote
import sys
from base import *
from collections import defaultdict
s, t = sys.argv[1], sys.argv[2]
fase = sys.argv[3] if len(sys.argv) > 3 else None
st = defaultdict(lambda: [0]*6)
for r in pac(s, 'partidas'):
    if r['temporada'] != t or (fase and r['fase'] != fase): continue
    if r['gols_mandante'] == '' : continue
    a, b = int(r['gols_mandante']), int(r['gols_visitante'])
    for c, x, y in ((r['mandante'], a, b), (r['visitante'], b, a)):
        s_ = st[c]; s_[0] += 1; s_[1] += x > y; s_[2] += x == y; s_[3] += x < y; s_[4] += x; s_[5] += y
for c, v in sorted(st.items(), key=lambda kv: -(2*kv[1][1]+kv[1][2])):
    print(c, v)
