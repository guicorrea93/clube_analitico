"""Revisão MAS1: baixa o calendário completo (gesamtspielplan) do transfermarkt da Malaysia Super League (código MYS1),
saison_id 2002 a 2025 (saison_id N = temporada N+1 até 2023; 2024 = 2024/25, 2025 = 2025/26).
Cache data/cache/revisao/MAS1/tm_<saison>.html. Uso (raiz): python -I revisao/MAS1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/MAS1')
from baixar import pegar
for s in range(2002, 2026):
    d = pegar(f'https://www.transfermarkt.com/malaysia-super-league/gesamtspielplan/wettbewerb/MYS1/saison_id/{s}', f'tm_{s}.html')
    print(s, len(d) if d else None, d.decode('utf-8', 'replace').count('spielbericht') if d else None, flush=True)
