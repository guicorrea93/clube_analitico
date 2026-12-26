"""Compara a classificação final do pacote com as tabelas da Wikipédia russa.
Uso: python -I revisao/URS1/comparar_tabelas.py urs-1|rus-1  (saída em stdout)"""
import csv, json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
from ru_tabelas import tabelas
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = 'URS1' if slug == 'urs-1' else 'RUS1'
tit = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', P, 'titulos_ruwiki.json'), encoding='utf-8'))
ed = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8')))
cf = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')))
temps = [e['temporada'] for e in ed]
if slug == 'urs-1':
    tit = [t for t in tit if t[0] >= '1936']
mapa_t = {}
for (rot, t), temp in zip(tit, temps):
    mapa_t[temp] = t
if len(tit) != len(temps):
    print('AVISO: títulos', len(tit), 'temporadas', len(temps))
pac = collections.defaultdict(list)
for r in cf:
    pac[r['temporada']].append(r)


def chave(r):
    return (int(r['jogos']), int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']))


ru = {}
for temp in temps:
    w = wikitext(P, mapa_t[temp]) or ''
    ru[temp] = tabelas(w)
# 1ª passada: aprende artigo -> clube
votos = collections.defaultdict(collections.Counter)
for temp in temps:
    for sec, rows in ru[temp]:
        for x in rows:
            k = (x['j'], x['v'], x['e'], x['d'], x['gp'], x['gc'])
            cand = [r['clube'] for r in pac[temp] if chave(r) == k]
            if len(cand) == 1 and x['artigo']:
                votos[x['artigo']][cand[0]] += 1
art2 = {a: c.most_common(1)[0][0] for a, c in votos.items()}
json.dump({a: dict(c) for a, c in votos.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', P, 'mapa_artigos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
tot = ok = 0
for temp in temps:
    tabs = ru[temp]
    n = len(pac[temp])
    if not tabs:
        print(f'### {temp}: sem tabela lida na ru ({mapa_t[temp]})')
        continue
    # escolhe a tabela "final": a 1ª com o nº de clubes do pacote, senão a maior
    tabs = [t for t in tabs if not any(k in t[0] for k in ('Потуров', 'гонка', 'Посещ', 'Бомбард'))] or tabs
    final = next((t for t in tabs if len(t[1]) == n), max(tabs, key=lambda t: len(t[1])))
    rows = final[1]
    difs = []
    for x in rows:
        c = art2.get(x['artigo']) if x['artigo'] else None
        r = next((r for r in pac[temp] if r['clube'] == c), None)
        if r is None:
            difs.append(f"  ru {x['pos']} {x['nome']} [{x['artigo']}] sem par no pacote")
            continue
        tot += 1
        prob = []
        if x['pos'] is not None and str(x['pos']) != r['posicao']:
            prob.append(f"pos ru {x['pos']} pac {r['posicao']}")
        if (x['j'], x['v'], x['e'], x['d'], x['gp'], x['gc']) != chave(r):
            prob.append(f"ru {x['j']}-{x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} pac {r['jogos']}-{r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}-{r['gols_contra']}")
        if x['pts'] is not None and str(x['pts']) != r['pontos']:
            prob.append(f"pts ru {x['pts']} pac {r['pontos']}")
        if x['ajuste'] and str(x['ajuste']) != r['ajuste_pontos']:
            prob.append(f"ajuste ru {x['ajuste']} pac {r['ajuste_pontos']}")
        if prob:
            difs.append(f"  {c}: " + '; '.join(prob))
        else:
            ok += 1
    falta = [r['clube'] for r in pac[temp] if r['clube'] not in [art2.get(x['artigo']) for x in rows]]
    cab = f"### {temp}: ru '{final[0]}' {len(rows)} linhas, pacote {n}; tabelas lidas: {[ (s, len(t)) for s, t in tabs]}"
    if difs or falta:
        print(cab)
        for d in difs:
            print(d)
        if falta:
            print('  no pacote e fora da tabela ru:', falta)
    else:
        print(cab.split(';')[0] + ' -> igual')
print(f'\nLinhas comparadas {tot}, iguais {ok}')
