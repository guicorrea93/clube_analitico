"""Revisão HUN1: classificação final do pacote x tabela final do magyarfutball.hu (posição a posição).
Uso (raiz): python -I revisao/HUN1/comparar_mf.py > SCRATCH/HUN1/comparar_mf.txt"""
import csv, json, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
mf = json.load(open('data/cache/revisao/HUN1/mf_tabelas.json', encoding='utf-8'))
cf = defaultdict(list)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {r['temporada']: r for r in csv.DictReader(open('data/coleta/hun-1/pacote/edicoes.csv', encoding='utf-8'))}


def num(x):
    x = x.replace('–', '0').replace('-', '0').strip()
    m = re.match(r'-?\d+', x)
    return int(m.group(0)) if m else None


iguais = dif = 0
resumo = []
for t, e in eds.items():
    m = mf.get(t)
    if not m:
        print(t, 'SEM MF')
        continue
    rows = []
    for l in m['linhas']:
        tds = l['tds']
        g = re.findall(r'\d+', tds[6])
        rows.append({'pos': num(tds[0]), 'nome': tds[1], 'j': num(tds[2]), 'v': num(tds[3]), 'e': num(tds[4]),
                     'd': num(tds[5]), 'gp': int(g[0]) if g else None, 'gc': int(g[1]) if len(g) > 1 else None,
                     'p': num(tds[7]), 'red': 'red' in l['classe']})
    pk = sorted(cf[t], key=lambda r: int(r['posicao']))
    ok_t = True
    linhas = []
    camp_mf = rows[0]['nome'] if rows else ''
    vice_mf = rows[1]['nome'] if len(rows) > 1 else ''
    for i, r in enumerate(pk):
        q = rows[i] if i < len(rows) else None
        a = [int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
        b = [q[k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc', 'p')] if q else None
        reb = r['situacao'] == 'rebaixado'
        flag = []
        if b != a:
            flag.append('NUM')
        if q and reb != q['red']:
            flag.append('REB' if reb else 'RED-MF')
        if flag:
            ok_t = False
        linhas.append(f"  {r['posicao']:>2} {r['clube'][:22]:22} {a} {'R' if reb else ' '} | {q['nome'][:28] if q else '-':28} {b} {'R' if q and q['red'] else ' '} {' '.join(flag)}")
    if len(rows) != len(pk):
        ok_t = False
        linhas.append(f'  linhas: pacote {len(pk)} x mf {len(rows)}')
    if ok_t:
        iguais += 1
    else:
        dif += 1
    print(f"### {t} campeão {e['campeao']} / vice {e['vice']} | mf: {camp_mf} / {vice_mf} | {m['url']} {'OK' if ok_t else 'DIFERE'}")
    if not ok_t:
        print('\n'.join(linhas))
        if m['notas']:
            print('  notas mf:', m['notas'][:600])
print('temporadas iguais', iguais, 'diferentes', dif)
