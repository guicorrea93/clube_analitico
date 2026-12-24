"""Revisão SKN1 (24/12/2026): campeões do pacote da skn-1 x lista "Previous winners" da Wikipédia en (SKNFA Premier League,
cache data/cache/revisao/SKN1/). Só leitura. Uso (raiz): python -I revisao/SKN1/wiki_campeoes.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = json.load(open('data/cache/revisao/SKN1/wiki_en_SKNFA_Premier_League.json', encoding='utf-8'))['parse']['wikitext']['*']
w = {}
for m in re.finditer(r"^\*(?:\[\[[^|\]]*\|)?([0-9]{4}(?:[^0-9\]]{1,3}[0-9]{2})?)\]?\]?:\s*(.+)$", t, re.M):
    ano, txt = m.group(1), m.group(2)
    ano = re.sub(r'[^0-9]+', '/', ano)
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r'\1', txt).strip(" '")
    w[ano] = nome
ok = dif = 0
ed = list(csv.DictReader(open('data/coleta/skn-1/pacote/edicoes.csv', encoding='utf-8')))
norm = lambda s: re.sub(r' \(São Cristóvão e Névis\)', '', s).replace('Rovers FC', 'Rovers')
vis = set()
for e in ed:
    t0 = e['temporada']
    k = '1952' if t0 == '1951/52' else t0
    vis.add(k)
    if norm(e['campeao']) == w.get(k):
        ok += 1
    else:
        dif += 1; print('DIF', t0, e['campeao'], '| wiki:', w.get(k))
print('iguais', ok, 'diferentes', dif)
print('na Wikipédia e fora do pacote:', {k: v for k, v in w.items() if k not in vis and 'unknown' not in v})
