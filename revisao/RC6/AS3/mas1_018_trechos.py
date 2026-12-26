"""RC6/AS3 (MAS1-018): trechos do arquivo dimos (1997, 1998) com o último cabeçalho de data antes de cada jogo dos 4 pares."""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
PARES = {'1997': [('Brunei', 'Kelantan'), ('Selangor', 'Perak')], '1998': [('Brunei', 'Olimpik 2000'), ('Brunei', 'Negeri Sembilan')]}
for a, ps in PARES.items():
    t = open(f'data/cache/revisao/RC6/AS3/dimos_label_{a}.html', encoding='utf-8', errors='replace').read()
    tx = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).split('PIALA FA')[0]
    datas = [(m.start(), m.group(0)) for m in re.finditer(r'\d{1,2} - \d{1,2} [A-Z][a-z]+ \d{4,5} \([A-Za-z]+\)', tx)]
    for x, y in ps:
        for m in re.finditer(rf'(?:{x}(?: DS)? \*?\d+-\d+ {y}|{y} \*?\d+-\d+ {x}(?: DS)?) (?:Std|Stadium)[^0-9]{{0,40}}', tx):
            d = [s for p, s in datas if p < m.start()]
            print(a, '|', d[-1] if d else '?', '|', m.group(0))
