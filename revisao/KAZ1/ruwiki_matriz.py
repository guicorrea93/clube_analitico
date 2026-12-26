"""Revisão KAZ1 (cópia de revisao/GEO1): matrizes de resultados (tabela de classificação com as colunas 1..N, ou tabela de resultados com as
siglas) das páginas de temporada da Wikipédia em russo, contra os jogos do pacote: placar e mando de cada par.
Linha = mandante (convenção das tabelas ru). Uso (raiz): python -I revisao/GEO1/ruwiki_matriz.py geo-1 1990 1991 ..."""
import csv, json, re, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/KAZ1')
import ruwiki_tabelas as R
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
part = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    part[j['temporada']].append(j)
cf = defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def matrizes(w):
    """devolve lista de (linhas=[(alvo, rot, [células])], n_colunas) das tabelas com colunas numéricas 1..N"""
    out = []
    for tb in re.findall(r'\{\|(.*?)\n\|\}', w, re.S):
        heads = []
        for l in tb.split('\n'):
            if l.startswith('!'):
                for x in re.split(r'!!|\|\|', l[1:]):
                    x = x.replace("'''", '')
                    if '|' in x and '[[' not in x:
                        x = x.split('|')[-1]
                    heads.append(R.limpa(x))
            elif l.startswith('|-') and heads:
                break
        nums = [k for k, h in enumerate(heads) if re.fullmatch(r'\d+', h)]
        if len(nums) < 6:
            continue
        linhas = []
        for lin in re.split(r'\n\|-[^\n]*', tb)[1:]:
            lin = lin.strip()
            if not lin.startswith('|'):
                continue
            cel = re.split(r'\|\||\n\|', lin[1:])
            cel = [re.sub(r'^\s*(?:(?:style|align|bgcolor|class|width|rowspan|colspan)\s*=\s*"?[^|"]*"?\s*)+\|(?!\|)', '', c) for c in cel]
            alvo = rot = None
            ic = None
            for k, c in enumerate(cel[:nums[0] + 1]):
                a, r = R.link(c)
                if a:
                    alvo, rot, ic = a, r, k
            if not alvo:
                continue
            # as células da matriz começam na coluna do "1"
            desloc = nums[0] - (ic + 1)
            vals = cel[ic + 1 + max(desloc, 0): ic + 1 + max(desloc, 0) + len(nums)]
            linhas.append((alvo, rot, [R.limpa(v) for v in vals]))
        if len(linhas) >= 6:
            out.append(linhas)
    return out


for t in sys.argv[2:]:
    try:
        w = json.load(open(f"data/cache/revisao/{pref}/ruwiki_{t.replace('/', '-')}.json", encoding='utf-8'))['parse']['wikitext']
    except Exception:
        print(f'## {t}: sem página'); continue
    mats = matrizes(w)
    if not mats:
        print(f'## {t}: sem matriz'); continue
    # mapa alvo -> chave pela tabela de classificação ru (números)
    tbs = R.tabelas(w)
    voto = defaultdict(Counter)
    for tb in tbs:
        for r in tb:
            for p in cf[t]:
                if (int(p['vitorias']), int(p['empates']), int(p['derrotas']), int(p['gols_pro']), int(p['gols_contra'])) == (r['v'], r['e'], r['d'], r['gp'], r['gc']):
                    voto[r['alvo']][p['clube']] += 1
    pj = [j for j in part[t] if j['gols_mandante'] != '']
    idx = defaultdict(list)
    for j in pj:
        idx[(j['mandante'], j['visitante'])].append(j)
    res = Counter(); exem = defaultdict(list)
    for m in mats:
        nomes = [voto[a].most_common(1)[0][0] if voto.get(a) else None for a, _, _ in m]
        for i, (a, rot, vals) in enumerate(m):
            for k, v in enumerate(vals):
                if k == i or k >= len(nomes) or not nomes[i] or not nomes[k]:
                    continue
                for sc in re.findall(r'(\d+)\s*[:\-–]\s*(\d+)', v):
                    g = (int(sc[0]), int(sc[1]))
                    M, V = nomes[i], nomes[k]
                    mesmo = [j for j in idx[(M, V)] if (int(j['gols_mandante']), int(j['gols_visitante'])) == g]
                    inv = [j for j in idx[(V, M)] if (int(j['gols_mandante']), int(j['gols_visitante'])) == (g[1], g[0])]
                    if mesmo:
                        res['igual (mando do pacote)'] += 1
                    elif inv:
                        res['mando invertido (ru = outro lado)'] += 1
                        exem['inv'].append(f'{M} {g[0]}-{g[1]} {V}')
                    else:
                        res['placar diferente'] += 1
                        outro = [f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" for j in idx[(M, V)] + idx[(V, M)]]
                        exem['dif'].append(f'ru {M} {g[0]}-{g[1]} {V} | pacote {outro}')
    print(f'## {t}: ' + ', '.join(f'{k} {v}' for k, v in res.items()))
    for e in exem['dif'][:15]:
        print('   ', e)
    for e in exem['inv'][:5]:
        print('    inv:', e)
