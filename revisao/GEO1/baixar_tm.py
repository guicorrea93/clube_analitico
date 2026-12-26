"""Revisão GEO1: baixa do transfermarkt a tabela e o gesamtspielplan da Erovnuli Liga de 2017 a 2026 (saison_id = ano - 1;
o TM não tem a Umaglesi Liga antes de 2017). Uso (raiz): python -I revisao/GEO1/baixar_tm.py"""
import sys
sys.path.insert(0, 'revisao/GEO1')
from baixar import baixar
for ano in range(2017, 2027):
    for tipo in ('tabelle', 'gesamtspielplan'):
        t = baixar('GEO1', f'tm_{tipo}_{ano}.html', f'https://www.transfermarkt.com/erovnuli-liga/{tipo}/wettbewerb/GE1N/saison_id/{ano - 1}')
        print(ano, tipo, len(t), flush=True)
