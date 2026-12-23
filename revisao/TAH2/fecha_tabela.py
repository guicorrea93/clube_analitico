"""Revisão TAH2 (23/12/2026): soma os jogos do PACOTE da tah-2 por temporada e fase e compara com a tabela publicada do pacote
(RSSSF/FTF): J, V, E, D, GP, GC. "awd" conta como vitória com o placar dado; "n/p", "abd" ficam fora. Só leitura.
Uso (raiz): python -I revisao/TAH2/fecha_tabela.py [temporada ...]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/tah-2/pacote/'
QUAIS = set(sys.argv[1:])
jogos = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if not QUAIS or j['temporada'] in QUAIS]
pub = defaultdict(dict)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    if not QUAIS or r['temporada'] in QUAIS:
        pub[(r['temporada'], r['fase'], r['grupo'])][r['clube']] = r
calc = defaultdict(lambda: defaultdict(lambda: [0] * 6))
for j in jogos:
    if j['resultado_especial'] in ('n/p', 'abd') or j['gols_mandante'] == '':
        continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        r = calc[(j['temporada'], j['fase'], j['grupo'])][c]
        r[0] += 1; r[4] += a; r[5] += b
        r[1 if a > b else 2 if a == b else 3] += 1
tot = iguais = 0
for k, tab in sorted(pub.items()):
    if k not in calc:
        continue
    dif = []
    for c, r in tab.items():
        p = [int(r[x]) if r[x] != '' else None for x in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
        q = calc[k].get(c)
        tot += 1
        if q == p:
            iguais += 1
        else:
            dif.append(f'{c}: tabela {p} jogos {q}')
    print(k, f'{len(tab)} linhas', 'fecha' if not dif else '; '.join(dif))
print(f'{iguais} de {tot} linhas iguais', file=sys.stderr)
