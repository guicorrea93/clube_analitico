"""Revisão CHN1: tabela final (tabelle) do transfermarkt, CSL, saison_id 1993 a 2025 (= 1994 a 2026; 2002 a 2005 o transfermarkt
não tem). Cache data/cache/revisao/CHN1/tmtab_<saison>.html.  Uso (raiz): python -I revisao/CHN1/baixar_tm_tabela.py"""
import sys
sys.path.insert(0, 'revisao/CHN1')
from baixar import pegar
for s in list(range(1993, 2001)) + list(range(2005, 2026)):
    d = pegar(f'https://www.transfermarkt.com/chinese-super-league/tabelle/wettbewerb/CSL/saison_id/{s}', f'tmtab_{s}.html')
    print(s + 1, len(d) if d else None, flush=True)
