"""Revisão BER1 (24/12/2026): compara partidas.csv da ber-1 entre o pacote original (ef539371) e o atual (56be6d25):
campos que mudaram, por edição, e cada intervalo "data entre ..." contra o cabeçalho da página da RSSSF (linha do fonte_id).
Só leitura (git show). Uso (raiz): python -I revisao/BER1/diff_56be6d25.py"""
import csv, io, subprocess, sys, re, html
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
def ler(commit):
    t = subprocess.run(['git', 'show', f'{commit}:data/coleta/ber-1/pacote/partidas.csv'], capture_output=True).stdout.decode('utf-8')
    return {r['id']: r for r in csv.DictReader(io.StringIO(t))}
a, b = ler('ef539371'), ler('56be6d25')
print('jogos', len(a), len(b), 'ids só no antigo', len(set(a) - set(b)), 'só no novo', len(set(b) - set(a)))
mud = Counter(); ed = Counter(); campos = Counter()
pags = {}
def linha(fid):
    _, p, n = fid.split(':')
    if p not in pags:
        pags[p] = html.unescape(re.sub(r'<[^>]+>', '', open(f'data/coleta/ber-1/rsssf/{p}.html', encoding='latin-1').read())).split('\n')
    tx = pags[p]; n = int(n)
    # cabeçalho de data mais próximo acima
    for k in range(n - 1, 0, -1):
        if re.search(r'\[[^\]]*\d', tx[k - 1]) or re.match(r'\s*Round', tx[k - 1]):
            return k, tx[k - 1].strip(), tx[n - 1].strip()
    return None, '', tx[n - 1].strip()
for i in sorted(set(a) & set(b)):
    x, y = a[i], b[i]
    dif = [c for c in x if x[c] != y.get(c)]
    if not dif:
        continue
    mud[tuple(dif)] += 1; ed[x['temporada']] += 1
    k, cab, ln = linha(y['fonte_id'])
    print(f"{y['temporada']} | {i} | {y['mandante']} x {y['visitante']} {y['gols_mandante']}-{y['gols_visitante']} | antes data={x['data']} | agora data={y['data']!r} | obs={y['observacao']!r} | cab l.{k}: {cab} | {ln}")
print(mud); print(ed)
