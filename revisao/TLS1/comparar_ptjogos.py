"""Revisão TLS1 (02/01/2027): jogos de 2025 e 2026 do pacote x footballbox da Wikipédia pt (data, mando, placar, hora).
Uso: python -I revisao/TLS1/comparar_ptjogos.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
MES = {'janeiro': 1, 'fevereiro': 2, 'março': 3, 'abril': 4, 'maio': 5, 'junho': 6, 'julho': 7, 'agosto': 8, 'setembro': 9, 'outubro': 10}
NOM = {'karketu': 'Karketu Dili', 'marca': 'AS Marca', 'benfica': 'Benfica Laulara', 'laulara': 'Benfica Laulara', 'assalam': 'Assalam',
       'dit': 'DIT', 'santa cruz': 'Santa Cruz de Dili', 'aitana': 'Aitana', 'porto': 'Porto Taibesse', 'emmanuel': 'Emmanuel',
       'cora': 'Coração', 'ultramar': 'Coração', 'académica': 'Académica de Dili', 'academica': 'Académica de Dili', 'ponta leste': 'Ponta Leste'}
def nome(x):
    x = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', x).strip().lower()
    for k, v in NOM.items():
        if k in x: return v
    return '?' + x
pac = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if j['temporada'] in ('2025', '2026')]
for ano in ('2025', '2026'):
    t = json.load(open(f'data/cache/revisao/TLS1/pt_{ano}.json', encoding='utf-8'))['parse']['wikitext']['*']
    n = ok = 0; horas = 0
    for b in re.findall(r'\{\{footballbox \(sem detalhes\)(.*?)\n\}\}', t, re.S):
        g = dict(re.findall(r'\|\s*(\w+)\s*=([^\n]*)', b))
        m = re.match(r'\s*(\d+) de (\w+)', g.get('data', ''))
        d = f'{ano}-{MES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}' if m else ''
        h, a = nome(g['time1']), nome(g['time2'])
        s = re.search(r'(\d+)\s*[-–]\s*(\d+)', g.get('placar', ''))
        s = (s.group(1), s.group(2)) if s else None
        if g.get('hora', '').strip(): horas += 1
        js = [j for j in pac if j['temporada'] == ano and {j['mandante'], j['visitante']} == {h, a}]
        n += 1
        if not js: print(ano, 'SEM PAR', d, h, a, s); continue
        j = js[0]
        ps = (j['gols_mandante'], j['gols_visitante']) if j['mandante'] == h else (j['gols_visitante'], j['gols_mandante'])
        dif = []
        if j['mandante'] != h: dif.append('mando')
        if ps != s: dif.append(f'placar pac {ps} pt {s}')
        if j['data'] != d: dif.append(f'data pac {j["data"]} pt {d}')
        if dif: print(ano, j['id'], j['mandante'], 'x', j['visitante'], '|', '; '.join(dif), '| pt', g.get('placar', '').strip())
        else: ok += 1
    print(f'{ano}: pt {n} jogos, iguais em data, mando e placar {ok}; com hora {horas}')
