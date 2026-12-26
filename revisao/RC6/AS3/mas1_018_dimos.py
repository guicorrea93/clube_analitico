"""RC6/AS3 (MAS1-018): jogos de 1997 e 1998 do pacote com o mesmo mandante nos dois jogos do par x arquivo dimos
(rótulos "Liga Malaysia 1997/1998", cache data/cache/revisao/RC6/AS3/). Só leitura.
Uso (raiz): python -I revisao/RC6/AS3/mas1_018_dimos.py <partidas.csv>"""
import csv, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
MESES = {"Januari": 1, "Februari": 2, "Mac": 3, "April": 4, "Mei": 5, "Jun": 6, "Julai": 7, "Ogos": 8, "September": 9,
         "Oktober": 10, "November": 11, "Disember": 12}
NOME = {"Pulau Pinang": "Penang", "Brunei DS": "Brunei FA", "Brunei": "Brunei FA", "Olimpik 2000": "Olympic 2000",
        "Pahang": "Sri Pahang", "Johor": "Johor FA", "Kedah": "Kedah Darul Aman", "Kuala Lumpur": "Kuala Lumpur City",
        "Melaka": "Melaka United"}
def dimos(a):
    t = open(f'data/cache/revisao/RC6/AS3/dimos_label_{a}.html', encoding='utf-8', errors='replace').read()
    tx = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    tx = tx.split('PIALA FA')[0]            # só a liga (antes das copas)
    data = None; out = []
    pat = re.compile(r'(\d{1,2}) (' + '|'.join(MESES) + r') (\d{4})|([A-Z][A-Za-z ]+?) \*?(\d+)-(\d+) ([A-Z][A-Za-z0-9 ]+?) (Std|Stadium)')
    for m in pat.finditer(tx):
        if m.group(1):
            data = f"{m.group(3)[:4]}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"
        else:
            h = m.group(4).split(' ')[-2:] if False else m.group(4)
            out.append((data, h.strip(), m.group(7).strip(), m.group(5), m.group(6)))
    return out
def nm(n):
    n = re.sub(r'^\d+ [AB] ', '', n)
    return NOME.get(n, n)
jogos = [j for j in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if j['temporada'] in ('1997', '1998')]
pares = {}
for j in jogos:
    pares.setdefault((j['temporada'], j['mandante'], j['visitante']), []).append(j)
for a in ('1997', '1998'):
    d = [(x[0], nm(x[1]), nm(x[2]), x[3], x[4]) for x in dimos(a)]
    print(a, 'jogos lidos no dimos (liga):', len(d))
    for (t, m, v), js in sorted(pares.items()):
        if t != a or len(js) < 2: continue
        print(f'  pacote: {m} x {v}:', [(j['data'], f"{j['gols_mandante']}-{j['gols_visitante']}") for j in js])
        for x in d:
            if {x[1], x[2]} == {m, v}:
                print('     dimos:', x)
