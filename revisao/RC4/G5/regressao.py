# compara o pacote de 22/11 (antes das correções) com o de hoje: campeão, vice, 3º, nº de jogos, nº de clubes, J do 1º
import subprocess, csv, io, sys
from base import *
from collections import Counter, defaultdict
ANTES = {'chi-1': '209641ee~1', 'col-1': 'b8d739db~1', 'per-1': '55c70667~1', 'ecu-1': '4577457e~1'}
def old(slug, arq):
    t = subprocess.run(['git', '-C', RAIZ, 'show', f'{ANTES[slug]}:data/coleta/{slug}/pacote/{arq}.csv'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))
for s in sys.argv[1:] or ANTES:
    print('=====', s)
    eo = {e['temporada']: e for e in old(s, 'edicoes')}; en = {e['temporada']: e for e in pac(s, 'edicoes')}
    co = defaultdict(list); cn = defaultdict(list)
    for r in old(s, 'classificacao_final'): co[r['temporada']].append(r)
    for r in pac(s, 'classificacao_final'): cn[r['temporada']].append(r)
    jo = Counter(r['temporada'] for r in old(s, 'partidas')); jn = Counter(r['temporada'] for r in pac(s, 'partidas'))
    for t in sorted(set(eo) | set(en)):
        a, b = eo.get(t), en.get(t)
        if not a or not b: print('  edição', t, 'antes' if a else 'nova'); continue
        msgs = []
        for k in ('campeao', 'vice'):
            if a[k] != b[k]: msgs.append(f'{k}: {a[k]} -> {b[k]}')
        p3o = [r['clube'] for r in sorted(co[t], key=lambda r: int(r['posicao']))][:4]
        p3n = [r['clube'] for r in sorted(cn[t], key=lambda r: int(r['posicao']))][:4]
        if p3o[2:4] != p3n[2:4]: msgs.append(f'3º/4º: {p3o[2:4]} -> {p3n[2:4]}')
        if jo[t] != jn[t]: msgs.append(f'jogos {jo[t]} -> {jn[t]}')
        if len(co[t]) != len(cn[t]): msgs.append(f'clubes {len(co[t])} -> {len(cn[t])}')
        if msgs: print('  ', t, '; '.join(msgs))
