"""Revisão ZAM1 (cópia de revisao/LBY1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido, formato
Flashscore) da Super League da Zâmbia, 1999 a 2025-2026 (rótulos testados). Cache data/cache/revisao/ZAM1/sw_<rotulo>.html.
Uso (raiz): python -I revisao/ZAM1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/ZAM1')
from baixar import pegar

rots = [str(a) for a in range(1999, 2020)] + ['2019-2020', '2020-2021', '2021-2022', '2022-2023', '2023-2024', '2024-2025', '2025-2026']
for r in rots:
    d = pegar(f'https://int.soccerway.com/zambia/super-league-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
