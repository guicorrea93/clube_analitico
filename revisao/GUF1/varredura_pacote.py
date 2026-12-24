"""Revisão GUF1 (copiado de revisao/LCA1/varredura_pacote.py em 24/12/2026): varredura de tela (revisao/tela/varredura.py + datas_repetidas.py) adaptada para ler o PACOTE da guf-1
(lê o pacote). Só leitura. Uso (raiz): python -I revisao/GUF1/varredura_pacote.py [slug]"""
import csv, os, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1] if len(sys.argv) > 1 else 'guf-1'
P = f'data/coleta/{SLUG}/pacote/'
ING = re.compile(r"\b(round|stage|phase|group|relegation|playoffs?|first|second|third|fourth|fifth|sixth|final round|quarter|semi-?finals?\b(?!.*fase)|to \d)", re.I)


def ler(n):
    return list(csv.DictReader(open(P + n, encoding='utf-8')))


eds = ler('edicoes.csv')
fases = defaultdict(list)
for f in ler('fases.csv'):
    fases[f['temporada']].append(f)
jogos = defaultdict(list)
for j in ler('partidas.csv'):
    jogos[j['temporada']].append(j)
cf = defaultdict(list)
for r in ler('classificacao_final.csv'):
    cf[r['temporada']].append(r)
out = []


def acha(ano, tipo, txt):
    out.append((ano, tipo, txt))


for e in eds:
    ano = e['temporada']
    camp, vice = e['campeao'], e['vice']
    fs = sorted(fases[ano], key=lambda f: int(f['ordem']))
    js = jogos[ano]
    por_fase = defaultdict(list)
    for j in js:
        por_fase[j['fase']].append(j)
    tab = sorted(cf[ano], key=lambda r: int(r['posicao']))
    pos = {r['clube']: int(r['posicao']) for r in tab}
    top = [r['clube'] for r in tab[:4]]
    nomes_fase = {f['fase'] for f in fs}
    for fn in por_fase:
        if fn not in nomes_fase:
            acha(ano, 'jogo com fase fora de fases.csv', fn)
    for f in fs:
        fn, ft = f['fase'], f['tipo']
        if ING.search(fn) and not re.search(r"fase|final$|semifinal|quartas|oitavas", fn, re.I):
            acha(ano, 'fase em inglês', fn)
        gr = {j['grupo'] for j in por_fase[fn] if j['grupo']}
        if any(g.lower().startswith('grupo') for g in gr) and fn.lower().startswith('grupo'):
            acha(ano, "'Grupo Grupo'", f"{fn}: {sorted(gr)[:3]}")
        if not por_fase[fn]:
            acha(ano, 'fase sem jogos', fn)
    ini = []
    for f in fs:
        ds = [j['data'] for j in por_fase[f['fase']] if j['data']]
        if ds:
            ini.append((f['fase'], min(ds), max(ds)))
    for a, b in zip(ini, ini[1:]):
        if b[1] < a[1] and b[2] < a[2]:
            acha(ano, 'fase fora de ordem', f"'{b[0]}' ({b[1]}..{b[2]}) depois de '{a[0]}' ({a[1]}..{a[2]})")
    for f in fs:
        fn = f['fase']
        if re.fullmatch(r"(?i)\s*(grande\s+)?final(\s+.*)?", fn) and 'fase' not in fn.lower():
            cl = {x for j in por_fase[fn] for x in (j['mandante'], j['visitante'])}
            if len(por_fase[fn]) > 3 or len(cl) > 2:
                acha(ano, 'Final com jogos demais', f"'{fn}': {len(por_fase[fn])} jogos, {len(cl)} clubes")
            if len(cl) == 2 and (camp not in cl):
                acha(ano, 'pódio x final', f"'{fn}' = {sorted(cl)}; campeão {camp}, vice {vice}")
    for j in js:
        if j['mandante'] == j['visitante']:
            acha(ano, 'clube contra ele mesmo', f"{j['mandante']} {j['gols_mandante']}x{j['gols_visitante']}")
        if j['data'] and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', j['data']):
            acha(ano, 'data mal formada', j['data'])
        if j['data']:
            y = int(j['data'][:4])
            if not (int(e['ano_inicio']) <= y <= int(e['ano_fim'])):
                acha(ano, 'data fora dos anos da edição', f"{j['data']} {j['mandante']} x {j['visitante']}")
        if j['gols_mandante'] == '' and j['resultado_especial'] == '':
            acha(ano, 'jogo sem placar e sem resultado especial', f"{j['mandante']} x {j['visitante']}")
    dup = Counter((j['data'], j['mandante'], j['visitante']) for j in js if j['data'])
    for (d, m, v), n in dup.items():
        if n > 1:
            acha(ano, 'jogo repetido (mesma data)', f'{m} x {v} em {d} ({n}x)')
    dup2 = Counter((j['fase'], j['mandante'], j['visitante']) for j in js if j['fase'] not in ('Play-off de colocação',))
    for (fa, m, v), n in dup2.items():
        if n > 1 and 'nacional' not in fa:
            acha(ano, 'mesmo mando repetido na fase', f'{fa}: {m} x {v} ({n}x)')
    dia = Counter((j['data'], x) for j in js if j['data'] for x in (j['mandante'], j['visitante']))
    for (d, x), n in dia.items():
        if n > 1:
            acha(ano, 'clube 2 jogos no mesmo dia', f'{x} em {d} ({n})')
    jogaram = {x for j in js for x in (j['mandante'], j['visitante'])}
    noclass = set(pos)
    if jogaram - noclass:
        acha(ano, 'jogou e não está na classificação', ', '.join(sorted(jogaram - noclass)))
    if noclass - jogaram:
        acha(ano, 'na classificação sem jogar', ', '.join(sorted(noclass - jogaram)))
    if tab and camp and pos.get(camp) != 1:
        acha(ano, 'campeão não é 1º', f'{camp} em {pos.get(camp)}º')
    if tab and vice and pos.get(vice) != 2:
        acha(ano, 'vice não é 2º', f'{vice} em {pos.get(vice)}º')
    ps = [int(r['posicao']) for r in tab]
    if ps and len(set(ps)) != len(ps):
        acha(ano, 'posição repetida', str([p for p, n in Counter(ps).items() if n > 1]))
    if ps and sorted(ps) != list(range(1, len(ps) + 1)):
        acha(ano, 'posições com buraco', str(sorted(ps)))
    if e['num_clubes'] and int(e['num_clubes']) != len(tab):
        acha(ano, 'num_clubes x classificação', f"{e['num_clubes']} x {len(tab)}")
    # pontos coerentes com V/E/D e pontos por vitória
    pv = int(e['pontos_vitoria'] or 2)
    pe = int(e.get('pontos_empate') or 1)   # GUF1: pontuação 4-2-1 (pontos_empate e pontos_derrota do edicoes.csv)
    pd = int(e.get('pontos_derrota') or 0)
    if not e['pontos_vitoria']:
        continue   # pontuação desconhecida (anos antigos): não confere os pontos
    for r in tab:
        if r['vitorias'] == '' or r['pontos'] == '':
            continue   # linha sem campanha (só campeão/vice)
        v, em, d = int(r['vitorias']), int(r['empates']), int(r['derrotas'])
        if v + em + d != int(r['jogos']):
            acha(ano, 'V+E+D != jogos', f"{r['clube']} {r['jogos']} = {v}+{em}+{d}")
        calc = v * pv + em * pe + d * pd + int(r['ajuste_pontos'] or 0)
        if calc != int(r['pontos']):
            acha(ano, 'pontos != V*pv+E*pe+D*pd+ajuste', f"{r['clube']}: {v}*{pv}+{em}*{pe}+{d}*{pd}+{r['ajuste_pontos']} = {calc}, pontos {r['pontos']}")
        if int(r['pontos']) > (v + em + d) * pv:
            acha(ano, 'pontos acima do máximo possível', f"{r['clube']} {r['pontos']} pts em {r['jogos']} jogos")
    # ordem da tabela por pontos
    for a, b in zip(tab, tab[1:]):
        if a['pontos'] and b['pontos'] and int(b['pontos']) > int(a['pontos']) and a['situacao'] == b['situacao']:
            acha(ano, 'pontos fora de ordem', f"{a['posicao']}º {a['clube']} {a['pontos']} < {b['posicao']}º {b['clube']} {b['pontos']}")

for ano, tipo, txt in out:
    print(f'{SLUG}\t{ano}\t{tipo}\t{txt}')
print(Counter(t for _, t, _ in out), file=sys.stderr)
