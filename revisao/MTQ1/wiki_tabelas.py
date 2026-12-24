"""Revisão MTQ1/GLP1 (24/12/2026): tabelas das páginas de temporada da Wikipédia fr (cache em data/cache/revisao/<P>/wfr_<x>_<ano>.json,
"{{Foot classement | pos | clube | pts | J | V | E | D | GP | GC | bgcolor}}" e o "Tableau d'honneur": champion, relégué1..n)
contra a classificação do pacote: posição, pontos, J/V/E/D/gols, campeão, vice e rebaixados. Nomes da Wikipédia -> pacote pela
coincidência de palavras com os nomes do pacote da mesma temporada (e a pontuação igual). Só leitura.
Uso (raiz): python -I revisao/MTQ1/wiki_tabelas.py <slug>"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
PRE = {'mtq-1': ('MTQ1', 'mtq'), 'glp-1': ('GLP1', 'glp')}[S]
P = f'data/coleta/{S}/pacote/'
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return set(re.findall(r'[a-z]{3,}', s)) - {'club', 'football', 'sport', 'sportif', 'union', 'sportive', 'martinique', 'guadeloupe', 'fort', 'france', 'association', 'les', 'des', 'saint', 'sainte', 'de'}
def limpa(s):
    s = re.sub(r'\{\{[^}]*\}\}', '', s)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    return s.strip()
tot = defaultdict(int)
for f in sorted(glob.glob(f'data/cache/revisao/{PRE[0]}/wfr_{PRE[1]}_*.json')):
    a = int(re.search(r'_(\d{4})\.json', f).group(1))
    t = f'{a}/{str(a + 1)[2:]}'
    d = json.load(open(f, encoding='utf-8'))
    if 'parse' not in d:
        print(t, 'sem página na Wikipédia fr'); continue
    w = d['parse']['wikitext']['*']
    linhas = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*$', w, re.M)
    pac = cf.get(t, {})
    print(f'== {t}: Wikipédia {len(linhas)} linhas, pacote {len(pac)}')
    reg_w = [limpa(x) for x in re.findall(r'\|\s*relégué\d\s*=\s*(.*)', w)]
    camp_w = limpa((re.findall(r'\|\s*champion\s*=\s*(.*)', w) or [''])[0])
    usados = {}
    for pos, resto in linhas:
        cols = [c.strip() for c in re.split(r'\|(?![^\[]*\]\])', resto)]
        nome = limpa(cols[0]); nums = [c for c in cols[1:] if re.fullmatch(r'-?\d+', c)]
        cor = 'relégué' if re.search(r'relégu', resto) else ''
        cand = sorted(pac, key=lambda c: -len(k(c) & k(nome)))
        c = cand[0] if cand and k(cand[0]) & k(nome) else None
        if c is None:
            print(f'   {pos}. {nome}: SEM PAR NO PACOTE'); tot['sem par'] += 1; continue
        r = pac[c]; usados[c] = 1
        wv = nums[:8]
        pv = [r['pontos'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]
        dif = []
        if pos != r['posicao']:
            dif.append(f'posição W {pos} x P {r["posicao"]}')
        if wv[:7] != pv and all(pv):
            dif.append(f'números W {wv[:7]} x P {pv}')
        if (cor == 'relégué') != (r['situacao'] == 'rebaixado'):
            dif.append(f'rebaixado W {"sim" if cor else "não"} x P {r["situacao"] or "-"}')
        tot['linhas'] += 1
        tot['iguais' if not dif else 'diferentes'] += 1
        if dif:
            print(f'   {pos}. {nome} = {c}: ' + '; '.join(dif))
    for c in pac:
        if c not in usados and linhas:
            print(f'   pacote sem par na Wikipédia: {c} ({pac[c]["posicao"]}º)')
    rp = sorted(c for c, r in pac.items() if r['situacao'] == 'rebaixado')
    print(f'   campeão W: {camp_w} | rebaixados W (tableau): {reg_w} | rebaixados pacote: {rp}')
print(dict(tot))
