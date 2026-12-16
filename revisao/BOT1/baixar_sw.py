"""Revisão BOT1 (cópia de revisao/ZAM1/baixar_sw.py): baixa as páginas de resultados do Soccerway (feed embutido, formato
Flashscore) da Premier League de Botswana, 2005-2006 a 2025-2026 (rótulos testados). Cache data/cache/revisao/BOT1/sw_<rotulo>.html.
Uso (raiz): python -I revisao/BOT1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/BOT1')
from baixar import pegar

rots = [f'{a}-{a+1}' for a in range(2005, 2026) if a != 2020]
for r in rots:
    d = pegar(f'https://int.soccerway.com/botswana/premier-league-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
