"""Revisão THA1: baixa o calendário completo (gesamtspielplan) do transfermarkt da Thai League 1 (código THA1), saison_id
2012 (= 2013) a 2018 (= 2019) e 2020 (= 2020/21) a 2025 (= 2025/26). Cache data/cache/revisao/THA1/tm_<saison>.html.
Uso (raiz): python -I revisao/THA1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/THA1')
from baixar import pegar
for s in list(range(2012, 2019)) + list(range(2020, 2026)):
    d = pegar(f'https://www.transfermarkt.com/thai-league/gesamtspielplan/wettbewerb/THA1/saison_id/{s}', f'tm_{s}.html')
    print(s, len(d) if d else None, d.decode('utf-8', 'replace').count('ergebnis-link') if d else None, flush=True)
