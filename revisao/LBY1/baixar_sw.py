"""Revisão LBY1 (cópia de revisao/CIV1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido, formato
Flashscore) da Premier League líbia, de 2004-2005 a 2025-2026 (os rótulos que a própria página lista).
Cache em data/cache/revisao/LBY1/sw_<rotulo>.html. Uso (raiz): python -I revisao/LBY1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/LBY1')
from baixar import pegar

rots = ['2004-2005', '2005-2006', '2006-2007', '2007-2008', '2008-2009', '2009-2010', '2010-2011', '2013-2014', '2016',
        '2017-2018', '2018-2019', '2020-2021', '2021-2022', '2022-2023', '2023-2024', '2024-2025', '2025-2026']
for r in rots:
    d = pegar(f'https://int.soccerway.com/libya/premier-league-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
