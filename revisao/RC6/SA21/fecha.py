# SA21: os jogos do ec0e20ca fecham com a classificação (arg-1 1930, chi-2 1967) e com a tabela da página (chi-1 1970 Nacional)?
# W.O. sem gols: vitória de quem a observação diz ("pontos para o X" / "vitória do X"), 0 gols.
import csv, io, subprocess, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
C = 'ec0e20ca'
def ler(slug, arq):
    return list(csv.DictReader(io.StringIO(subprocess.run(['git', 'show', f'{C}:data/coleta/{slug}/pacote/{arq}.csv'], capture_output=True, check=True).stdout.decode('utf-8'))))
def somar(P, temp, fases=None):
    s = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for r in P:
        if r['temporada'] != temp or (fases and r['fase'] not in fases): continue
        if r['gols_mandante'] == '':
            if r['resultado_especial'] == 'wo':
                m = re.search(r'(?:pontos para o|vitória do) ([^(;]+?)(?: \(|;)', r['observacao'])
                w = m.group(1).strip() if m else None
                for c in (r['mandante'], r['visitante']):
                    x = s[c]; x[0] += 1
                    if c == w: x[1] += 1
                    else: x[3] += 1
            continue
        gm, gv = int(r['gols_mandante']), int(r['gols_visitante'])
        for c, a, b in ((r['mandante'], gm, gv), (r['visitante'], gv, gm)):
            x = s[c]; x[0] += 1; x[1] += a > b; x[2] += a == b; x[3] += a < b; x[4] += a; x[5] += b
    return s
K = ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')
for slug, temp, fases in (('arg-1', '1930', None), ('chi-2', '1967', None)):
    P = ler(slug, 'partidas'); s = somar(P, temp, fases); n = 0
    for r in ler(slug, 'classificacao_final'):
        if r['temporada'] != temp: continue
        p = [int(r[k]) for k in K]; n += 1
        if s.get(r['clube']) != p: print(slug, temp, r['clube'], 'classificação', p, 'jogos', s.get(r['clube']))
    print(slug, temp, n, 'linhas conferidas')
P = ler('chi-1', 'partidas'); T = ler('chi-1', 'tabelas_publicadas')
for temp, fase in (('1970', 'Nacional'), ('1970', 'Metropolitano'), ('1970', 'Provincial'), ('1969', 'Metropolitano'), ('1969', 'Provincial'), ('1967', 'Fase única'), ('1970', 'Fase final'), ('1969', 'Fase final')):
    s = somar(P, temp, {fase}); n = 0
    for r in T:
        if r['temporada'] == temp and r['fase'] == fase:
            p = [int(r[k]) for k in K]; n += 1
            if s.get(r['clube']) != p: print('chi-1', temp, fase, r['grupo'], r['clube'], 'página', p, 'jogos', s.get(r['clube']))
    print('chi-1', temp, fase, n, 'linhas da página')
