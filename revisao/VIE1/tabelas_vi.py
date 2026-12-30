"""Revisão VIE1 (30/12/2026): classificação final do pacote (extraído do commit) contra a tabela "Bảng xếp hạng" (módulo Sports
table) dos artigos da Wikipédia vi de cada temporada (cópias da coleta em data/coleta/vie-1/wikipedia/vi/; a coleta usou a vi
só para jogos de 1997-2003 e 2021-2023, não para as tabelas). Casa as linhas pelos números (V, E, D, GP, GC) e compara a ordem
e os rebaixados. Só leitura. Uso (raiz): python -I revisao/VIE1/tabelas_vi.py <pasta do pacote>"""
import csv, re, sys, glob, os
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
tot = defaultdict(int)
for f in sorted(glob.glob('data/coleta/vie-1/wikipedia/vi/*.txt')):
    s = os.path.basename(f)[:-4]
    t = s.replace('-', '/') if len(s) == 7 else s
    if t not in cf:
        continue
    w = open(f, encoding='utf-8').read()
    h = re.search(r'==\s*Bảng xếp hạng[^=\n]*==', w)
    i = w.find('Sports table', h.end() if h else 0)
    if i < 0:
        print(t, 'sem tabela'); continue
    j = w.find('}}</onlyinclude>', i)
    if j < 0:
        j = w.find('\n}}', i)
    b = w[i:j if j > 0 else i + 12000]
    mo = re.search(r'\|team_order\s*=\s*([^|\n]+)', b)
    if mo:
        ordem = [x.strip() for x in mo.group(1).split(',') if x.strip()]
    else:
        ordem = [x.strip() for x in re.findall(r'\|\s*team\d+\s*=\s*([^|\n]+)', b)]
    v = {}
    for k in ('win', 'draw', 'loss', 'gf', 'ga', 'adjust_points'):
        for a, n in re.findall(r'\|\s*' + k + r'_([^\s=]+)\s*=\s*(-?\d+)', b):
            v.setdefault(a.strip(), {})[k] = int(n)
    st = {a.strip(): x.strip() for a, x in re.findall(r'\|\s*status_([^\s=]+)\s*=\s*([A-Z]+)', b)}
    res = {a.strip(): x.strip() for a, x in re.findall(r'\|\s*result_?([^\s=]+)\s*=\s*([A-Za-z0-9]+)', b)}
    pk = {(int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra'])): r for r in cf[t]}
    difs = []
    for pos, a in enumerate(ordem, 1):
        x = v.get(a, {})
        k = (x.get('win'), x.get('draw'), x.get('loss'), x.get('gf'), x.get('ga'))
        r = pk.get(k)
        tot['linhas'] += 1
        if not r:
            difs.append(f'{pos}º {a} {k} sem linha igual no pacote'); tot['sem par'] += 1; continue
        if int(r['posicao']) != pos:
            difs.append(f"{a} vi {pos}º, pacote {r['posicao']}º {r['clube']}"); tot['posição'] += 1
        else:
            tot['iguais'] += 1
        rr = res.get(str(pos), res.get(a, ''))
        rel = rr.upper().startswith('REL') or st.get(a) == 'R'
        if rel != (r['situacao'] == 'rebaixado'):
            difs.append(f"{a} rebaixado vi {rel} ({rr or st.get(a)}) x pacote {r['situacao'] or '-'}"); tot['rebaixado'] += 1
    print(t, f'{len(ordem)} linhas (pacote {len(cf[t])})', 'OK' if not difs else '; '.join(difs))
print(dict(tot))
