"""Revisão NZL2 (23/12/2026): tabelas das ligas regionais na RSSSF (nzYY.html, baixadas pela coleta da nzl-1 em
data/coleta/nzl-1/rsssf/; a coleta da nzl-2 só usou delas os playoffs e Canterbury/Nelson 2023-2025) x
tabelas_publicadas.csv do pacote da nzl-2 (Ultimate NZ Soccer). Só leitura.

Para cada grupo do pacote com tabela, acha o bloco de tabela da RSSSF do mesmo ano com mais clubes em comum (pelo menos
metade) e compara linha a linha (J, V, E, D, GP, GC, Pts). Saída: revisao/NZL2/rsssf_tabelas.txt e
SCRATCH/RC6/NZL2/rsssf_tabelas.csv.
Uso (raiz): python -I revisao/NZL2/rsssf_tabelas.py
"""
import csv
import difflib
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path('.')
RS = RAIZ / 'data/coleta/nzl-1/rsssf'
P = RAIZ / 'data/coleta/nzl-2/pacote'
SCR = Path(r'C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub'
           r'\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6\NZL2')
LIN = re.compile(r'^\s*(\d+)\s*\.\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)')


def arq(ano):
    return RS / (f'nz{ano % 100:02d}.html' if ano < 2010 else f'nz{ano}.html')


def norm(s):
    s = s.lower()
    s = re.sub(r'\[.*?\]|\(.*?\)', ' ', s)
    s = s.replace('&', ' and ')
    s = re.sub(r"[.'`,/-]", ' ', s)
    rep = {'utd': 'united', 'mt': 'mount', 'chch': 'christchurch', 'univ': 'university', 'uni': 'university',
           'tech': 'technical', 'wbop': 'waibop', 'nth': 'north', 'sth': 'south', 'st': 'saint', 'afc': '',
           'fc': '', 'the': '', 'reserves': 'b', '2nds': 'b', 'res': 'b', 'ii': 'b', 'rov': 'rovers',
           'wmc': 'working mens club', 'wellington': 'wgtn'}
    ws = [rep.get(w, w) for w in s.split()]
    return ' '.join(w for w in ws if w)


def blocos(ano):
    f = arq(ano)
    if not f.exists():
        return []
    t = html.unescape(re.sub(r'<[^>]+>', '', f.read_text(encoding='latin-1')))
    out, cur, head = [], None, []
    prev = []
    for ln in t.splitlines():
        m = LIN.match(ln)
        if m and not re.search(r'\d+-\d+\s+\d+-\d+', ln[m.end(8):]):
            if cur is None:
                cur = {'cab': ' | '.join(prev[-3:]), 'linhas': []}
            cur['linhas'].append(dict(pos=int(m[1]), nome=m[2].strip(), j=int(m[3]), v=int(m[4]), e=int(m[5]),
                                      d=int(m[6]), gp=int(m[7]), gc=int(m[8]), pts=int(m[9]), txt=ln.strip()))
        else:
            if cur and ln.strip() and not re.fullmatch(r'[-=\s]+', ln):
                out.append(cur)
                cur = None
            if ln.strip() and not re.fullmatch(r'[-=\s]+', ln):
                prev.append(ln.strip()[:60])
    if cur:
        out.append(cur)
    return out


def score(a, b):
    a, b = norm(a), norm(b)
    if a == b:
        return 1.0
    wa, wb = set(a.split()), set(b.split())
    if wa and wb and (wa <= wb or wb <= wa) and ('b' in wa) == ('b' in wb):
        return 0.9
    return difflib.SequenceMatcher(None, a, b).ratio()


def emparelhar(rows, cands):
    """Emparelhamento guloso 1 a 1 (maior nota primeiro) entre as linhas do pacote e os nomes da RSSSF."""
    pares = []
    for i, r in enumerate(rows):
        for c in cands:
            s = max(score(r['nome_fonte'], c), score(r['clube'], c))
            if s >= 0.75:
                pares.append((s, i, c))
    pares.sort(key=lambda x: -x[0])
    out, usados = {}, set()
    for s, i, c in pares:
        if i not in out and c not in usados:
            out[i] = c
            usados.add(c)
    return out


tab = defaultdict(list)
for r in csv.DictReader(open(P / 'tabelas_publicadas.csv', encoding='utf-8')):
    tab[(int(r['temporada']), r['fase'], r['grupo'], r['fonte'])].append(r)

linhas_out, resumo = [], []
tot = dict(grupos=0, casados=0, linhas=0, iguais=0, dif=0, sem_par=0)
for (ano, fase, grupo, fonte), rows in sorted(tab.items()):
    if 'RSSSF' in fonte:
        continue   # a própria coleta tirou da RSSSF
    tot['grupos'] += 1
    bs = blocos(ano)
    melhor, mb = None, 0
    for b in bs:
        nomes = [x['nome'] for x in b['linhas']]
        k = len(emparelhar(rows, nomes))
        if k > mb:
            melhor, mb = b, k
    if not melhor or mb < max(3, len(rows) // 2):
        resumo.append(f'{ano} {grupo}: sem tabela na RSSSF ({len(bs)} blocos no arquivo; melhor {mb}/{len(rows)})')
        continue
    tot['casados'] += 1
    nomes = [x['nome'] for x in melhor['linhas']]
    por = {x['nome']: x for x in melhor['linhas']}
    nd = 0
    par = emparelhar(rows, nomes)
    for i, r in enumerate(rows):
        tot['linhas'] += 1
        c = par.get(i)
        if not c:
            tot['sem_par'] += 1
            linhas_out.append([ano, grupo, r['posicao'], r['clube'], 'sem par na RSSSF', '', melhor['cab']])
            continue
        x = por[c]
        a = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
        b = [x[k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc', 'pts')]
        pa = int(r['posicao'])
        if a == b and pa == x['pos']:
            tot['iguais'] += 1
        else:
            tot['dif'] += 1
            nd += 1
            linhas_out.append([ano, grupo, r['posicao'], r['clube'], '/'.join(map(str, a)),
                               f"{x['pos']}. {x['nome']} " + '/'.join(map(str, b)), melhor['cab']])
    resumo.append(f'{ano} {grupo}: RSSSF casada ({mb}/{len(rows)} clubes; {nd} linhas diferentes) [{melhor["cab"][:70]}]')

with open('revisao/NZL2/rsssf_tabelas.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(resumo) + '\n\n')
    for l in linhas_out:
        f.write('\t'.join(map(str, l)) + '\n')
    f.write(f'\n{tot}\n')
SCR.mkdir(parents=True, exist_ok=True)
with open(SCR / 'rsssf_tabelas.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['ano', 'grupo', 'pos_pacote', 'clube', 'pacote_J/V/E/D/GP/GC/P', 'rsssf', 'cabecalho_rsssf'])
    w.writerows(linhas_out)
print(tot)
