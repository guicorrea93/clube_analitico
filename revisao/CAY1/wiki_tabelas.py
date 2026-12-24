"""Revisão CAY1 (24/12/2026): tabelas das páginas de temporada da Wikipédia en (cache data/cache/revisao/CAY1/wiki_en_<ano>.json,
módulo "Sports table" ou modelo "Fb cl team") contra a classificacao_final.csv do pacote: posição, V/E/D, gols. Os nomes da
Wikipédia vão para o pacote pela 1ª palavra significativa. Só leitura. Uso (raiz): python -I revisao/CAY1/wiki_tabelas.py"""
import csv, json, re, sys, unicodedata, glob, os
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/cay-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
def acha(nome, clubes):
    n = k(re.sub(r'\b(FC|SC|United|International)\b', '', nome))
    for c in clubes:   # 1º o nome inteiro, depois as 6 primeiras letras
        if k(c).startswith(n) or n in k(c):
            return c
    for c in clubes:
        if k(c).startswith(n[:6]) or n[:6] in k(c):
            return c
    return None
TEMP = {y: f'{y}/{(y + 1) % 100:02d}' for y in range(2009, 2026)}
TEMP[2021] = '2022'
tot = [0, 0]
for f in sorted(glob.glob('data/cache/revisao/CAY1/wiki_en_20*.json')):
    y = int(re.search(r'(\d{4})', f).group(1))
    d = json.load(open(f, encoding='utf-8'))
    if 'parse' not in d:
        print(TEMP[y], 'sem página na Wikipédia'); continue
    t = d['parse']['wikitext']['*']
    st = re.search(r'\{\{#invoke:[Ss]ports table(.*?)\n\}\}', t, re.S)
    linhas = []
    if st:
        b = st.group(1)
        ordem = re.findall(r'\|team(\d+)\s*=\s*(\w+)', b)
        nomes = dict(re.findall(r'\|name_(\w+)\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', b))
        nomes.update({a: v.strip() for a, v in re.findall(r'\|name_(\w+)\s*=\s*([^\[\|\n][^\|\n]*)', b)})
        val = lambda campo, c: int((re.search(rf'\|{campo}_{c}\s*=\s*(-?\d+)', b) or [0, 0])[1])
        for pos, c in sorted(ordem, key=lambda x: int(x[0])):
            linhas.append((int(pos), nomes.get(c, c), val('win', c), val('draw', c), val('loss', c), val('gf', c), val('ga', c), val('adjust_points', c)))
    else:
        for i, m in enumerate(re.finditer(r'\{\{Fb cl team\s*\|p=(\d+)\s*\|t=\[\[(?:[^|\]]*\|)?([^\]]+)\]\][^}]*?\|w=(\d+)\s*\|d=(\d+)\s*\|l=(\d+)\s*\|gf=(\d+)\s*\|ga=(\d+)', t)):
            linhas.append((int(m[1]), m[2], int(m[3]), int(m[4]), int(m[5]), int(m[6]), int(m[7]), 0))
    temp = TEMP[y]
    pac = cf.get(temp, [])
    clubes = [r['clube'] for r in pac]
    ok = 0
    difs = []
    for pos, nome, w, dr, l, gf, ga, adj in linhas:
        c = acha(nome, clubes)
        r = next((r for r in pac if r['clube'] == c), None)
        if not r:
            difs.append(f'{pos}.{nome}: não achei no pacote'); continue
        pr = (int(r['posicao']), int(r['vitorias'] or -1), int(r['empates'] or -1), int(r['derrotas'] or -1), int(r['gols_pro'] or -1), int(r['gols_contra'] or -1))
        wi = (pos, w, dr, l, gf, ga)
        if pr == wi:
            ok += 1
        else:
            difs.append(f'{c}: wiki {wi} x pacote {pr}')
    tot[0] += ok; tot[1] += len(linhas)
    top = [acha(x[1], clubes) for x in linhas[:2]]
    camp = [r['clube'] for r in pac if r['situacao'] == 'campeao']
    vice = [r['clube'] for r in pac if r['situacao'] == 'vice']
    print(temp, f'linhas iguais {ok}/{len(linhas)} (pacote {len(pac)})', '| wiki 1º-2º:', top, '| pacote campeão/vice:', camp, vice)
    for x in difs:
        print('   ', x)
print('TOTAL linhas iguais', tot)
