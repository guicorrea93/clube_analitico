"""Revisão NZLC (23/12/2026): jogos que a RSSSF dá como W.O. ("wbd", "lbd", "w/o", "awd") nas páginas da temporada
(data/coleta/nzl-copa/rsssf/, as da coleta) e como estão no pacote da nzl-copa. Casamento pelo ano + pedaço dos nomes.
Só leitura. Uso (raiz): python -I revisao/NZLC/wo_rsssf.py"""
import csv, html, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/nzl-copa/pacote/'
js = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"\b(afc|fc|united|city|the|of|old boys|ob|st|saint)\b|[^a-z ]", " ", s)
    return [w for w in s.split() if len(w) > 2]


def ano_de(nome):
    m = re.match(r"nz(\d+)", nome)
    n = m.group(1)
    if len(n) == 4:
        return n
    n = int(n)
    return str(1900 + n if n >= 23 else 2000 + n)


for f in sorted(Path('data/coleta/nzl-copa/rsssf').glob('nz*.html')):
    if f.name == 'nzcuphist.html':
        continue
    ano = ano_de(f.stem)
    t = re.sub('<[^>]+>', '', html.unescape(f.read_text(encoding='latin-1')))
    ini = t.lower().find('chatham')
    for l in t[ini:].splitlines() if ini >= 0 else []:
        m = re.match(r"^(\S.*?)\s+(wbd|lbd|w/o|awd)\s+(\S.*?)\s*(\[.*|\(.*|recorded.*)?$", l.rstrip())
        if not m:
            continue
        a, tipo, b = m.group(1).strip(), m.group(2), m.group(3).strip()
        ka, kb = k(a), k(b)
        cand = [j for j in js if j['temporada'] == ano and
                ((any(w in k(j['mandante']) for w in ka) and any(w in k(j['visitante']) for w in kb)) or
                 (any(w in k(j['mandante']) for w in kb) and any(w in k(j['visitante']) for w in ka)))]
        r = '; '.join(f"{j['id']} {j['fase']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} "
                      f"[{j['resultado_especial']}] ({j['fonte']}) {j['observacao'][:60]}" for j in cand) or 'NÃO ACHADO'
        print(f"{ano}\t{f.name}\t{a} {tipo} {b} {m.group(4) or ''}\t=> {r}")
