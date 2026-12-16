"""Revisão UZB1: calendário completo (gesamtspielplan) do transfermarkt da liga uzbeque (código UZ1). O saison_id N é a
temporada N+1 (liga de ano civil): 2003 = 2004 ... 2025 = 2026. Cache data/cache/revisao/UZB1/tm_<saison>.html.
Uso (raiz): python -I revisao/UZB1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/UZB1')
from baixar import pegar
for s in range(2003, 2026):
    d = pegar(f'https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/UZ1/saison_id/{s}', f'tm_{s}.html')
    print(s, len(d) if d else None, d.decode('utf-8', 'replace').count('spielbericht') if d else None, flush=True)
