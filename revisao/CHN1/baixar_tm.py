"""Revisão CHN1: calendário completo (gesamtspielplan) do transfermarkt da Super League chinesa (código CSL); saison_id N = temporada
N+1 (calendário chinês). Baixa saison 1993 a 2025 (= 1994 a 2026). Cache data/cache/revisao/CHN1/tm_<saison>.html.
Uso (raiz): python -I revisao/CHN1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/CHN1')
from baixar import pegar
for s in range(1993, 2026):
    d = pegar(f'https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/{s}', f'tm_{s}.html')
    print(s + 1, len(d) if d else None, d.decode('utf-8', 'replace').count('spielbericht') if d else None, flush=True)
