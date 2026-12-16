"""Revisão PUR1 (16/12/2026): tabelas das páginas de temporada da Wikipédia en ({{#invoke:Sports table}}: win/draw/loss/gf/ga
de cada sigla, name_<sigla>) no cache data/cache/revisao/PUR1/ x tabelas do pacote da pur-1 (tabelas_publicadas.csv, que são
as da RSSSF). Cada tabela da página é ligada a uma temporada do pacote pela ordem (PAGINAS). Só leitura.
Uso (raiz): python -I revisao/PUR1/wiki_tabelas.py"""
import csv, json, re, sys, unicodedata
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/pur-1/pacote/'
C = 'data/cache/revisao/PUR1/'
PAGINAS = {  # página -> temporadas do pacote, na ordem das tabelas da página (None = pular)
    'en_2011_Puerto_Rico_Soccer_League_season.json': ['2011'],
    'en_2013_Liga_Nacional_de_Fútbol_de_Puerto_Rico.json': ['2013'],
    'en_2014_Liga_Nacional_de_Fútbol_de_Puerto_Rico.json': ['2014'],
    'en_2015_Liga_Nacional_de_Fútbol_de_Puerto_Rico.json': ['2015'],
    'en_2016_Puerto_Rico_Soccer_League_season.json': [('2016', 'Apertura'), ('2016', 'Clausura')],
    'en_2018_19_Liga_Puerto_Rico_season.json': ['2018/19'],
    'en_2022_23_Liga_Puerto_Rico_season.json': ['2022 Apertura', '2023 Clausura'],
    'en_2023_24_Liga_Puerto_Rico_season.json': ['2023 Apertura', '2024 Clausura'],
    'en_2024_25_Liga_Puerto_Rico_Pro_season.json': ['2024', '2025'],
    'en_2025_26_Liga_Puerto_Rico_Pro_season.json': ['2025 Apertura', '2026 Clausura'],
    'en_2026_27_Liga_Puerto_Rico_Pro_season.json': ['2026 Apertura'],
}


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(fc|sc|cf|fa|club|de|futbol|football|academy|soccer|puerto rico|pr|ca)\b', ' ', s)
    return re.sub(r'[^a-z]', '', s)


ALIAS = {'Club Atlético River Plate Puerto Rico': 'River Plate Ponce', 'Huracán FC de Caguas': 'Huracanes de Caguas', 'Maunabo Leones': 'Leones de Maunabo',
         'Mayagüez FC': 'Mayagüez FC', 'Yabuco FC': 'Yabuco SUAL', 'Spartans SDSP': 'Spartans', 'Isabella Soccer Club': 'Isabela SC', 'Fenix SC': 'Fénix (Vega Baja)',
         'Club Deportivo Barbosa': 'CD Barbosa', 'Guaynabo Gol SC': 'Guaynabo FC', 'EF Taurinos de Cayey': 'Taurinos de Cayey'}
tp = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[(r['temporada'], r['fase'])].append(r)
tot = iguais = 0
for pg, temps in PAGINAS.items():
    try:
        w = json.load(open(C + pg, encoding='utf-8'))['parse']['wikitext']
    except Exception as e:
        print(pg, 'não lida', e); continue
    w = w['*'] if isinstance(w, dict) else w
    blocos = re.findall(r'\{\{#invoke:\s*[Ss]ports table.*?\n\}\}', w, flags=re.S)
    print(f'== {pg}: {len(blocos)} tabelas')
    for b, t in zip(blocos, temps):
        if t is None:
            continue
        temp, fase = t if isinstance(t, tuple) else (t, None)
        b2 = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', b)
        nomes = {s: ALIAS.get(v.strip(), v.strip()) for s, v in re.findall(r'\|\s*name_(\w+)\s*=\s*([^|\n]+)', b2)}
        linhas = []
        for s in nomes:
            g = lambda c: re.search(rf'\|\s*{c}_{s}\s*=\s*(-?\d+)', b)
            if g('win'):
                linhas.append((s, nomes[s], *(int(g(c)[1]) if g(c) else None for c in ('win', 'draw', 'loss', 'gf', 'ga'))))
        cand = [r for (te, fa), rs in tp.items() if te == temp and (fase is None or fa == fase) for r in rs]
        if fase is None:
            fases = sorted({r['fase'] for r in cand})
            cand = [r for r in cand if r['fase'] == fases[0]] if fases else []
        pk = {k(r['clube']): r for r in cand}
        pk.update({k(r['nome_fonte']): r for r in cand})
        for s, n, v, e, d, gf, ga in linhas:
            r = pk.get(k(n))
            tot += 1
            if not r:
                print('  sem par no pacote:', temp, n, (v, e, d, gf, ga)); continue
            pw = (int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']))
            ww = (v, e, d, gf, ga)
            if ww == (0, 0, 0, 0, 0):   # tabela da página ainda vazia
                tot -= 1; continue
            if ww[3] == 0 and ww[4] == 0 and pw[3] > 0:   # a página não preencheu os gols
                ww = ww[:3] + pw[3:]
            if pw == ww:
                iguais += 1
            else:
                print('  DIFERENTE', temp, r['fase'], r['clube'], 'pacote', pw, 'wiki', (v, e, d, gf, ga))
print('linhas conferidas:', tot, 'iguais:', iguais)
