"""Edições citadas nos achados do P2: ED, EDS (sem tab/jogos) e linhas da tabela dos clubes citados."""
import json
from comum import *

PEDIDOS = {
    'arg-1': ['2016', '2016/17', '1975', '1936', '1979', '2018/19', '2025'],
    'esp-1': ['1979/80', '2003/04', '2014/15', '1994/95', '1986/87', '1939/40', '1940/41'],
    'eng-1': ['1890/91', '1990/91', '1996/97', '2009/10', '2023/24', '1987/88'],
    'ita-1': ['2005/06', '1945/46'],
    'par-1': ['1917', '1991'],
    'arg-copa': ['1970'],
    'nor-1': ['1987'],
    'sui-1': ['1995/96', '2002/03'],
    'aut-1': ['1953/54', '1969/70', '2004/05'],
    'ned-1': ['1892/93', '1896/97', '2019/20', '1914/15', '1939/40'],
    'sco-1': ['1890/91', '2019/20'],
    'bel-1': ['2023/24', '2019/20', '2002/03', '2009/10', '2016/17'],
    'pol-1': ['1951'],
    'ang-1': ['2019/20'], 'cod-1': ['1969', '1970', '2022/23'], 'sdn-1': ['2022/23'], 'mli-1': ['2017', '1990/91'],
    'egy-1': ['1989/90', '2011/12', '2012/13', '1954/55', '1971/72', '1973/74'], 'tun-1': ['1951/52'], 'mar-1': ['1942/43'],
    'gha-1': ['2018', '2019/20'], 'nga-1': ['1995', '1998', '2018', '2019/20'],
    'jam-1': ['1978/79'], 'cuw-1': ['1923/24', '1939', '1946'], 'tri-1': ['1971'], 'sur-1': ['1941/42', '1955'],
}


def chave(e):
    return e.get('t') or str(e.get('ano'))


for slug, lst in PEDIDOS.items():
    d = dados(slug)
    print(f'########## {slug}: ED {len(d["ED"])} EDS {len(d["EDS"])} EDP {len(d["EDP"])}')
    for want in lst:
        for i, e in enumerate(d['EDS']):
            if e.get('id') == want or chave(e) == want or (want.isdigit() and e.get('ano') == int(want) and not e.get('t')):
                x = {k: v for k, v in e.items() if k not in ('tab', 'jogos', 'cor', 'grupos', 'mv', 'sp', 'art', 'artof', 'disputa', 'gol')}
                print(f'--- EDS[{i}] {json.dumps(x, ensure_ascii=False)[:900]}')
                print('    ED:', json.dumps(d['ED'][i], ensure_ascii=False)[:400])
                tab = e.get('tab') or []
                print('    tab[:4]:', json.dumps(tab[:4], ensure_ascii=False)[:500])
