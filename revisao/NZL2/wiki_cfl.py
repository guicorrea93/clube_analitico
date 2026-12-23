"""Revisão NZL2 (23/12/2026): tabelas da Central Federation League na Wikipédia en (2021-2024, wikitable)
x tabelas_publicadas.csv da nzl-2. Só leitura. Uso (raiz): python -I revisao/NZL2/wiki_cfl.py"""
import csv
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
w = json.load(open('data/cache/revisao/NZL2/wiki_cfl.json', encoding='utf-8'))['parse']['wikitext']['*']
tp = {}
for r in csv.DictReader(open('data/coleta/nzl-2/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['grupo'] == 'Central Federation League':
        tp.setdefault(r['temporada'], []).append(r)


def num(x):
    x = re.sub(r'[^0-9-]', '', x)
    return int(x) if x not in ('', '-') else None


for m in re.finditer(r'=+\s*(\d{4}) Federation League Table\s*=+(.*?)(?=\n==)', w, re.S):
    ano, txt = m[1], m[2]
    pac = tp.get(ano, [])
    linhas = [ln for ln in txt.split('\n') if ln.startswith('|align=left|')]
    print(f'== {ano}: Wikipédia {len(linhas)} clubes, pacote {len(pac)}')
    for i, ln in enumerate(linhas, 1):
        c = [x.strip() for x in ln[len('|align=left|'):].split('||')]
        nm = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c[0]).strip()
        wv = [num(x) for x in c[1:7]]
        chave = nm.lower().replace('reserves', '').split()
        cand = [r for r in pac if all(k in (r['nome_fonte'] + ' ' + r['clube']).lower() for k in chave[:2])]
        pv = ([int(cand[0][k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
              if cand else None)
        ok = pv is not None and all(a is None or a == b for a, b in zip(wv, pv))
        print(f"  {i}. {nm:34s} wiki {wv}  pacote "
              f"{cand[0]['posicao'] + '. ' + cand[0]['clube'] if cand else '-'} {pv} {'OK' if ok else 'DIF'}")
