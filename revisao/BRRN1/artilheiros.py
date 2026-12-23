"""Revisão BRRN1/BRPB1 (23/12/2026): artilheiros do pacote x Futebol Nacional (resumo da competição, fn_resumo.json) e,
no RN, x campeoesdofutebol (rgnorte_artilheiros.html). D-75: artilheiro só com duas fontes. Só leitura.
Uso (raiz): python -I revisao/BRRN1/artilheiros.py <slug> <UF> <P>"""
import csv, glob, html, json, re, sys, unicodedata, collections
sys.stdout.reconfigure(encoding='utf-8')
slug, uf, P = sys.argv[1:4]
n = lambda s: re.sub(r'[^a-z ]', '', unicodedata.normalize('NFD', (s or '').replace('�', 'e')).encode('ascii', 'ignore').decode().lower())
pac = collections.defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/artilheiros.csv', encoding='utf-8')):
    pac[r['temporada']].append(r)
fn = {r['temporada']: r['artilheiro'] for r in json.load(open('revisao/BRRN1/fn_resumo.json', encoding='utf-8'))[uf]['linhas']}
cdf = {}
for f in glob.glob(f'data/cache/revisao/{P}/www.campeoesdofutebol.com.br_*artilheiros*'):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' | ', open(f, 'rb').read().decode('utf-8', 'replace'))))
    t = re.sub(r'(\| )+', '| ', t)
    for m in re.finditer(r'\| (\d{4}) \| ([^|]+?) (?=\|)', t):
        cdf.setdefault(m[1], m[2])
ok = dif = so1 = 0
linhas = []
for a in sorted(pac):
    nomes = [n(r['jogador']).split() for r in pac[a]]
    gols = {r['gols'] for r in pac[a]}
    outras = [('FN', fn.get(a, '')), ('CdF', cdf.get(a, ''))]
    conf = []
    for nm, txt in outras:
        if not txt or txt.strip() in ('-', ''):
            continue
        t = n(txt)
        bate_nome = any(x and x[0] in t.split() for x in nomes)
        g = re.search(r'(\d+) gols?', txt)
        conf.append((nm, bate_nome, g[1] if g else '', txt[:60]))
    if not conf:
        so1 += 1; linhas.append(f'{a}\tSÓ RSSSF\t' + '; '.join(f"{r['jogador']} ({r['clube']}) {r['gols']}" for r in pac[a]))
    elif any(b for _, b, _, _ in conf):
        ok += 1
        g_ok = any(g in gols for _, b, g, _ in conf if b)
        if not g_ok:
            linhas.append(f'{a}\tNOME OK, GOLS DIFERENTES\tpacote ' + '; '.join(f"{r['jogador']} {r['gols']}" for r in pac[a]) + ' | ' + ' | '.join(f'{x[0]}: {x[3]}' for x in conf))
    else:
        dif += 1
        linhas.append(f'{a}\tDIFERENTE\tpacote ' + '; '.join(f"{r['jogador']} ({r['clube']}) {r['gols']}" for r in pac[a]) + ' | ' + ' | '.join(f'{x[0]}: {x[3]}' for x in conf))
open(f'revisao/{P}/artilheiros.txt', 'w', encoding='utf-8').write('\n'.join(linhas) + f'\n{len(pac)} edições com artilheiro: {ok} com 2ª fonte que confirma o nome, {dif} diferentes, {so1} só com a RSSSF\n')
print(open(f'revisao/{P}/artilheiros.txt', encoding='utf-8').read())
