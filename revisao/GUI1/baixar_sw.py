"""Revisão GUI1 (cópia de revisao/CGO1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido,
formato Flashscore) da Ligue 1 da Guiné, de 2013-2014 a 2025-2026 (os rótulos da página de arquivo).
Cache em data/cache/revisao/GUI1/sw_<rotulo>.html. Uso (raiz): python -I revisao/GUI1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/GUI1')
from baixar import pegar

rots = [f'{a}-{a + 1}' for a in range(2013, 2026)]
for r in rots:
    d = pegar(f'https://www.soccerway.com/guinea/ligue-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
