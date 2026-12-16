"""Revisão CRO1: compara o pacote da cro-1 com o arquivo oficial hnl.hr (jogos: placar, mando, data; tabelas finais).
Uso (raiz): python -I revisao/CRO1/comparar_hnl.py > revisao/CRO1/comparar_hnl.txt"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/CRO1')
sys.stdout.reconfigure(encoding='utf-8')
import hnl

NOME = {'Croatia': 'Dinamo Zagreb', 'HAŠK Građanski': 'Dinamo Zagreb', 'Dinamo': 'Dinamo Zagreb', 'Hajduk': 'Hajduk Split',
        'Zagreb': 'NK Zagreb', 'Inker': 'Inter Zaprešić', 'Inter-Zaprešić': 'Inter Zaprešić', 'Varteks': 'Varaždin',
        'Radnik': 'Radnik Velika Gorica', 'Primorac': 'Primorac Stobreč', 'Hrv. dragovoljac': 'Hrvatski Dragovoljac',
        'Mladost 127': 'Suhopolje', 'Zadarkomerc': 'Zadar', 'Vukovar 91': "Vukovar '91", 'Tšk': 'TŠK Topolovac',
        'Pula 1856': 'Istra 1961', 'Pula St. Češko': 'Istra 1961', 'Pula': 'Istra 1961', 'Lokomotiva': 'Lokomotiva Zagreb',
        'Split': 'RNK Split', 'Sl. Belupo': 'Slaven Belupo', 'Hrv. drag.': 'Hrvatski Dragovoljac'}


def nome(t, s):
    if s == 'Istra' and t >= '2004':
        return 'Istra 1961'
    if s == 'Varaždin' and t >= '2019':
        return 'Varaždin (2012)'
    return NOME.get(s, s)


def nome_tab(t, s):
    s = s.split(' (')[0].replace('*', '').strip()
    for k in list(NOME) + ['Istra', 'Varaždin']:
        if s.upper() == k.upper():
            return nome(t, k)
    import unicodedata
    return nome(t, s.title())


def dia(s):
    return date.fromisoformat(s)


if __name__ == '__main__':
    P = 'data/coleta/cro-1/pacote/'
    pj = defaultdict(list)
    for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
        pj[j['temporada']].append(j)
    cf = defaultdict(list)
    for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
        cf[r['temporada']].append(r)

    tot = Counter()
    for t in hnl.TEMPS:
        d = hnl.ler(t)
        hj = [dict(j, m=nome(t, j['m']), v=nome(t, j['v'])) for j in d['jogos'] if '"B"' not in j['fase']]
        livres = list(pj[t])
        print(f'===== {t}: hnl {len(hj)} jogos, pacote {len(livres)}')
        sem = []
        for h in hj:
            cands = [p for p in livres if p['mandante'] == h['m'] and p['visitante'] == h['v']]
            inv = False
            if not cands:
                cands = [p for p in livres if p['mandante'] == h['v'] and p['visitante'] == h['m']]
                inv = True
            if not cands:
                sem.append(h); continue
            try:
                p = min(cands, key=lambda p: abs((dia(p['data']) - dia(h['data'])).days))
            except Exception:
                p = cands[0]
            # se invertido, só aceita se o pacote não tem outro jogo no mesmo sentido mais perto
            livres.remove(p)
            tot['casados'] += 1
            gm, gv = (p['gols_mandante'], p['gols_visitante']) if not inv else (p['gols_visitante'], p['gols_mandante'])
            esp = p['resultado_especial']
            if inv:
                tot['mando'] += 1
                print(f"  MANDO  {h['data']} hnl {h['m']} {h['gm']}:{h['gv']} {h['v']} | pacote {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
            if (str(gm), str(gv)) != (h['gm'], h['gv']):
                tot['placar'] += 1
                print(f"  PLACAR {h['data']} {h['m']} x {h['v']}: hnl {h['gm']}:{h['gv']} | pacote {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {esp} ({p['data']}, {p['fonte']})")
            else:
                tot['placar_ok'] += 1
            try:
                dd = (dia(p['data']) - dia(h['data'])).days
            except Exception:
                dd = None
            if dd == 0:
                tot['data_ok'] += 1
            else:
                tot['data_dif'] += 1
                if dd is not None and abs(dd) == 1:
                    tot['data_1dia'] += 1
                print(f"  DATA   {h['m']} x {h['v']} ({h['rodada']}): hnl {h['data']} | pacote {p['data']} ({dd:+d} d)" if dd is not None else f"  DATA ? {h}")
        for h in sem:
            tot['sem_par'] += 1
            print(f"  SO_HNL {h['fase']} {h['rodada']} {h['data']} {h['m']} {h['gm']}:{h['gv']} {h['v']}")
        for p in livres:
            tot['so_pacote'] += 1
            print(f"  SO_PACOTE {p['fase']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['resultado_especial']}")
    print(tot)
