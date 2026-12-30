"""Revisão SGP1 (30/12/2026): campeão e vice de cada edição do pacote (extraído do commit) contra a lista da Wikipédia en
"List of Singapore's domestic football competitions winners" (tabelas do 1º nível, 1975 a 2025-26; baixada em
data/cache/revisao/SGP1/en_listwinners.json). Só leitura. Uso (raiz): python -I revisao/SGP1/campeoes_enlista.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
t = json.load(open('data/cache/revisao/SGP1/en_listwinners.json', encoding='utf-8'))['parse']['wikitext']['*']
t = t[:t.find('Second tier of Singapore league')]
t = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>|\{\{efn[^}]*\}\}', '', t, flags=re.S)
def limpa(c):
    c = re.sub(r"style=\"[^\"]*\"\s*\||align='[^']*'\s*\||align=\"[^\"]*\"\s*\|", '', c)
    c = re.sub(r'\{\{[Ff]lag ?icon\|[^}]*\}\}', '', c)
    c = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', c); c = re.sub(r'\[\[([^\]]*)\]\]', r'\1', c)
    c = re.sub(r"'''?|\(\d+\)", '', c)
    return c.strip()
lista = {}
for tab in re.findall(r'\{\|.*?\|\}', t, flags=re.S):
    if 'Champions' not in tab or 'Runners' not in tab: continue
    for row in tab.split('|-')[1:]:
        cel = [limpa(x) for x in re.split(r'\n\||\|\|', '\n' + row.strip()) if limpa(x)]
        if cel and re.match(r'^\d{4}', cel[0]) and len(cel) >= 2:
            lista[cel[0].replace('–', '/').replace('-', '/')] = (cel[1], cel[2] if len(cel) > 2 else '')
EQ = {'Warriors': ['SAFSA', 'Singapore Armed Forces', 'Warriors', 'SAF'], 'Lion City Sailors': ['Police', 'Home United', 'Lion City'],
      'Tanjong Pagar United': ['Tiong Bahru', 'Tanjong Pagar'], 'Balestier Khalsa': ['Balestier'], 'Jurong FC': ['Jurong'],
      'Geylang International': ['Geylang'], 'Tampines Rovers': ['Tampines'], 'Albirex Niigata (S)': ['Albirex'], 'DPMM': ['DPMM'],
      'Singapore FA': ['Singapore Lions', 'Singapore FA', 'national'], 'Étoile FC': ['Étoile', 'Etoile'], 'Hougang United': ['Hougang']}
def bate(p, l):
    if not p: return not l or l in ('–', '-', '—')
    return any(x.lower() in l.lower() for x in EQ.get(p, [p]))
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    s = e['temporada']; k = s if s in lista else s[:4] if s[:4] in lista else s.replace('/', '/')
    l = lista.get(k) or lista.get(s.split('/')[0] + '/' + s.split('/')[1][-2:] if '/' in s else s)
    if not l:
        print(s, 'sem linha na lista', e['campeao'], e['vice']); continue
    c, v = bate(e['campeao'], l[0]), bate(e['vice'], l[1])
    print(s, 'OK' if c and v else 'DIFERE', '| pacote:', e['campeao'], '/', e['vice'] or '—', '| en:', l[0], '/', l[1])
