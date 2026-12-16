"""Revisão CRO1: pacote x transfermarkt (2004/05 a 2025/26): placar, mando e data; hnl.hr como 3ª opinião na data.
Uso (raiz): python -I revisao/CRO1/comparar_tm.py > revisao/CRO1/comparar_tm.txt"""
import csv, sys, unicodedata
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/CRO1'); sys.stdout.reconfigure(encoding='utf-8')
import tm, hnl
from comparar_hnl import nome as nome_hnl

TM = {'Slaven Belupo Koprivnica': 'Slaven Belupo', 'HNK Hajduk Split': 'Hajduk Split', 'NK Osijek': 'Osijek', 'HNK Rijeka': 'Rijeka',
      'GNK Dinamo Zagreb': 'Dinamo Zagreb', 'NK Istra 1961': 'Istra 1961', 'NK Pula 1856': 'Istra 1961', 'NK Lokomotiva Zagreb': 'Lokomotiva Zagreb',
      'NK Inter Zapresic': 'Inter Zaprešić', 'HNK Gorica': 'Gorica', 'NK Zagreb': 'NK Zagreb', 'NK Zadar': 'Zadar',
      'HNK Vukovar 1991': 'Vukovar 1991', 'NK Medjimurje Cakovec': 'Međimurje', 'NK Kamen Ingrad Velika': 'Kamen Ingrad',
      'NK Varteks Varazdin': 'Varaždin', 'NK Karlovac 1919': 'Karlovac', 'HNK Cibalia Vinkovci': 'Cibalia',
      'NK Hrvatski Dragovoljac': 'Hrvatski Dragovoljac', 'HNK Sibenik': 'Šibenik', 'RNK Split': 'RNK Split', 'NK Rudes': 'Rudeš', 'NK Pula Staro Cesko': 'Istra 1961', 'NK Croatia Sesvete': 'Croatia Sesvete',
      'NK Lucko': 'Lučko', 'NK Inker Zapresic': 'Inter Zaprešić', 'NK Varteks': 'Varaždin', 'NK Pula': 'Istra 1961', 'HNK Šibenik': 'Šibenik', 'NK Karlovac': 'Karlovac'}


def sem(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def nome(t, s):
    if s in TM:
        n = TM[s]
    else:
        n = s
    if n.startswith('NK Varazdin') or s == 'NK Varazdin':
        n = 'Varaždin (2012)' if t >= '2019' else 'Varaždin'
    return n


if __name__ == '__main__':
    P = 'data/coleta/cro-1/pacote/'
    pj = defaultdict(list)
    for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
        pj[j['temporada']].append(j)
    tot = Counter(); desconhecidos = Counter()
    for a in range(2004, 2026):
        t = f'{a}/{str(a+1)[2:]}'
        tj = tm.ler(f'data/cache/revisao/CRO1/tm_KR1_{a}.html')
        hj = [dict(j, m=nome_hnl(t, j['m']), v=nome_hnl(t, j['v'])) for j in hnl.ler(t)['jogos']]
        livres = list(pj[t])
        print(f'===== {t}: tm {len(tj)}, pacote {len(livres)}')
        for x in tj:
            m, v = nome(t, x['m']), nome(t, x['v'])
            cs = [p for p in livres if p['mandante'] == m and p['visitante'] == v]
            inv = False
            if not cs:
                cs = [p for p in livres if p['mandante'] == v and p['visitante'] == m]; inv = True
            if not cs:
                desconhecidos[(m, v)] += 1; print('  SO_TM', x); continue
            p = min(cs, key=lambda p: abs((date.fromisoformat(p['data']) - date.fromisoformat(x['data'])).days) if x['data'] else 0)
            livres.remove(p); tot['casados'] += 1
            pg = (p['gols_mandante'], p['gols_visitante']) if not inv else (p['gols_visitante'], p['gols_mandante'])
            if inv:
                tot['mando'] += 1
                print(f"  MANDO  tm {x['data']} {m} {x['res']} {v} | pacote {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
            if x['gm'] is None or (str(x['gm']), str(x['gv'])) != pg:
                tot['placar'] += 1
                print(f"  PLACAR tm {x['data']} {m} {x['res']} {v} | pacote {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['resultado_especial']} ({p['data']})")
            dd = (date.fromisoformat(p['data']) - date.fromisoformat(x['data'])).days if x['data'] else None
            if dd == 0:
                tot['data_ok'] += 1
            else:
                # hnl.hr para o mesmo jogo
                hs = [h for h in hj if h['m'] == p['mandante'] and h['v'] == p['visitante']]
                hd = min((h['data'] for h in hs), key=lambda d: abs((date.fromisoformat(d) - date.fromisoformat(p['data'])).days), default=None)
                k = 'data_1dia' if dd is not None and abs(dd) == 1 else 'data_outra'
                tot[k] += 1
                tot[k + ('_hnl=tm' if hd == x['data'] else '_hnl=pacote' if hd == p['data'] else '_hnl_outra')] += 1
                print(f"  DATA   {p['mandante']} x {p['visitante']}: pacote {p['data']} {p['hora']} | tm {x['data']} | hnl {hd} ({dd:+d} d)")
        for p in livres:
            tot['so_pacote'] += 1; print('  SO_PACOTE', p['data'], p['mandante'], p['visitante'])
    print(tot)
    print(desconhecidos)
