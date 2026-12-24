"""Reconferência RC6/OC3 (24/12/2026): cópia de revisao/NZLC/varredura_copa.py (23/12), rodada no pacote atual e no de 80eeaa61.
revisao/tela/varredura.py, datas_repetidas.py e revisao/LCA1/varredura_pacote.py; copiado e reescrito, nada editado lá).
Procura: clube contra ele mesmo; "Final" com jogos/clubes demais; campeão/vice x vencedor/perdedor da final; clube em dois
confrontos diferentes na mesma fase; eliminado que volta numa fase seguinte; vencedor que some (1965+); fases fora de
ordem de data; data fora do ano; clube com 2 jogos no mesmo dia; jogo sem placar; classificação (campeão 1º, vice 2º,
posições, D-02: ordem pela fase alcançada, clubes que jogaram e não estão, "alcançou" x última fase jogada).
Só leitura. Uso (raiz): python -I revisao/NZLC/varredura_copa.py [pasta_do_pacote]"""
import csv, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1] if len(sys.argv) > 1 else 'data/coleta/nzl-copa/pacote/'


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


def vencedor(j):
    """vencedor do jogo (None = empate sem decisão no jogo)."""
    o = j['observacao']
    m = re.search(r"W\.O\. a favor do (.+?)(;|$)", o)
    if m:
        return m.group(1).strip()
    m = re.search(r"o (.+?) passou (nos escanteios|no cara ou coroa|no sorteio)", o)
    if m:
        return m.group(1).strip()
    if j['gols_mandante'] == '' or j['resultado_especial'] in ('abd', 'n/p'):
        return None
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    if gm == gv and j['penaltis_mandante']:
        gm, gv = int(j['penaltis_mandante']), int(j['penaltis_visitante'])
    return j['mandante'] if gm > gv else j['visitante'] if gv > gm else None


for e in eds:
    ano = e['temporada']
    camp, vice = e['campeao'], e['vice']
    fs = sorted(fases[ano], key=lambda f: int(f['ordem']))
    ordem = {f['fase']: int(f['ordem']) for f in fs}
    js = jogos[ano]
    por_fase = defaultdict(list)
    for j in js:
        por_fase[j['fase']].append(j)
        if j['fase'] not in ordem:
            acha(ano, 'jogo com fase fora de fases.csv', j['fase'])
        if j['mandante'] == j['visitante']:
            acha(ano, 'clube contra ele mesmo', f"{j['id']} {j['fase']}: {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']}")
        if j['data'] and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', j['data']):
            acha(ano, 'data mal formada', f"{j['id']} {j['data']}")
        if j['data'] and not (int(e['ano_inicio']) <= int(j['data'][:4]) <= int(e['ano_fim'] or e['ano_inicio'])):
            acha(ano, 'data fora dos anos da edição', f"{j['id']} {j['data']} {j['mandante']} x {j['visitante']}")
        if j['gols_mandante'] == '' and j['resultado_especial'] == '':
            acha(ano, 'jogo sem placar e sem resultado especial', f"{j['id']} {j['mandante']} x {j['visitante']}")
    # final
    fin = por_fase.get('Final', [])
    cl = {x for j in fin for x in (j['mandante'], j['visitante'])}
    if len(cl) > 2:
        acha(ano, 'Final com clubes demais', '; '.join(f"{j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" for j in fin))
    if fin and camp and len(cl) == 2:
        if len(fin) == 2 and ano in ('1986', '1987', '1988'):
            pass   # ida e volta: agregado (conferido à mão)
        else:
            v = vencedor(sorted(fin, key=lambda j: j['data'] or '9')[-1])
            if v != camp:
                acha(ano, 'campeão x vencedor da final', f'vencedor {v}; campeão {camp}')
        if vice and vice not in cl:
            acha(ano, 'vice não jogou a final', f'{vice}; final {sorted(cl)}')
    # clube em 2 confrontos diferentes na mesma fase
    for fn, lst in por_fase.items():
        adv = defaultdict(set)
        for j in lst:
            adv[j['mandante']].add(j['visitante']); adv[j['visitante']].add(j['mandante'])
        for c, a in adv.items():
            if len(a) > 1:
                acha(ano, 'clube em 2 confrontos na mesma fase', f"{fn}: {c} x {sorted(a)}")
    # eliminado que volta / vencedor que some
    elim = {}
    for fn in sorted(por_fase, key=lambda f: ordem.get(f, 99)):
        pares = defaultdict(list)
        for j in por_fase[fn]:
            pares[frozenset((j['mandante'], j['visitante']))].append(j)
        for p, lst in pares.items():
            ult = sorted(lst, key=lambda j: (j['data'] or '', j['id']))[-1]
            v = vencedor(ult)
            if fn == 'Final' or ano in ('1986', '1987', '1988') and fn == 'Final':
                continue
            if v is None:
                if 'nenhum passou' not in ult['observacao'] and len(p) == 2:
                    acha(ano, 'confronto sem vencedor', f"{fn}: {ult['id']} {ult['mandante']} {ult['gols_mandante']}-{ult['gols_visitante']} {ult['visitante']} | {ult['observacao'][:80]}")
                continue
            for x in p:
                if x != v:
                    elim.setdefault(x, (fn, ult['id']))
        for j in por_fase[fn]:
            for x in (j['mandante'], j['visitante']):
                if x in elim and ordem.get(elim[x][0], 0) < ordem.get(fn, 0):
                    acha(ano, 'eliminado volta em fase seguinte', f"{x}: eliminado em {elim[x][0]} ({elim[x][1]}), joga {fn} ({j['id']})")
    if int(ano) >= 1965:
        seq = [f['fase'] for f in fs]
        for a, b in zip(seq, seq[1:]):
            jogb = {x for j in por_fase[b] for x in (j['mandante'], j['visitante'])}
            pares = defaultdict(list)
            for j in por_fase[a]:
                pares[frozenset((j['mandante'], j['visitante']))].append(j)
            for p, lst in pares.items():
                v = vencedor(sorted(lst, key=lambda j: (j['data'] or '', j['id']))[-1])
                if v and v not in jogb and a != 'Final':
                    acha(ano, 'vencedor some na fase seguinte', f"{v} venceu em {a} ({lst[-1]['id']}) e não joga {b}")
    # datas por fase
    ini = [(f['fase'], min(ds), max(ds)) for f in fs if (ds := [j['data'] for j in por_fase[f['fase']] if j['data']])]
    for a, b in zip(ini, ini[1:]):
        if b[1] < a[1] and b[2] < a[2]:
            acha(ano, 'fase fora de ordem (datas)', f"'{b[0]}' ({b[1]}..{b[2]}) depois de '{a[0]}' ({a[1]}..{a[2]})")
    for f in fs:
        if f['fase'] in ('Final', 'Semifinal', 'Quartas de final'):
            for j in por_fase[f['fase']]:
                pass
    dia = Counter((j['data'], x) for j in js if j['data'] for x in (j['mandante'], j['visitante']))
    for (d, x), n in dia.items():
        if n > 1:
            acha(ano, 'clube 2 jogos no mesmo dia', f'{x} em {d} ({n})')
    dup = Counter((j['fase'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante']) for j in js)
    for k, n in dup.items():
        if n > 1:
            acha(ano, 'jogo repetido (igual)', str(k))
    # classificação
    tab = sorted(cf[ano], key=lambda r: int(r['posicao']))
    pos = {r['clube']: int(r['posicao']) for r in tab}
    jogaram = {x for j in js for x in (j['mandante'], j['visitante'])}
    if camp and pos.get(camp) != 1:
        acha(ano, 'campeão não é 1º', f'{camp} em {pos.get(camp)}')
    if vice and pos.get(vice) != 2:
        acha(ano, 'vice não é 2º', f'{vice} em {pos.get(vice)}')
    if not camp and tab:
        acha(ano, 'sem campeão com classificação (D-31)', f'{len(tab)} linhas')
    if camp and jogaram - set(pos):
        acha(ano, 'jogou e não está na classificação', ', '.join(sorted(jogaram - set(pos))))
    if set(pos) - jogaram:
        acha(ano, 'na classificação sem jogar', ', '.join(sorted(set(pos) - jogaram)))
    ps = [int(r['posicao']) for r in tab]
    if ps and sorted(ps) != list(range(1, len(ps) + 1)):
        acha(ano, 'posições repetidas ou com buraco', str([p for p, n in Counter(ps).items() if n > 1])[:80])
    ultima = {}
    for j in js:
        for x in (j['mandante'], j['visitante']):
            if ordem.get(j['fase'], 0) >= ordem.get(ultima.get(x, ''), 0):
                ultima[x] = j['fase']
    nivel = []
    for r in tab:
        m = re.search(r"alcançou: (.+)", r['observacao'])
        alc = m.group(1).strip() if m else ''
        u = ultima.get(r['clube'], '')
        if alc and u and alc.lower() != u.lower():
            acha(ano, "'alcançou' x última fase jogada", f"{r['clube']}: '{alc}' x '{u}'")
        nivel.append((ordem.get(u, 0), r['clube'], r['posicao']))
    for a, b in zip(nivel, nivel[1:]):
        if b[0] > a[0]:
            acha(ano, 'ordem fora da D-02 (fase alcançada)', f"{a[2]}º {a[1]} ({a[0]}) acima de {b[2]}º {b[1]} ({b[0]})")
    for r in tab:
        if r['vitorias'] and int(r['vitorias']) + int(r['empates']) + int(r['derrotas']) != int(r['jogos']):
            acha(ano, 'V+E+D != jogos', r['clube'])

for ano, tipo, txt in out:
    print(f'nzl-copa\t{ano}\t{tipo}\t{txt}')
print(Counter(t for _, t, _ in out), file=sys.stderr)
