"""Revisão CRO1: rebaixados do pacote (situacao) x caixa da Wikipédia croata (degradirani / promovirani) e en (relegated).
Uso (raiz): python -I revisao/CRO1/rebaixados.py > revisao/CRO1/rebaixados.txt"""
import csv, json, re, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/CRO1'); sys.stdout.reconfigure(encoding='utf-8')
import hnl

P = 'data/coleta/cro-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def campo(w, k):
    m = re.search(r'\|\s*' + k + r'\s*=\s*(.*?)\n\s*\|', w, re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''


def links(s):
    return [x.split('|')[-1] for x in re.findall(r'\[\[([^\]]+)\]\]', s)]


for t in hnl.TEMPS:
    w = json.load(open(f"data/cache/revisao/CRO1/hr_{t.replace('/', '-')}.json", encoding='utf-8'))['parse']['wikitext']['*']
    reb = [(r['posicao'], r['clube'], r['observacao']) for r in cf[t] if r['situacao'] == 'rebaixado']
    print(f"{t}: pacote {reb}")
    print(f"      hr degradirani: {links(campo(w, 'degradirani')) or campo(w, 'degradirani')} | promovirani: {links(campo(w, 'promovirani'))}")
    for k in ('kvalifikacij', 'Kvalifikacij', 'doigravanj', 'Doigravanj', 'isključen', 'odustal', 'izbačen', 'kažnjen', 'oduzet'):
        for m in re.finditer(k, w):
            print('      ...', re.sub(r'\s+', ' ', w[max(0, m.start() - 150):m.start() + 200]).replace('\n', ' '))
            break
