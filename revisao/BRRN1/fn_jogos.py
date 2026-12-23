"""Revisão BRRN1/BRPB1 (23/12/2026; leitura copiada de revisao/BRB/fn_jogos.py): baixa do Futebol Nacional as edições
da amostra (por década) do Potiguar e do Paraibano e lê os jogos. Grava revisao/<P>/fn_jogos.json.
Uso (raiz): python -I revisao/BRRN1/fn_jogos.py"""
import json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util
spec = importlib.util.spec_from_file_location('fnb', str(Path(__file__).resolve().parents[1] / 'BRB' / 'fn_jogos.py'))
fnb = importlib.util.module_from_spec(spec)
sys.modules['baixar'] = __import__('baixar')   # o baixar.py daqui (cache BRRN1/BRPB1)
spec.loader.exec_module(fnb)
import baixar as bx

RAIZ = Path(__file__).resolve().parents[2]
AMOSTRA = {
    ('RN', 'BRRN1'): ['1919', '1928', '1933', '1935', '1936', '1937', '1938', '1939', '1940', '1944', '1946', '1949', '1953',
                      '1957', '1962', '1966', '1971', '1975', '1979', '1983', '1987', '1991', '1994', '1997', '1999', '2002',
                      '2003', '2007', '2011', '2014', '2016', '2019', '2022',
                      '1980', '1982', '1984', '1986', '1988', '1990', '1992', '1993', '1995', '1996', '1998', '2000', '2001',
                      '2004', '2005', '2006', '2008', '2009', '2010', '2012', '2013', '2015'],
    ('PB', 'BRPB1'): ['1919', '1920', '1921', '1923', '1924', '1925', '1926', '1927', '1928', '1933', '1936', '1943', '1946',
                      '1950', '1954', '1957', '1960', '1966', '1970', '1974', '1976', '1977', '1980', '1984', '1987', '1990',
                      '1995', '1998', '2001', '2003', '2008', '2012', '2016', '2019', '2023',
                      '1982', '1986', '1989', '1991', '1994', '1996', '1997', '1999', '2000', '2002', '2004', '2005', '2006',
                      '2007', '2009', '2010', '2011', '2013', '2014', '2015'],
}
res = json.load(open(RAIZ / 'revisao' / 'BRRN1' / 'fn_resumo.json', encoding='utf-8'))
for (uf, P), anos in AMOSTRA.items():
    bx.CACHE = RAIZ / 'data' / 'cache' / 'revisao' / P
    cod = {r['temporada']: r['code'] for r in res[uf]['linhas']}
    saida = {}
    for a in anos:
        if not cod.get(a):
            print('sem código', uf, a); continue
        url = fnb.URL.format(code=cod[a])
        arq, s = bx.baixar(url)
        if not arq:
            print('falhou', uf, a, s); continue
        info = fnb.ler(arq.read_bytes().decode('latin-1'))
        info['url'] = url
        saida[a] = info
        print(uf, a, s, len(info['jogos']), info['jogos_registrados'], flush=True)
    json.dump(saida, open(RAIZ / 'revisao' / P / 'fn_jogos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
