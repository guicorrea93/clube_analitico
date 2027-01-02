"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; chi-1 de ec0e20ca para 2564bd5c8). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T22/). Antes: RC6/T20 (02/01/2027). Antes: RC6/T19 (30/12/2026): partidas.csv do pacote em A e em B (git), por (temporada, mandante, visitante, data, placar,
resultado_especial): o que saiu e o que entrou, sem olhar o id. Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/jogos_pacote.py A B slug ..."""
import csv, io, subprocess, sys, collections
A_, B_ = sys.argv[1:3]
def L(rev, s):
    r = subprocess.run(['git', 'show', f'{rev}:data/coleta/{s}/pacote/partidas.csv'], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8')))) if r.returncode == 0 else None
k = lambda r: (r['temporada'], r['mandante'], r['visitante'], r.get('data') or '', r['gols_mandante'], r['gols_visitante'], r.get('resultado_especial') or '')
for s in sys.argv[3:]:
    a, b = L(A_, s), L(B_, s)
    if a is None: print(s, 'sem pacote em A'); continue
    ca, cb = collections.Counter(map(k, a)), collections.Counter(map(k, b))
    sa, sb = ca - cb, cb - ca
    print(f'{s}: {len(a)} -> {len(b)}; saiu {sum(sa.values())} entrou {sum(sb.values())}')
    ob = {k(r): (r.get('observacao') or '')[:160] for r in b}; oa = {k(r): (r.get('observacao') or '')[:160] for r in a}
    for x in sorted(sa.elements()): print('   -', x, '|', oa.get(x, ''))
    for x in sorted(sb.elements()): print('   +', x, '|', ob.get(x, ''))
