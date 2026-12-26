"""Revisão KAZ1: baixa do transfermarkt a tabela e o gesamtspielplan de cada temporada da kaz-1 (saison_id = ano - 1).
Uso (raiz): python -I revisao/KAZ1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/KAZ1')
from baixar import baixar
for ano in range(1992, 2027):
    s = ano - 1
    for tipo in ('tabelle', 'gesamtspielplan'):
        t = baixar('KAZ1', f'tm_{tipo}_{ano}.html', f'https://www.transfermarkt.com/premier-liga/{tipo}/wettbewerb/KAS1/saison_id/{s}')
        print(ano, tipo, len(t), flush=True)
