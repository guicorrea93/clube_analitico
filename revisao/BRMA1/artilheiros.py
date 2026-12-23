"""Revisão BRMA1/BRSE1 (23/12/2026): artilheiros do pacote x o artilheiro do resumo do Futebol Nacional (D-75: artilheiro só
com 2 fontes). Só leitura. Uso (raiz): python -I revisao/BRMA1/artilheiros.py bra-ma-1|bra-se-1"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
SLUG = sys.argv[1]
PRE = {'bra-ma-1': 'BRMA1', 'bra-se-1': 'BRSE1'}[SLUG]


def k(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s)


art = defaultdict(list)
for r in csv.DictReader(open(RAIZ / 'data' / 'coleta' / SLUG / 'pacote' / 'artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)
fn = {}
for r in json.loads((RAIZ / 'revisao' / PRE / 'fn_resumo.json').read_text(encoding='utf-8')):
    if r['artilheiro'] not in ('', '-') and r['temporada'][:4].isdigit():
        fn.setdefault(r['temporada'][:4], r['artilheiro'])
fontes = defaultdict(int)
bate = nao = so_pac = so_fn = 0
for t in sorted(set(art) | set(fn)):
    pac = art.get(t, [])
    for r in pac:
        fontes[r['fonte']] += 1
    f = fn.get(t)
    if not pac:
        so_fn += 1
        print(t, 'SÓ NO FN:', f)
        continue
    if not f:
        so_pac += 1
        continue
    m = re.search(r'(\d+) gols?', f)
    gf = m[1] if m else ''
    nomes_fn = [k(x) for x in re.split(r',| e ', re.sub(r'\([^)]*\)|\d+ gols?', '', f)) if x.strip()]
    ok = any(k(r['jogador']) in nomes_fn or any(n and (n in k(r['jogador']) or k(r['jogador']) in n) for n in nomes_fn) for r in pac)
    okg = any(r['gols'] == gf for r in pac)
    if ok and okg:
        bate += 1
    else:
        nao += 1
        print(t, 'DIFERE: pacote', '; '.join(f"{r['jogador']} ({r['clube']}) {r['gols']}" for r in pac), '| FN:', f)
print(f'\nbate {bate}; difere {nao}; só no pacote (FN sem artilheiro) {so_pac}; só no FN {so_fn}')
print('fontes das linhas do pacote:', dict(fontes))
