"""Revisão BLZ1 (24/12/2026): compara o pacote da blz-1 com as páginas de temporada da Wikipédia en do cache
(data/cache/revisao/BLZ1/en_sAAAA_BB.json): para cada parte da página (Opening/Fall e Closing/Spring), a tabela (win/draw/loss,
gf/ga) contra a conta dos jogos da fase de liga do pacote, e a matriz de resultados (match_X_Y) contra os jogos.
Opening de AAAA/BB = "AAAA Apertura"; Closing = "BB Clausura" (o rótulo do pacote). Só leitura.
Uso (raiz): python -I revisao/BLZ1/wiki_temporadas.py"""
import csv, glob, json, os, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
CH = [('blaze', 'Belmopan Blaze'), ('defence', 'Belize Defence Force'), ('bdf', 'Belize Defence Force'), ('belmopan', 'Belmopan Bandits'), ('bandits', 'Belmopan Bandits'),
      ('police', 'Police United (Belize)'), ('verdes', 'Verdes FC'), ('placencia', 'Placencia Assassins'), ('altitude', 'Altitude'),
      ('pirates', 'San Pedro Pirates'), ('sea dogs', 'San Pedro Sea Dogs'), ('freedom', 'Freedom Fighters'), ('wagiya', 'Wagiya'),
      ('benque', 'Benque Viejo United'), ('layola', 'Port Layola'), ('progresso', 'Progresso'), ('fc belize', 'FC Belize'),
      ('juventus', 'Juventus (Belize)'), ('san ignacio', 'San Ignacio United'), ('san felipe', 'San Felipe Barcelona'),
      ('griga', 'Griga United'), ('toledo', 'Toledo Ambassadors'), ('blaze', 'Belmopan Blaze'), ('orange walk', 'Orange Walk FC'),
      ('caesar', 'Caesar Ridge'), ('garden', 'Garden City'), ('napoles', 'Napoles'), ('city boys', 'RG City Boys United'),
      ('world', 'World FC')]


def nome(x):
    x = x.lower()
    return next((n for k, n in CH if k in x), None)


js = list(csv.DictReader(open('data/coleta/blz-1/pacote/partidas.csv', encoding='utf-8')))
tot = defaultdict(int)
for arq in sorted(glob.glob('data/cache/revisao/BLZ1/en_s*.json')):
    m_ = re.search(r'en_s(\d{4})_(\d{2})', arq)
    if not m_:
        continue
    a, b = m_.groups()
    t = json.load(open(arq, encoding='utf-8'))['parse']['wikitext']
    partes = re.split(r'\n==\s*([^=\n]*?(?:Opening|Closing|Fall|Spring)[^=\n]*?)\s*==\s*\n', t)
    for i in range(1, len(partes), 2):
        tit, seg = partes[i], partes[i + 1]
        temp = f'{a} Apertura' if re.search('Opening|Fall', tit) else f'20{b} Clausura'
        cod = {}
        for c, txt in re.findall(r'name_(\w+)\s*=([^\n]*)', seg):
            if nome(txt):
                cod[c] = nome(txt)
        for c, txt in re.findall(r'ga_(\w+)\s*=\s*\d+\s*\|[^\n]*<!--([^>]*)-->', seg):
            if c not in cod and nome(txt):
                cod[c] = nome(txt)
        tab = {}
        for c in cod:
            m = {x: re.search(rf'\b{x}_{c}\s*=\s*(\d+)', seg) for x in ('win', 'draw', 'loss', 'gf', 'ga')}
            if all(m.values()):
                tab[cod[c]] = tuple(int(m[x].group(1)) for x in ('win', 'draw', 'loss', 'gf', 'ga'))
        mat = {}
        for x, y, g1, g2 in re.findall(r'match_(\w+?)_(\w+?)\s*=\s*(\d+)\s*[-–]\s*(\d+)', seg):
            if x in cod and y in cod:
                mat[(cod[x], cod[y])] = (int(g1), int(g2))
        pj = [j for j in js if j['temporada'] == temp and j['fase'] in ('Primeira fase', 'Fase única', '')]
        calc = defaultdict(lambda: [0, 0, 0, 0, 0])
        ok = dif = 0
        linhas = []
        for j in pj:
            if j['gols_mandante'] != '':
                gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
                for c, p, q in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
                    r = calc[c]; r[0 if p > q else 1 if p == q else 2] += 1; r[3] += p; r[4] += q
            w = mat.get((j['mandante'], j['visitante']))
            if w is not None:
                p = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
                if w == p:
                    ok += 1
                else:
                    dif += 1
                    linhas.append(f'   JOGO {j["data"]} {j["mandante"]} x {j["visitante"]}: pacote {p} {j["resultado_especial"]} | wiki {w}')
        tok = 0
        for c, w in tab.items():
            if tuple(calc[c]) == w:
                tok += 1
            else:
                linhas.append(f'   TABELA {c}: wiki {w} | pacote {tuple(calc[c])}')
        print(f'{temp} ({os.path.basename(arq)}, "{tit}"): pacote {len(pj)} jogos; matriz {len(mat)}: {ok} iguais, {dif} diferentes; '
              f'tabela {tok} de {len(tab)} linhas iguais; códigos sem clube: {sorted(set(re.findall(r"name_(\w+)", seg)) - set(cod))}')
        if linhas:
            print('\n'.join(linhas))
        tot['jogos'] += ok + dif; tot['iguais'] += ok; tot['tab'] += len(tab); tot['tab_ok'] += tok
print(dict(tot))
