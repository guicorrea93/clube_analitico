"""RC6 EU3: rodada do pacote hun-1 x rodada do transfermarkt (jogo casado por temporada + mandante + visitante + placar).
Uso (raiz): python -I -B revisao/RC6/EU3/rodadas_tm.py > revisao/RC6/EU3/rodadas_tm.txt"""
import ast, csv, glob, re, sys
from collections import defaultdict

sys.path.insert(0, 'revisao/HUN1')
sys.stdout.reconfigure(encoding='utf-8')
import tm  # noqa: E402

src = open('revisao/HUN1/comparar_tm.py', encoding='utf-8').read()
MAPA = ast.literal_eval(re.search(r'MAPA = (\{.*?\})\n', src, re.S).group(1))
pk = defaultdict(list)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/partidas.csv', encoding='utf-8')):
    pk[r['temporada']].append(r)
tot = dif = 0
for f in sorted(glob.glob('data/cache/revisao/HUN1/tm_UNG1_*.html')):
    y = int(f[-9:-5])
    t = f'{y}/{str(y + 1)[2:]}'
    if t not in pk or y < 2000:
        continue
    idx = defaultdict(list)
    for r in pk[t]:
        idx[(r['mandante'], r['visitante'], r['gols_mandante'], r['gols_visitante'])].append(r)
    for j in tm.ler(f):
        if j['gm'] is None or not isinstance(j['rodada'], int):
            continue
        k = (MAPA.get(j['m'], j['m']), MAPA.get(j['v'], j['v']), str(j['gm']), str(j['gv']))
        rs = idx.get(k, [])
        if len(rs) != 1 or not rs[0]['rodada']:
            continue
        tot += 1
        if int(rs[0]['rodada']) != j['rodada']:
            dif += 1
            r = rs[0]
            print(f"{t} {r['data']} {r['fase']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}: "
                  f"pacote r{r['rodada']} | tm r{j['rodada']} ({j['data']})")
print('casados', tot, 'rodada diferente', dif)
