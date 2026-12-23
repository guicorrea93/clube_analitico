"""Revisão FIJC/NCLC/TAHC/SOLC (23/12/2026): varredura de COPA no PACOTE (só leitura).
Adaptada de revisao/LCA1/varredura_pacote.py (que é de liga) para mata-mata: vencedor de cada confronto (jogo único,
replay, ida e volta, pênaltis, W.O.), vencedor presente na fase seguinte, perdedor ausente, campeão/vice x final,
ordem da classificação pela fase alcançada (D-02), soma dos jogos x classificação, clube 2x no mesmo dia, datas.
Uso (raiz): python -I revisao/FIJC/varredura_copa.py <slug> [liga]   (liga = slug da 1ª divisão, para os clubes)"""
import csv, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
LIGA = sys.argv[2] if len(sys.argv) > 2 else None
P = f'data/coleta/{SLUG}/pacote/'


def ler(n, slug=SLUG):
    return list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))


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


def gi(x):
    return int(x) if x not in ('', None) else None


def vencedor_jogo(j):
    """vencedor de um jogo (ou None = empate / sem decisão)."""
    m, v = j['mandante'], j['visitante']
    re_ = j['resultado_especial']
    if re_ in ('abd', 'n/p'):
        return 'ANULADO'
    ob = j['observacao'] or ''
    if re_ in ('wo', 'awd'):
        for c in (m, v):
            if re.search(r'(vit[óo]ria (do|da|de) |dada ao |dada à |taça foi dada ao |vitória dada ao )' + re.escape(c), ob):
                return c
    gm, gv = gi(j['gols_mandante']), gi(j['gols_visitante'])
    pm, pv = gi(j['penaltis_mandante']), gi(j['penaltis_visitante'])
    if pm is not None and pv is not None:
        return m if pm > pv else v
    if gm is not None and gv is not None and gm != gv:
        return m if gm > gv else v
    if re_ in ('wo', 'awd'):
        return 'WO?'
    return None


def ordem_fase(f):
    return int(f['ordem'])


for e in eds:
    ano = e['temporada']
    camp, vice, co = e['campeao'], e['vice'], e.get('co_campeao', '')
    fs = sorted(fases[ano], key=ordem_fase)
    js = jogos[ano]
    ordem = {f['fase']: int(f['ordem']) for f in fs}
    fmt = {f['fase']: f['formato_serie'] for f in fs}
    crit = {f['fase']: f['criterio'] for f in fs}
    tipo = {f['fase']: f['tipo'] for f in fs}
    por_fase = defaultdict(list)
    for j in js:
        por_fase[j['fase']].append(j)
        if j['fase'] not in ordem:
            acha(ano, 'jogo com fase fora de fases.csv', j['fase'])
    # vencedores por confronto
    venc_fase = defaultdict(set)
    perd_fase = defaultdict(set)
    for fn, lista in por_fase.items():
        if tipo.get(fn) != 'mata_mata':
            continue
        pares = defaultdict(list)
        for j in sorted(lista, key=lambda j: (j['data'] or '9999', j['id'])):
            pares[frozenset((j['mandante'], j['visitante']))].append(j)
        for par, jj in pares.items():
            if len(par) == 1:
                continue
            a, b = sorted(par)
            validos = [j for j in jj if vencedor_jogo(j) != 'ANULADO']
            if fmt.get(fn) == 'ida_volta' and len(validos) == 2:
                ga = gb = 0; fora = {a: 0, b: 0}; ok = True
                for j in validos:
                    gm, gv = gi(j['gols_mandante']), gi(j['gols_visitante'])
                    if gm is None:
                        ok = False; break
                    if j['mandante'] == a:
                        ga += gm; gb += gv; fora[b] += gv
                    else:
                        gb += gm; ga += gv; fora[a] += gv
                if not ok:
                    w = vencedor_jogo(validos[-1])
                elif ga != gb:
                    w = a if ga > gb else b
                else:
                    last = validos[-1]
                    pm, pv = gi(last['penaltis_mandante']), gi(last['penaltis_visitante'])
                    if pm is not None:
                        w = last['mandante'] if pm > pv else last['visitante']
                    elif 'gols fora' in crit.get(fn, '') and fora[a] != fora[b]:
                        w = a if fora[a] > fora[b] else b
                    else:
                        w = None
                        acha(ano, 'ida e volta sem vencedor calculável', f"{fn}: {a} x {b} agregado {ga}-{gb}, fora {fora}")
            else:
                if len(validos) > 1 and fn.lower().startswith('final') is False and fmt.get(fn) != 'ida_volta':
                    pass
                w = vencedor_jogo(validos[-1]) if validos else None
                if len(validos) > 1:
                    for j in validos[:-1]:
                        if vencedor_jogo(j) not in (None,):
                            acha(ano, 'confronto com 2 jogos e o 1º já decidido', f"{fn}: {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} ({j['data']}) e depois outro jogo")
            if w in (None, 'WO?'):
                if w is None:
                    acha(ano, 'confronto sem vencedor no pacote', f"{fn}: {a} x {b} " + '; '.join(f"{j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']} pen {j['penaltis_mandante']}-{j['penaltis_visitante']}" for j in jj))
                else:
                    acha(ano, 'W.O. sem vencedor legível', f"{fn}: {a} x {b}")
                continue
            venc_fase[fn].add(w)
            perd_fase[fn].add(b if w == a else a)
    # encadeamento
    ko = [f['fase'] for f in fs if f['tipo'] == 'mata_mata' and por_fase[f['fase']] and '3º' not in f['fase']]
    for f1, f2 in zip(ko, ko[1:]):
        prox = {x for j in por_fase[f2] for x in (j['mandante'], j['visitante'])}
        for w in venc_fase[f1]:
            if w not in prox and not w.startswith('?'):
                acha(ano, 'vencedor não joga a fase seguinte', f"{w} venceu em '{f1}' e não está em '{f2}'")
        for l in perd_fase[f1]:
            if l in prox:
                acha(ano, 'perdedor joga a fase seguinte', f"{l} perdeu em '{f1}' e está em '{f2}'")
        # quem joga a fase seguinte sem ter jogado a anterior (entrada direta) — só informa se f1 tem muitos jogos
    # final
    fin = [f['fase'] for f in fs if f['fase'] == 'Final']
    if fin and por_fase['Final']:
        clf = {x for j in por_fase['Final'] for x in (j['mandante'], j['visitante'])}
        wf = venc_fase['Final']
        if camp and co:
            if clf != {camp, co}:
                acha(ano, 'final x co-campeões', f"final {sorted(clf)}; campeão {camp}, co {co}")
        elif camp:
            if camp not in wf:
                acha(ano, 'campeão não venceu a final', f"final {sorted(clf)} vencedor {sorted(wf)}; campeão {camp}")
            if vice and vice not in clf:
                acha(ano, 'vice não jogou a final', f"final {sorted(clf)}; vice {vice}")
        elif not camp and vice:
            acha(ano, 'vice sem campeão (D-31)', vice)
    elif camp and not js:
        pass
    # classificação
    tab = sorted(cf[ano], key=lambda r: int(r['posicao']))
    if not camp and tab:
        acha(ano, 'classificação em edição sem campeão (D-31)', f'{len(tab)} linhas')
    pos = {r['clube']: int(r['posicao']) for r in tab}
    jogaram = {x for j in js for x in (j['mandante'], j['visitante'])}
    if tab and js:
        if jogaram - set(pos):
            acha(ano, 'jogou e não está na classificação', ', '.join(sorted(jogaram - set(pos))))
        if set(pos) - jogaram:
            acha(ano, 'na classificação sem jogar', ', '.join(sorted(set(pos) - jogaram)))
    alc = {}
    for j in js:
        o = ordem.get(j['fase'], 0)
        if '3º' in j['fase']:
            o = max((ordem[x] for x in ordem if x == 'Semifinal'), default=o)
        for x in (j['mandante'], j['visitante']):
            alc[x] = max(alc.get(x, 0), o)
    for a_, b_ in zip(tab, tab[1:]):
        if a_['clube'] in alc and b_['clube'] in alc and alc[b_['clube']] > alc[a_['clube']]:
            acha(ano, 'classificação fora da fase alcançada (D-02)', f"{a_['posicao']}º {a_['clube']} ({a_['observacao']}) acima de {b_['posicao']}º {b_['clube']} ({b_['observacao']})")
    for r in tab:
        if r['clube'] in alc:
            fn = [k for k, v in ordem.items() if v == alc[r['clube']] and '3º' not in k]
            ob = (r['observacao'] or '').replace('alcançou: ', '')
            if fn and ob and ob.lower() != fn[0].lower():
                acha(ano, "'alcançou' x jogos", f"{r['clube']}: '{ob}' x '{fn[0]}'")
    sit = {r['clube']: r['situacao'] for r in tab}
    if tab:
        if camp and sit.get(camp) != 'campeao':
            acha(ano, 'campeão sem situacao campeao', f"{camp}: {sit.get(camp)}")
        if co and sit.get(co) != 'campeao':
            acha(ano, 'co-campeão sem situacao campeao', f"{co}: {sit.get(co)}")
        vs = [c for c, s in sit.items() if s == 'vice']
        if vice and vs != [vice]:
            acha(ano, 'vice da classificação x edição', f"{vs} x {vice}")
        if not vice and vs:
            acha(ano, 'vice na classificação sem vice na edição', f"{vs}")
        if camp and pos.get(camp) != 1:
            acha(ano, 'campeão não é 1º', f'{camp} {pos.get(camp)}º')
        if vice and pos.get(vice) != 2:
            acha(ano, 'vice não é 2º', f'{vice} {pos.get(vice)}º')
        t3 = [j for j in js if '3º' in j['fase']]
        if t3:
            w3 = vencedor_jogo(t3[-1])
            if w3 and w3 not in ('ANULADO', 'WO?') and pos.get(w3) != 3:
                acha(ano, 'vencedor do 3º lugar não é 3º', f'{w3} {pos.get(w3)}º')
        ps = [int(r['posicao']) for r in tab]
        if sorted(ps) != list(range(1, len(ps) + 1)):
            acha(ano, 'posições com buraco ou repetidas', str(ps))
        # soma dos jogos x classificação (só jogos com placar; W.O. sem gols contam V/D sem gols)
        if 'tabela publicada' not in (tab[0]['fonte'] or ''):
            soma = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
            for j in js:
                if j['resultado_especial'] in ('abd', 'n/p'):
                    continue
                m, v = j['mandante'], j['visitante']
                gm, gv = gi(j['gols_mandante']), gi(j['gols_visitante'])
                w = vencedor_jogo(j)
                for c, gp, gc in ((m, gm, gv), (v, gv, gm)):
                    s = soma[c]; s[0] += 1
                    if gp is not None:
                        s[4] += gp; s[5] += gc
                    if gp is not None and gp != gc:
                        s[1 if gp > gc else 3] += 1
                    elif gp is not None and gp == gc:
                        s[2] += 1
                    elif j['resultado_especial'] == 'emp':
                        s[2] += 1
                    else:
                        s[1 if w == c else 3] += 1
            for r in tab:
                if r['jogos'] == '':
                    continue
                s = soma[r['clube']]
                t = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
                if s != t:
                    acha(ano, 'classificação x soma dos jogos', f"{r['clube']}: tabela {t} x jogos {s}")
    # datas e jogos
    dup = Counter((j['data'], frozenset((j['mandante'], j['visitante']))) for j in js if j['data'])
    for (d, par), n in dup.items():
        if n > 1:
            acha(ano, 'jogo repetido (mesma data)', f'{sorted(par)} em {d} ({n}x)')
    dia = Counter((j['data'], x) for j in js if j['data'] for x in (j['mandante'], j['visitante']))
    for (d, x), n in dia.items():
        if n > 1:
            acha(ano, 'clube 2 jogos no mesmo dia', f'{x} em {d} ({n})')
    for j in js:
        if j['mandante'] == j['visitante']:
            acha(ano, 'clube contra ele mesmo', j['mandante'])
        if j['data'] and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', j['data']):
            acha(ano, 'data mal formada', j['data'])
        if j['data'] and not (int(e['ano_inicio']) <= int(j['data'][:4]) <= int(e['ano_fim'])):
            acha(ano, 'data fora dos anos da edição', f"{j['data']} {j['mandante']} x {j['visitante']}")
        if j['gols_mandante'] == '' and j['resultado_especial'] == '':
            acha(ano, 'jogo sem placar e sem resultado especial', f"{j['mandante']} x {j['visitante']}")
        if re.search(r'None', j['observacao'] or ''):
            acha(ano, "'None' na observação", j['observacao'][:80])
        if j['resultado_especial'] == 'wo' and 'sem placar conhecido' in (j['observacao'] or ''):
            acha(ano, "INFO 'wo' = vitória sem placar (bt/lt)", f"{j['fase']}: {j['mandante']} x {j['visitante']}")
    ini = []
    for f in fs:
        ds = sorted(j['data'] for j in por_fase[f['fase']] if j['data'])
        if ds:
            ini.append((f['fase'], ds[0], ds[-1]))
    for a_, b_ in zip(ini, ini[1:]):
        if b_[2] < a_[1]:
            acha(ano, 'fase fora de ordem (datas)', f"'{b_[0]}' ({b_[1]}..{b_[2]}) depois de '{a_[0]}' ({a_[1]}..{a_[2]})")
        elif b_[1] < a_[2] and '3º' not in b_[0]:
            acha(ano, 'INFO fase começa antes da anterior acabar', f"'{b_[0]}' {b_[1]} < fim de '{a_[0]}' {a_[2]}")

# clubes x 1ª divisão
if LIGA:
    cc = {r['clube']: r for r in ler('clubes.csv')}
    cl = {r['clube']: r for r in ler('clubes.csv', LIGA)}
    norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    cln = {norm(k): k for k in cl}
    for c, r in sorted(cc.items()):
        if c in cl:
            if (r['cidade'], r['regiao'], r['pais']) != (cl[c]['cidade'], cl[c]['regiao'], cl[c]['pais']):
                acha('-', 'clube com cidade/região diferente da liga', f"{c}: copa {r['cidade']}/{r['regiao']} x liga {cl[c]['cidade']}/{cl[c]['regiao']}")
        else:
            parecidos = [k for k in cl if norm(c) in norm(k) or norm(k) in norm(c)]
            acha('-', 'INFO clube só da copa', f"{c} ({r['cidade']}) parecidos na liga: {parecidos}")

for ano, tipo, txt in out:
    print(f'{SLUG}\t{ano}\t{tipo}\t{txt}')
print(Counter(t for _, t, _ in out), file=sys.stderr)
