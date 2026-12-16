"""Revisão MTN1 (cópia de revisao/GUI1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido,
formato Flashscore) da Ligue 1 (Super D1) da Mauritânia. Cache em data/cache/revisao/MTN1/sw_<rotulo>.html.
Uso (raiz): python -I revisao/MTN1/baixar_sw.py <rotulo> [...]   (ex.: 2018-2019, 2010)"""
import sys
sys.path.insert(0, 'revisao/MTN1')
from baixar import pegar

for r in sys.argv[1:]:
    d = pegar(f'https://www.soccerway.com/mauritania/ligue-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
