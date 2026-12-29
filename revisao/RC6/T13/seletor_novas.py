"""RC6/T13 (29/12/2026): entradas do seletor (index.html de REF) das competições dos 9 países da América do Sul: nome,
curto (nível), país, bandeira, grupo, período; e, nas que entraram de ANT para REF, se a bandeira existe em painel/bandeiras
de REF, se CONF.nivel do dados bate com o "curto" do seletor e com a divisão do slug (-2, -3) e se o nome do país casa.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/seletor_novas.py REF ANT"""
import json, re, subprocess, sys
REF, ANT = sys.argv[1:3]
def idx(rev): return subprocess.run(['git', 'show', f'{rev}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
def ent(rev): return {m['s']: m for m in (json.loads(x) for x in re.findall(r'\{"s": *"[a-z0-9-]+"[^{}]*\}', idx(rev)))}
A, B = ent(ANT), ent(REF)
band = set(subprocess.run(['git', 'ls-tree', '--name-only', REF, 'painel/bandeiras/'], capture_output=True, text=True).stdout.split())
def D(s):
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
paises = {}
for s, m in sorted(B.items()):
    if s.split('-')[0] not in ('per', 'chi', 'bol', 'par', 'ecu', 'col', 'arg', 'uru', 'ven'): continue
    paises.setdefault(s.split('-')[0], set()).add((m['pais'], m['pn'], m['band']))
    novo = s not in A
    if not novo and A[s] != m: print('MUDOU', s, A[s], '->', m)
    d = D(s); c = d['CONF']; nv = c.get('nivel'); suf = s.rsplit('-', 1)[1]
    ok = []
    if 'painel/' + m['band'].split('?')[0] not in band: ok.append('SEM BANDEIRA')
    if nv is not None and not m['curto'].startswith(f'{nv}ª'): ok.append(f'curto x nivel {nv}')
    if suf.isdigit() and nv != int(suf): ok.append(f'slug x nivel {nv}')
    if not suf.isdigit() and nv is not None: ok.append('copa com nivel')
    eds = [e['ano'] for e in d['EDS']]
    print('NOVA' if novo else '    ', s, '|', m['nome'], '|', m['curto'], '|', m['pais'], m['pn'], m['band'], '|', m['grupo'], '|', m['per'], '| nivel', nv, c.get('tipo'), '| eds', len(eds), min(eds), max(eds), ' '.join(ok))
print({k: sorted(v) for k, v in paises.items()})
print('saíram do seletor:', sorted(set(A) - set(B)), 'entraram:', len(set(B) - set(A)), 'mudaram:', sorted(s for s in set(A) & set(B) if A[s] != B[s]))
