"""Amostra por década: transfermarkt x pacote (grupo AFB). Uso: python -I revisao/AFB/tm_lote.py > saída"""
import sys
sys.path.insert(0, 'revisao/AFB')
from tm import comparar
AMOSTRA = [
    ('rsa-1', 'SFA1', '1998', '1998/99'), ('rsa-1', 'SFA1', '2003', '2003/04'), ('rsa-1', 'SFA1', '2008', '2008/09'),
    ('rsa-1', 'SFA1', '2013', '2013/14'), ('rsa-1', 'SFA1', '2019', '2019/20'), ('rsa-1', 'SFA1', '2024', '2024/25'),
    ('nga-1', 'NPFL', '2008', '2008/09'), ('nga-1', 'NPFL', '2013', '2014'), ('nga-1', 'NPFL', '2016', '2017'),
    ('nga-1', 'NPFL', '2021', '2021/22'), ('nga-1', 'NPFL', '2024', '2024/25'),
    ('gha-1', 'GHPL', '2008', '2008/09'), ('gha-1', 'GHPL', '2016', '2016'), ('gha-1', 'GHPL', '2016', '2017'),
    ('gha-1', 'GHPL', '2021', '2021/22'), ('gha-1', 'GHPL', '2024', '2024/25'),
]
for a in AMOSTRA:
    try:
        comparar(*a)
    except Exception as e:
        print('ERRO', a, e)
