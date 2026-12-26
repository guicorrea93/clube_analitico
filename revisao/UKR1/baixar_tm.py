"""Revisão UKR1/BLR1: calendário no transfermarkt (gesamtspielplan). Uso (raiz): python -I revisao/UKR1/baixar_tm.py UKR1|WER1
UKR1: saison_id N = temporada N/N+1 (1991 = primavera de 1992). WER1: ver o 1º jogo de cada página.
Cache: data/cache/revisao/<GRUPO>/tm_<código>_<saison_id>.html"""
import sys, importlib
cod = sys.argv[1]
grupo = 'UKR1' if cod == 'UKR1' else 'BLR1'
sys.path.insert(0, f'revisao/{grupo}')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')
slug = 'premier-liga' if cod == 'UKR1' else 'vysheyshaya-liga'
for a in range(1991, 2026):
    r = baixar(f'tm_{cod}_{a}.html', f'https://www.transfermarkt.com/{slug}/gesamtspielplan/wettbewerb/{cod}/saison_id/{a}', minimo=5000)
    print(a, len(r) if r else None, flush=True)
