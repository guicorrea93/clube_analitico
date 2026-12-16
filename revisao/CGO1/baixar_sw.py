"""Revisão CGO1 (cópia de revisao/LBY1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido,
formato Flashscore) da Ligue 1 do Congo (Brazzaville), de 2011 a 2025-2026 (os rótulos da página de arquivo).
Cache em data/cache/revisao/CGO1/sw_<rotulo>.html. Uso (raiz): python -I revisao/CGO1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/CGO1')
from baixar import pegar

rots = ['2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2018-2019', '2019-2020', '2020-2021', '2021-2022',
        '2022-2023', '2023-2024', '2024-2025', '2025-2026']
for r in rots:
    d = pegar(f'https://www.soccerway.com/republic-of-the-congo/ligue-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
