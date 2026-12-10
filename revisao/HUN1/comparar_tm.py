"""Revisão HUN1: jogos do pacote hun-1 x calendário do transfermarkt (1980/81 a 2025/26, sem 1988/89 e 2000/01).
Uso (raiz): python -I revisao/HUN1/comparar_tm.py > SCRATCH/HUN1/comparar_tm.txt"""
import csv, glob, sys
from collections import defaultdict, Counter
from datetime import date

sys.path.insert(0, 'revisao/HUN1')
sys.stdout.reconfigure(encoding='utf-8')
import tm

MAPA = {'BFC Siófok': 'Siófok', 'Balmazújváros FC': 'Balmazújváros', 'Budafoki MTE': 'Budafok',
        'Budapesti Honvéd SE': 'Honvéd', 'Budapesti VSC - Zugló': 'BVSC', 'Békéscsaba 1912 Elöre SE': 'Békéscsaba',
        'Csepel FC': 'Csepel', 'Debreceni MVSC': 'Debrecen', 'Debreceni VSC': 'Debrecen', 'Diósgyőri FC': 'Diósgyőr',
        'Diósgyőri VTK': 'Diósgyőr', 'Dunaferr SE': 'Dunaújváros FC', 'Dunaújváros PASE': 'Dunaújváros PASE',
        'ETO FC': 'Győri ETO', 'ETO FC Győr ': 'Győri ETO', 'Eger SE': 'Eger SE', 'Egri FC': 'Egri FC',
        'FC Fehérvár': 'Videoton', 'FC Sopron (- 2008)': 'Sopron', 'Fehérvár FC': 'Videoton',
        'Fehérvár Parmalat FC': 'Videoton', 'Ferencvárosi TC': 'Ferencváros', 'Gyirmót FC Győr': 'Gyirmót',
        'Győri ETO FC': 'Győri ETO', 'Győri FC': 'Győri ETO', 'Gázszer FC': 'Gázszer',
        'III. Kerület TVE Budapest': 'III. Kerületi TVE', 'Kaposvári Rákóczi FC': 'Kaposvár',
        'Kazincbarcikai SC': 'Kazincbarcika', 'Kecskeméti TE': 'Kecskemét', 'Kispest–Honvéd FC': 'Honvéd',
        'Kisvárda FC': 'Kisvárda', 'Lombard FC Haladás': 'Haladás', 'Lombard Pápa FC': 'Pápa', 'MOL Vidi FC': 'Videoton',
        'MTK Budapest': 'MTK', 'MTK Hungária FC': 'MTK', 'MTK VM Budapest SE': 'MTK', 'Matáv FC Sopron': 'Sopron',
        'Mezőkövesd Zsóry FC': 'Mezőkövesd', 'Máv Előre SC': 'MÁV Előre', 'Nagykanizsai Olajbányász FC': 'Nagykanizsa',
        'Nagykanizsai Olajbányász SE': 'Nagykanizsa', 'Nyíregyháza Spartacus': 'Nyíregyháza', 'Paksi FC': 'Paks',
        'Parmalat FC': 'Videoton', 'Puskás Akadémia FC': 'Puskás Akadémia', 'Pécsi MFC': 'Pécsi MFC',
        'Pécsi Vasutas SK': 'PVSK', 'Rába ETO': 'Győri ETO', 'Rákospalotai EAC': 'REAC', 'Salgótarjáni BTC': 'Salgótarján',
        'Soproni FAC': 'SFAC Sopron', 'Stadler FC': 'Kiskőrös', 'Szeged FC': 'Szegedi EAC', 'Szeged LC': 'Szeged LC',
        'Szolnoki MÁV FC': 'Szolnoki MÁV', 'Szombathelyi Haladás': 'Haladás', 'Tatabányai SC ': 'Tatabánya',
        'Tisza Volán SC': 'Szegedi EAC', 'Tiszakécskei VSE': 'Tiszakécske', 'VLS Veszprém': 'Veszprém', 'Vasas FC': 'Vasas',
        'Vasas SC': 'Vasas', 'Videoton FC': 'Videoton', 'Videoton FC Fehérvár': 'Videoton', 'Videoton Fehérvár': 'Videoton',
        'Videoton SC': 'Videoton', 'Videoton-Waltham FC': 'Videoton', 'Volán SC': 'Volán', 'Vác FC': 'Vác',
        'Zalaegerszegi TE FC': 'Zalaegerszeg', 'Ózd FC': 'Ózd', 'Újpest FC': 'Újpest', 'Újpesti Dózsa SC': 'Újpest',
        'Újpesti TE': 'Újpest'}

pk = defaultdict(list)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/partidas.csv', encoding='utf-8')):
    pk[r['temporada']].append(r)


def dd(a, b):
    try:
        return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)
    except Exception:
        return 999


tot = Counter()
for f in sorted(glob.glob('data/cache/revisao/HUN1/tm_UNG1_*.html')):
    y = int(f[-9:-5])
    t = f'{y}/{str(y + 1)[2:]}'
    js = [j for j in tm.ler(f) if j['gm'] is not None]
    if len(js) < 100 or t not in pk:
        continue
    livres = list(pk[t])
    sem_mapa = {j['m'] for j in js if j['m'] not in MAPA} | {j['v'] for j in js if j['v'] not in MAPA}
    if sem_mapa:
        print(t, 'SEM MAPA', sem_mapa)
    c = Counter()
    linhas = []
    for j in js:
        m, v = MAPA.get(j['m']), MAPA.get(j['v'])
        cand = [r for r in livres if r['mandante'] == m and r['visitante'] == v]
        if cand:
            cand.sort(key=lambda r: (r['gols_mandante'] != str(j['gm']) or r['gols_visitante'] != str(j['gv']), dd(r['data'], j['data'])))
            r = cand[0]
            livres.remove(r)
            c['par'] += 1
            if (r['gols_mandante'], r['gols_visitante']) != (str(j['gm']), str(j['gv'])):
                c['placar diferente'] += 1
                linhas.append(f"  placar: {j['data']} {m} x {v}: pacote {r['gols_mandante']}-{r['gols_visitante']} ({r['resultado_especial'] or ''} {r['data']}) | tm {j['res']}")
            if r['data']:
                c['com data'] += 1
                if r['data'] != j['data']:
                    c['data diferente'] += 1
                    k = dd(r['data'], j['data'])
                    c['data dif 1 dia' if k == 1 else 'data dif >1 dia'] += 1
                    if k > 1:
                        linhas.append(f"  data: {m} x {v} {r['gols_mandante']}-{r['gols_visitante']}: pacote {r['data']} | tm {j['data']} (rodada tm {j['rodada']})")
        else:
            inv = [r for r in livres if r['mandante'] == v and r['visitante'] == m]
            c['sem par no pacote'] += 1
            linhas.append(f"  sem par: tm {j['data']} {m} x {v} {j['res']}; pacote invertido: {[(r['data'], r['gols_mandante'] + '-' + r['gols_visitante']) for r in inv]}")
    for r in livres:
        c['pacote sem tm'] += 1
        linhas.append(f"  só no pacote: {r['data']} {r['fase']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']}")
    tot.update(c)
    print(f'### {t} tm {len(js)} pacote {len(pk[t])} :: {dict(c)}')
    for l in linhas[:40]:
        print(l)
    if len(linhas) > 40:
        print(f'  ... +{len(linhas) - 40}')
print('TOTAL', dict(tot))
