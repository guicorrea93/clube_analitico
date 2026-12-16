"""Revisão SEN1 (cópia de revisao/BOT1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido, formato
Flashscore) da Ligue 1 do Senegal, 2010-2011 a 2025-2026 (rótulos do arquivo), e a classificação de 2014-2015.
Cache data/cache/revisao/SEN1/sw_<rotulo>.html. Uso (raiz): python -I revisao/SEN1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/SEN1')
from baixar import pegar

rots = [f'{a}-{a+1}' for a in range(2010, 2026) if a not in (2019, 2020)] + ['2019-2020', '2020-2021']
for r in rots:
    d = pegar(f'https://www.soccerway.com/senegal/ligue-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
d = pegar('https://www.soccerway.com/senegal/ligue-1-2014-2015/standings/', 'swtab_2014-2015.html')
print('tab', len(d) if d else None)
