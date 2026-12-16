"""Revisão VIN1 (16/12/2026): clubes da vin-1 cuja chave sem acento (D-35) colide com clube de outro país no banco,
e nomes parecidos (mesma 1ª palavra) em outros países da CONCACAF. Só leitura.
Uso (raiz): python -I revisao/VIN1/homonimos.py"""
import csv, sqlite3, sys, unicodedata, re
sys.stdout.reconfigure(encoding='utf-8')
def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', s)
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
todos = con.execute('select c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id').fetchall()
vin = [r['clube'] for r in csv.DictReader(open('data/coleta/vin-1/pacote/clubes.csv', encoding='utf-8'))]
for n in vin:
    base = re.sub(r'\s*\(.*\)', '', n)
    iguais = [(a, p) for a, p in todos if p != 'VIN' and (k(a) == k(n) or k(re.sub(r'\s*\(.*\)', '', a)) == k(base))]
    if iguais:
        print('CHAVE IGUAL:', n, '->', iguais)
for n in vin:
    w = k(n.split()[0])
    if len(w) < 4: continue
    par = [(a, p) for a, p in todos if p != 'VIN' and k(a.split()[0]) == w]
    if par:
        print('1ª palavra:', n, '->', par[:8])
