"""Revisão ATG1 (16/12/2026; adaptado de revisao/PUR1/wiki_tabelas.py): tabela de cada página de temporada da Wikipédia en
({{#invoke:Sports table}}) no cache data/cache/revisao/ATG1/en_AAAA_AA.json x classificação final do pacote da atg-1.
Só leitura. Uso (raiz): python -I revisao/ATG1/wiki_tabelas.py"""
import csv, glob, json, os, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/atg-1/pacote/'


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(fc|f c|sc|s c|football club|sports club|united)\b', ' ', s)
    return re.sub(r'[^a-z]', '', s)


ALIAS = {'greenbayhoppers': 'hoppers', 'pigottsbullets': 'bullets', 'arsmitty': 'smitty', 'goldsmitty': 'smitty', 'liberta': 'libertablackhawks',
         'astonvilla': 'astonvillaantigua', 'parham': 'parham', 'jenningsgrenades': 'grenades', 'cedargrovebluejays': 'bluejays',
         'bluejays': 'bluejays', 'policeantigua': 'policeantigua', 'urlingsgoldenstars': 'urlings', 'villalions': 'villalions',
         'swetes': 'swetes', 'fiveislands': 'fiveislands', 'johnhughes': 'johnhughes'}
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][k(r['clube'])] = r
tot = iguais = 0
for f in sorted(glob.glob('data/cache/revisao/ATG1/en_20*.json')):
    a = int(os.path.basename(f)[3:7]); temp = f'{a}/{str(a + 1)[2:]}'
    w = json.load(open(f, encoding='utf-8')).get('parse', {}).get('wikitext')
    if not w:
        print(temp, 'sem página'); continue
    w = w['*'] if isinstance(w, dict) else w
    blocos = re.findall(r'\{\{#invoke:\s*[Ss]ports table.*?\n\}\}', w, flags=re.S)
    if not blocos:
        print(temp, 'sem tabela'); continue
    b = max(blocos, key=lambda x: len(re.findall(r'name_\w+', x)))   # a da liga (a maior)
    b2 = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', r'\1', b)
    nomes = {s: v.strip() for s, v in re.findall(r'\|\s*name_(\w+)\s*=\s*([^|\n]+)', b2)}
    n_ok = n = 0
    for s, nome in nomes.items():
        g = lambda c: re.search(rf'\|\s*{c}_{s}\s*=\s*(-?\d+)', b)
        if not g('win'):
            continue
        ww = tuple(int(g(c)[1]) if g(c) else None for c in ('win', 'draw', 'loss', 'gf', 'ga'))
        kk = ALIAS.get(k(nome), k(nome))
        r = cf[temp].get(kk)
        n += 1; tot += 1
        if not r:
            print('  sem par:', temp, nome, ww); continue
        pw = tuple(int(r[c]) if r[c] else None for c in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))
        if pw == ww:
            n_ok += 1; iguais += 1
        else:
            print('  DIFERENTE', temp, r['clube'], 'pacote', pw, 'wiki', ww)
    print(temp, f'{len(blocos)} tabela(s); a da liga: {n_ok} de {n} iguais')
print('linhas conferidas:', tot, 'iguais:', iguais)
