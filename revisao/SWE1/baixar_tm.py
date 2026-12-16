"""Revisão SWE1: calendário da Allsvenskan no transfermarkt (gesamtspielplan SE1), saison_id 1924 a 2025.
saison_id N = temporada N/N+1 até 1957 (1957 = 1957/58); desde 1958, saison_id N = ano civil N+1 (1958 = 1959).
Uso (raiz): python -I revisao/SWE1/baixar_tm.py   Cache: data/cache/revisao/SWE1/tm_SE1_<saison_id>.html"""
import sys
sys.path.insert(0, 'revisao/SWE1')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')
for a in range(1924, 2026):
    r = baixar(f'tm_SE1_{a}.html', f'https://www.transfermarkt.com/allsvenskan/gesamtspielplan/wettbewerb/SE1/saison_id/{a}', minimo=5000)
    print(a, len(r) if r else None, flush=True)
