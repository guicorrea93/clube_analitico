"""Revisão DOM1: compara os jogos do pacote da dom-1 (LDF) com o calendário do transfermarkt (gesamtspielplan; DOM1 =
fase regular, DO1P = liguilla/fase final, DOMP = playoff), em data/cache/revisao/DOM1/tm_<cod>_<saison>.html.
O saison_id do transfermarkt é o ano anterior (2014 = LDF 2015; 2025 = 2025/26). A 2019 (Apertura/Clausura) não abriu.
Uso (raiz): python -I revisao/DOM1/comparar_tm.py > revisao/DOM1/comparar_tm.txt"""
import csv, os, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/DOM1')
import tm
from comparar_eswiki import nome
sys.stdout.reconfigure(encoding='utf-8')
J = list(csv.DictReader(open('data/coleta/dom-1/pacote/partidas.csv', encoding='utf-8')))
MAPA = {'2015': 2014, '2016': 2015, '2017': 2016, '2018': 2017, '2020': 2019, '2021': 2020, '2022': 2021, '2023': 2022,
        '2024': 2023, '2025/26': 2025}
# páginas que o transfermarkt redireciona para a temporada atual (não servem)
RUINS = {('DO1P', 2019)}


def dia(d):
    from datetime import date
    return date(int(d[:4]), int(d[5:7]), int(d[8:10])).toordinal()


tot = defaultdict(int)
casos = []
for t, s in MAPA.items():
    js = [j for j in J if j['temporada'] == t]
    clubes = sorted({x for j in js for x in (j['mandante'], j['visitante'])})
    tj = []
    for cod in ('DOM1', 'DO1P', 'DOMP'):
        arq = f'data/cache/revisao/DOM1/tm_{cod}_{s}.html'
        if (cod, s) in RUINS or not os.path.exists(arq):
            continue
        for x in tm.ler(arq):
            x['cod'] = cod
            tj.append(x)
    print(f'===== {t} (transfermarkt saison {s}): pacote {len(js)} jogos; transfermarkt {len(tj)}')
    usados = set()
    for x in tj:
        a, b = nome(x['m'], clubes), nome(x['v'], clubes)
        if not a or not b:
            print('  NOME?', x['m'], x['v']); continue
        cand = [j for j in js if {j['mandante'], j['visitante']} == {a, b} and id(j) not in usados and j['data']]
        cand = [j for j in cand if abs(dia(j['data']) - dia(x['data'])) <= 10] if x['data'] else cand
        if not cand:
            print(f'  SEM PAR NO PACOTE: {x["cod"]} {x["data"]} {a} {x["res"]} {b}'); tot['tm_sem_par'] += 1; continue
        j = min(cand, key=lambda j: abs(dia(j['data']) - dia(x['data'])))
        usados.add(id(j)); tot['casados'] += 1
        inv = j['mandante'] != a
        pl = (j['gols_mandante'], j['gols_visitante']) if not inv else (j['gols_visitante'], j['gols_mandante'])
        txt = f'{j["fase"]} {j["data"]} {j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]}'
        if inv:
            print(f'  MANDO: pacote {txt} | tm {x["data"]} {a} {x["res"]} {b}'); tot['mando'] += 1
            casos.append(('mando', t, j, x))
        if x['gm'] is not None and pl != (str(x['gm']), str(x['gv'])):
            print(f'  PLACAR: pacote {txt} ({j["resultado_especial"]} {j["observacao"][:40]}) | tm {x["data"]} {a} {x["res"]} {b}'); tot['placar'] += 1
            casos.append(('placar', t, j, x))
        elif j['data'] != x['data']:
            dd = dia(x['data']) - dia(j['data'])
            tot[f'data_{dd:+d}'] += 1
            if abs(dd) > 1:
                print(f'  DATA ({dd:+d}): pacote {txt} | tm {x["data"]}')
                casos.append(('data', t, j, x))
        else:
            tot['iguais'] += 1
    falt = [j for j in js if id(j) not in usados]
    tot['pacote_sem_par'] += len(falt)
    print(f'  jogos do pacote sem par no transfermarkt: {len(falt)} (' + ', '.join(sorted({j["fase"] for j in falt})) + ')')
print(dict(tot))
