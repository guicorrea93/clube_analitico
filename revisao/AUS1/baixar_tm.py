"""Revisão AUS1: calendário completo (gesamtspielplan) do transfermarkt da A-League (código AUS1), saison_id 2005 (= 2005/06)
a 2025 (= 2025/26), e teste de temporadas da NSL (2000 a 2003). Cache data/cache/revisao/AUS1/tm_<saison>.html.
Uso (raiz): python -I revisao/AUS1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/AUS1')
from baixar import pegar
for s in list(range(2005, 2026)) + [2003, 2000]:
    d = pegar(f'https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/{s}', f'tm_{s}.html')
    print(s, len(d) if d else None, d.decode('utf-8', 'replace').count('spielbericht') if d else None, flush=True)
