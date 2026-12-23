"""Revisão NZL2 (23/12/2026): tabelas de 2026 na Wikipédia en (módulo Sports table) x tabelas_publicadas.csv da nzl-2:
NRFL Championship ("2026 NRFL Leagues") e Central League 2 ("2026 New Zealand National League"). Só leitura.
Uso (raiz): python -I revisao/NZL2/wiki_2026.py"""
import csv
import difflib
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
tp = {}
for r in csv.DictReader(open('data/coleta/nzl-2/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['temporada'] == '2026':
        tp.setdefault(r['grupo'], []).append(r)


def blocos(arq):
    w = json.load(open(f'data/cache/revisao/NZL2/{arq}', encoding='utf-8'))['parse']['wikitext']['*']
    for m in re.finditer(r'\{\{\s*#invoke:\s*sports table', w, re.I):
        cab = re.findall(r'\n(=+[^=\n]+=+)', w[:m.start()])[-2:]
        fim = w.find('\n}}', m.start())
        txt = w[m.start():fim]
        ordem = re.search(r'team_order\s*=\s*([^\n|]+)', txt)
        ws = [t.strip() for t in ordem[1].split(',')] if ordem else re.findall(r'\|\s*team\d+\s*=\s*(\w+)', txt)
        nomes = dict(re.findall(r'name_(\w+)\s*=\s*([^\n|]+(?:\|[^\n|\]]+\]\])?)', txt))

        def v(k, t):
            x = re.search(rf'\b{k}_{t}\s*=\s*(\d+)', txt)
            return int(x[1]) if x else 0
        yield cab, [(re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', nomes.get(t, t)).strip(),
                     [v('win', t) + v('draw', t) + v('loss', t), v('win', t), v('draw', t), v('loss', t), v('gf', t),
                      v('ga', t)]) for t in ws]


for arq, grupo, chave in (('wiki_nrfl2026.json', 'NRFL Championship', 'Championship'),
                          ('wiki_cl2026.json', 'Central League 2', 'Central League 2')):
    pac = tp.get(grupo, [])
    for cab, linhas in blocos(arq):
        if not any(chave.lower() in c.lower() for c in cab):
            continue
        print(f'== {grupo}: {cab}; Wikipédia {len(linhas)} clubes, pacote {len(pac)}')
        ok = 0
        for i, (nm, wv) in enumerate(linhas, 1):
            best = max(pac, key=lambda r: difflib.SequenceMatcher(None, nm.lower(), r['nome_fonte'].lower()).ratio())
            pv = [int(best[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
            igual = pv == wv and int(best['posicao']) == i
            ok += igual
            print(f"  {i}. {nm:28s} wiki {wv}  pacote {best['posicao']}. {best['clube']} {pv} {'OK' if igual else 'DIF'}")
        print(f'  iguais: {ok}/{len(linhas)}')
        break
