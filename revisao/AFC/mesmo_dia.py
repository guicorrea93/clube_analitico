"""Lista, por competição, os jogos de clubes com 2+ jogos na mesma data (pacote), com fase, rodada, placar, fonte e observação.
python -I revisao/AFC/mesmo_dia.py <slug> [temporada]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]; tsel = sys.argv[2] if len(sys.argv) > 2 else None
pa = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
idx = defaultdict(list)
for p in pa:
    if not p['data'] or (tsel and p['temporada'] != tsel): continue
    idx[(p['temporada'], p['data'], p['mandante'])].append(p); idx[(p['temporada'], p['data'], p['visitante'])].append(p)
vistos = set()
for k, v in sorted(idx.items()):
    if len(v) < 2: continue
    for p in v:
        if p['id'] in vistos: continue
        vistos.add(p['id'])
        print(p['temporada'], p['data'], p['fase'], p['grupo'], 'r' + p['rodada'], p['mandante'], p['gols_mandante'] + '-' + p['gols_visitante'], p['visitante'], p['resultado_especial'], p['fonte'], p['fonte_id'], p['observacao'][:120], sep=' | ')
    print('--')
