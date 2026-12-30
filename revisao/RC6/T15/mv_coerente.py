"""RC6/T15 (30/12/2026; de RC6/T13, sem mudança de regra; saída em revisao/RC6/T15/). Antes: RC6/T13 (29/12/2026): "de onde veio / para onde foi" (EDS.mv) x acesso e rebaixamento (EDS.ac, EDS.rb) nas ligas
pedidas, em REF. Por edição de nível N: (a) rebaixado (rb) que no ano seguinte está no nível N ou acima ("ficou"/"subiu");
(b) clube com acesso (ac) que fica no nível N ou abaixo; (c) "subiu" (foi < N) sem estar em ac quando a edição tem ac
(a tela marca "a fonte não dá acesso"); (d) "caiu" (foi > N) sem estar em rb, quando a edição tem rb. E entre divisões:
(e) X na N com foi = M e o ano seguinte da M sem X na tabela (ou o inverso: veio). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T15/mv_coerente.py REF slug..."""
import json, subprocess, sys, collections
REF = sys.argv[1]
def D(s):
    r = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True)
    if r.returncode: return None
    t = r.stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
dados = {s: D(s) for s in sys.argv[2:]}
# quem jogou cada nível em cada ano (pela tabela), no conjunto pedido
por = collections.defaultdict(set)
for s, d in dados.items():
    n = d['CONF'].get('nivel')
    if n is None: continue
    pref = s.split('-')[0]
    for e in d['EDS']:
        for r in e['tab']: por[(pref, n, e['ano'])].add(r[0])
for s, d in dados.items():
    N = d['CONF'].get('nivel'); pref = s.split('-')[0]
    if N is None: continue
    c = collections.Counter(); ex = collections.defaultdict(list)
    for e in d['EDS']:
        rb, ac = set(e.get('rb') or []), e.get('ac')
        for r, m in zip(e['tab'], e.get('mv') or []):
            foi, veio = m[1], m[0]; aF = (m[3] if len(m) > 3 and m[3] else e['ano'] + 1); aV = (m[2] if len(m) > 2 and m[2] else e['ano'] - 1)
            k = None
            if r[0] in rb and foi is not None and foi > 0 and foi <= N: k = 'a rebaixado e ficou/subiu'
            elif ac is not None and r[0] in ac and foi is not None and foi >= N: k = 'b acesso e não subiu'
            elif ac is not None and foi is not None and 0 < foi < N and r[0] not in ac: k = 'c subiu sem acesso (aviso na tela)'
            elif rb and foi is not None and foi > N and r[0] not in rb: k = 'd caiu sem estar em rb'
            if k: c[k] += 1; ex[k].append((e['id'], r[0], r[1], m))
            for lado, v, a in (('foi', foi, aF), ('veio', veio, aV)):
                if v and v > 0 and (pref, v, a) in por and r[0] not in por[(pref, v, a)] and any((pref, v, a) == kk for kk in por):
                    c['e ' + lado + ' para nível sem o clube'] += 1; ex['e ' + lado + ' para nível sem o clube'].append((e['id'], r[0], v, a))
    print(s, 'nível', N, dict(c))
    for k, xs in sorted(ex.items()): print('   ', k, xs[:6], '...' if len(xs) > 6 else '')
