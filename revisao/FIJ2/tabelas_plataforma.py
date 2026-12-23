"""Revisão FIJ2 (23/12/2026): a tabela que a própria plataforma da federação/OFC publica (no mesmo HTML dos jogos, cache da
coleta data/coleta/fij-2/plataforma/) x a tabela calculada dos jogos do PACOTE (placar gravado) x a tabela publicada do pacote
(RSSSF). Mostra também o efeito de trocar os 5 "awd" pelo placar de campo. Só leitura.
Uso (raiz): python -I revisao/FIJ2/tabelas_plataforma.py"""
import csv, re, html, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/fij-2/'


def linhas(arq):
    raw = open(arq, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', raw, flags=re.S)
    return [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', t)).split('\n') if l.strip()]


def tabela_plat(ident):
    ls = linhas(P + f'plataforma/{ident}.html')
    out = {}
    for i, l in enumerate(ls):
        if l == '#' and ls[i + 1:i + 10] == ['Club', 'Tot', 'Won', 'Draw', 'Lost', 'G+', 'G-', 'GD', 'Pt']:
            k = i + 10
            while k + 9 < len(ls) and ls[k].isdigit():
                nome = ls[k + 1]
                v = ls[k + 2:k + 10]
                try:
                    out[nome] = [int(x) for x in (v[0], v[1], v[2], v[3], v[4], v[5], v[7])]
                except ValueError:
                    break
                k += 10
            break
    return out


CANON = {'Northland Tailevu FC': 'Tailevu North'}


def canon(n):
    return CANON.get(n, re.sub(r' FC$', '', n))


partidas = list(csv.DictReader(open(P + 'pacote/partidas.csv', encoding='utf-8')))
pub = defaultdict(dict)
for r in csv.DictReader(open(P + 'pacote/tabelas_publicadas.csv', encoding='utf-8')):
    pub[(r['temporada'], r['grupo'])][r['clube']] = [int(r[k]) if r[k] != '' else None for k in
                                                     ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]


def calc(temp, grupo, campo=False):
    t = defaultdict(lambda: [0] * 7)
    for j in partidas:
        if j['temporada'] != temp or j['grupo'] != grupo or j['fase'] != 'Primeira fase':
            continue
        if j['resultado_especial'] in ('n/p', 'abd'):
            continue
        gm, gv = j['gols_mandante'], j['gols_visitante']
        if campo and j['resultado_especial'] == 'awd':
            m = re.search(r'placar em campo (\d+)-(\d+)', j['observacao'])
            if m:
                gm, gv = m[1], m[2]
        if gm == '':
            continue
        gm, gv = int(gm), int(gv)
        for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
            r = t[c]
            r[0] += 1; r[4] += a; r[5] += b
            if a > b: r[1] += 1; r[6] += 3
            elif a == b: r[2] += 1; r[6] += 1
            else: r[3] += 1
    return dict(t)


for ident, temp, grupo in (('2019-vanua-levu', '2019', 'Vanua Levu'), ('2020-viti-levu', '2020', 'Viti Levu'),
                           ('2020-vanua-levu', '2020', 'Vanua Levu'), ('2024-viti-levu', '2024', 'Viti Levu'),
                           ('2024-vanua-levu', '2024', 'Vanua Levu'), ('2025-viti-levu', '2025', 'Viti Levu'),
                           ('2025-vanua-levu', '2025', 'Vanua Levu'), ('2026-viti-levu', '2026', 'Viti Levu'),
                           ('2026-vanua-levu', '2026', 'Vanua Levu')):
    tp = {canon(k): v for k, v in tabela_plat(ident).items()}
    tc, tcc, tr = calc(temp, grupo), calc(temp, grupo, True), pub.get((temp, grupo), {})
    print(f'== {temp} {grupo}: plataforma {len(tp)} linhas, publicada (pacote) {len(tr)}, calculada {len(tc)}')
    for c in sorted(set(tp) | set(tc) | set(tr)):
        a, b, cc, d = tp.get(c), tr.get(c), tc.get(c), tcc.get(c)
        marca = []
        if a and cc and a != cc: marca.append('PLAT!=JOGOS')
        if b and cc and b != cc: marca.append('PUB!=JOGOS')
        if a and b and a != b: marca.append('PLAT!=PUB')
        if d != cc: marca.append(f'campo={d}')
        print(f'  {c:20} plat={a} pub={b} jogos={cc} {" ".join(marca)}')
