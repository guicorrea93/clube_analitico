"""Revisão GRN1 (24/12/2026): lê os resultados do soccerway (páginas .../grenada/premier-division-<temp>/results/, cache em
data/cache/revisao/GRN1/sw_<temp>_results.html; os dados vêm no "feed" embutido: AD = horário UTC, AE/AF = mandante/visitante,
AG/AH = gols) e compara com o pacote da grn-1 (casa por temporada + mandante + visitante; data local = UTC-4).
Só leitura. Uso (raiz): python -I revisao/GRN1/soccerway.py"""
import csv, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone, date
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/GRN1/'
ED = {'2007': '2007', '2010': '2010', '2023-2024': '2023/24', '2024-2025': '2024/25', 'atual': None}
MAPA = [('paradise', 'Paradise FC'), ('hurrican', 'Hurricanes FC'), ('hard rock', 'Hard Rock FC'), ('john', "St. John's Sports"),
        ('queens park|qpr', 'Queens Park Rangers'), ('gbss|grenada boys', 'GBSS'), ('fontenoy', 'Fontenoy United'),
        ('eagles', 'Eagles Super Strikers'), ('chantimelle', 'Chantimelle FC'), ('mount rich|mt\.? rich', 'Mount Rich SC'),
        ('boca', 'Boca Juniors (Granada)'), ('gouyave', 'Gouyave FC'), ('happy hill', 'Happy Hill SC'), ('five stars', 'Five Stars'),
        ('hampshire', 'New Hampshire United'), ('spartans', 'SAB Spartans'), ('marryshow|tamcc', 'TAMCC'), ('camerhogne', 'FC Camerhogne'),
        ('police', 'Police (Granada)'), ('south star', 'South Stars'), ('ball dogs', 'Ball Dogs'), ('willis', 'Willis Youths'),
        ('sunset', 'Sunsetters'), ('shamrock', 'Shamrock (Granada)'), ('north star', 'North Stars'), ('david', "St. David's United"),
        ('honved', 'Honved'), ('andrew|safl', 'SAFL'), ('springs', 'Springs'), ('morne', 'Morne Jaloux')]
def nome(s):
    for rx, n in MAPA:
        if re.search(rx, s.lower()): return n
    return '?' + s
pj = defaultdict(list)
for j in csv.DictReader(open('data/coleta/grn-1/pacote/partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], j['mandante'], j['visitante'])].append(j)
for arq, t in ED.items():
    h = open(C + f'sw_{arq}_results.html', encoding='utf-8', errors='replace').read()
    jogos, vistos = [], set()
    for b in h.split('~AA÷')[1:]:
        f = dict(re.findall(r'¬?([A-Z]{2,3})÷([^¬]*)', b))
        if 'AD' not in f or 'AE' not in f or b[:8] in vistos: continue
        vistos.add(b[:8])
        dt = datetime.fromtimestamp(int(f['AD']), timezone.utc) - timedelta(hours=4)
        jogos.append((dt.date().isoformat(), nome(f['AE']), nome(f['AF']), f.get('AG'), f.get('AH'), f['AE'], f['AF']))
    anos = Counter(j[0][:4] for j in jogos)
    if t is None:
        t = '2025'
    res = Counter(); out = []
    usados = set()
    for d, m, v, gm, gv, a, b in sorted(jogos):
        c = [j for j in pj[(t, m, v)] if j['id'] not in usados]; troc = False
        if not c:
            c = [j for j in pj[(t, v, m)] if j['id'] not in usados]; troc = True
        if not c:
            res['sem par'] += 1; out.append(('SEM PAR', d, a, b, gm, gv)); continue
        j = min(c, key=lambda j: abs((date.fromisoformat(j['data']) - date.fromisoformat(d)).days) if j['data'] else 999)
        usados.add(j['id']); res['casados'] += 1
        if troc: res['mando trocado'] += 1; gm, gv = gv, gm; out.append(('MANDO', d, j['mandante'], j['visitante']))
        dd = abs((date.fromisoformat(j['data']) - date.fromisoformat(d)).days) if j['data'] else None
        res['data igual' if dd == 0 else ('data ±1' if dd == 1 else ('sem data no pacote' if dd is None else 'data >1'))] += 1
        if dd is not None and dd > 1: out.append(('DATA', j['data'], d, dd, j['mandante'], j['visitante']))
        if dd is None: out.append(('SEM DATA NO PACOTE', d, j['mandante'], j['visitante'], j['observacao'][:70]))
        if j['gols_mandante'] == '' or gm in (None, ''):
            res['sem placar'] += 1; out.append(('SEM PLACAR', j['data'], j['mandante'], j['visitante'], f"pac {j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']}", f'sw {gm}-{gv}'))
        elif (j['gols_mandante'], j['gols_visitante']) == (gm, gv):
            res['placar igual'] += 1
        else:
            res['placar diferente'] += 1; out.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pac {j['gols_mandante']}-{j['gols_visitante']}", f'sw {gm}-{gv}', j['resultado_especial'], j['observacao'][:50]))
    print('==', arq, '->', t, 'soccerway', len(jogos), dict(anos), dict(res))
    for x in out: print('  ', *x, sep=' | ')
