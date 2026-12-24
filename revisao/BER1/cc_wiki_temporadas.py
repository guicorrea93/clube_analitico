"""Revisão BER1 (24/12/2026): tabelas e matrizes de resultados da Wikipédia en (artigos "20xx–yy Bermudian Premier Division",
cache data/cache/revisao/BER1/wiki_en_20xx_yy.json, baixados por outro revisor do grupo; aqui só leitura) x classificação e
jogos do pacote da ber-1. Só leitura. Uso (raiz): python -X utf8 -I revisao/BER1/cc_wiki_temporadas.py"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict
CL = [(r'dandy', 'Dandy Town Hornets'), (r'robin', 'Robin Hood FC'), (r'phc|zebra', 'PHC Zebras'), (r'north village|rams', 'North Village Community Club'),
      (r'boulevard|blazer', 'Boulevard Blazers'), (r'cougar', 'Devonshire Cougars'), (r'trojan|somerset cricket', 'Somerset Trojans'),
      (r'eagles', 'Somerset Eagles'), (r'devonshire colts|^colts', 'Devonshire Colts'), (r"george", "St. George's Colts"), (r'southampton', 'Southampton Rangers'),
      (r'hamilton', 'Hamilton Parish'), (r'david', "St. David's"), (r'wolves', 'Wolves SC'), (r'onion|flanagan', "Flanagan's Onions"),
      (r'young men|ymsc', "Young Men's Social Club"), (r'paget', 'Paget Lions'), (r"x.?roads|crossroads", "X'roads Warriors"), (r'ireland', 'Ireland Rangers'),
      (r'vasco', 'Vasco da Gama (Bermudas)'), (r'hotels', 'Hotels International')]
def clube(s):
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r'\1', s).lower()
    for rx, n in CL:
        if re.search(rx, s):
            return n
    return '?' + s
C = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/ber-1/pacote/classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']][r['clube']] = r
J = defaultdict(list)
for j in csv.DictReader(open('data/coleta/ber-1/pacote/partidas.csv', encoding='utf-8')):
    J[j['temporada']].append(j)
tot = Counter()
for f in sorted(glob.glob('data/cache/revisao/BER1/wiki_en_20[0-9][0-9]_[0-9][0-9].json')):
    m = re.search(r'(\d{4})_(\d{2})', f); temp = f'{m.group(1)}/{m.group(2)}'
    d = json.load(open(f, encoding='utf-8'))
    if 'parse' not in d:
        continue
    t = d['parse']['wikitext']['*']
    i = t.find('sports table'); bloco = t[i:t.find('}}', i)] if i >= 0 else ''
    ab = {}
    for mm in re.finditer(r'name_(\w+)\s*=\s*(\[\[[^\]]*\]\]|[^|\n]+)', t):
        ab.setdefault(mm.group(1), clube(mm.group(2)))
    ordem = [mm.group(2) for mm in sorted(re.finditer(r'team(\d+)\s*=\s*(\w+)', bloco), key=lambda x: int(x.group(1)))]
    linhas = []
    for k, a in enumerate(ordem, 1):
        g = lambda c: (re.search(rf'{c}_{a}\s*=\s*(-?\d+)', bloco) or [None, ''])[1]
        st = (re.search(rf'status_{a}\s*=\s*(\w*)', bloco) or [None, ''])[1]
        res = (re.search(rf'result{k}\s*=\s*(\w+)', bloco) or [None, ''])[1]
        linhas.append((k, ab.get(a, a), g('win'), g('draw'), g('loss'), g('gf'), g('ga'), st, res))
    difs = []
    for k, n, w, dr, l, gf, ga, st, res in linhas:
        p = C[temp].get(n)
        if not p:
            difs.append(f'{k}.{n}: fora da classificação do pacote'); continue
        a = (str(k), w, dr, l, gf, ga)
        b = (p['posicao'], p['vitorias'], p['empates'], p['derrotas'], p['gols_pro'], p['gols_contra'])
        if a != b:
            difs.append(f'{n}: wiki {a} pacote {b}')
        rel_w = 'R' in st.upper() or res.upper() in ('R', 'REL')
        if rel_w != (p['situacao'] == 'rebaixado'):
            difs.append(f'{n}: rebaixado wiki {rel_w} pacote {p["situacao"]}')
    # matriz de resultados
    mt = {}
    for mm in re.finditer(r'match_(\w+?)_(\w+?)\s*=\s*([^\n|]*)', t):
        sc = re.search(r'(\d+)\s*[–-]\s*(\d+)', mm.group(3))
        if sc:
            mt.setdefault((ab.get(mm.group(1), mm.group(1)), ab.get(mm.group(2), mm.group(2))), []).append((sc.group(1), sc.group(2)))
    pj = defaultdict(list)
    for j in J[temp]:
        pj[(j['mandante'], j['visitante'])].append((j['gols_mandante'], j['gols_visitante']))
    iguais = dif = sem = 0; ex = []
    for (a, b), lst in mt.items():
        for sc in lst:
            if sc in pj.get((a, b), []):
                iguais += 1
            elif pj.get((a, b)):
                dif += 1; ex.append(f'{a} x {b}: wiki {sc[0]}-{sc[1]} pacote {pj[(a, b)]}')
            else:
                sem += 1; ex.append(f'{a} x {b}: wiki {sc[0]}-{sc[1]}, pacote sem esse mando')
    tot['tab_linhas'] += len(linhas); tot['tab_dif'] += len([x for x in difs if 'rebaixado' not in x]); tot['jog_iguais'] += iguais; tot['jog_dif'] += dif + sem
    print(f'== {temp}: tabela {len(linhas)} linhas, {len(difs)} diferenças; matriz {iguais} iguais, {dif} diferentes, {sem} sem par')
    for x in difs + ex[:12]:
        print('   ', x)
print(dict(tot))
