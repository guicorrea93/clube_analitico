"""RC6/T16 (30/12/2026): jogos de clubes pelo NOME em painel/dados/<slug>.js de A e de B (EDS/*/jogos + xj + sp), por
competição: os jogos do nome antigo em A têm de estar com o nome novo em B (mesmo adversário, placar, edição), sem perder nenhum.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T16/jogos_clube.py A B 'antigo=novo;...' slug ..."""
import json, subprocess, sys, collections
A_, B_, M = sys.argv[1:4]; mp = dict(x.split('=') for x in M.split(';'))
def P(rev, s):
    r = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True)
    t = r.stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
def jogos(d, nomes):
    c = collections.Counter()
    for e in d['EDS']:
        n = [r[0] for r in e['tab']]
        for g in e['jogos']: x = (n[g[1]], n[g[2]], g[3], g[4])
        for g in e['jogos'] + e.get('xj', []):
            m, v = (n[g[1]], n[g[2]]) if isinstance(g[1], int) else (g[1], g[2])
            if m in nomes or v in nomes: c[(e['ano'], e.get('t'), m, v, g[3], g[4])] += 1
        for g in e.get('sp', []):
            if g[1] in nomes or g[2] in nomes: c[(e['ano'], e.get('t'), g[1], g[2], 'sp', g[3])] += 1
    return c
novos = set(mp.values())
for s in sys.argv[4:]:
    A, B = P(A_, s), P(B_, s)
    ja = jogos(A, set(mp) | novos); jb = jogos(B, set(mp) | novos)
    ja_tr = collections.Counter({(a, t, mp.get(m, m), mp.get(v, v), x, y): k for (a, t, m, v, x, y), k in ja.items()})
    antigos_em_B = sum(k for (a, t, m, v, x, y), k in jb.items() if m in mp or v in mp)
    print(s, 'A(antigo+novo)=', sum(ja.values()), 'antigo em A=', sum(k for (a, t, m, v, x, y), k in ja.items() if m in mp or v in mp),
          'B(novo)=', sum(jb.values()), 'antigo em B=', antigos_em_B, 'só A(traduzido):', sum((ja_tr - jb).values()), list(ja_tr - jb)[:4],
          'só B:', sum((jb - ja_tr).values()), list(jb - ja_tr)[:4])
    print('   PART antigo/novo A:', [k for k in A.get('PART', {}) if k in mp or k in novos], 'B:', [k for k in B.get('PART', {}) if k in mp or k in novos])
