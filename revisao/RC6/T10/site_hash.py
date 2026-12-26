"""RC6/T10 (de RC6/T9/site_hash.py): site x GitHub (5a862453) para index.html, as dados/<slug>.js da LIBERADAS (gerador) e do
seletor (index.html), as de 82cbcee8 (para ver se alguma saiu) e as bandeiras de painel/bandeiras/. Também pede ao site as
competições que estão em data/coleta e fora da LIBERADAS (não podem estar no ar). sha256 sem CRLF. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T10/site_hash.py SAIDA [REF]. Saída: revisao/RC6/T10/site_hash.txt e SAIDA/site/<slug>.js"""
import sys, os, re, time, hashlib, urllib.request, urllib.error, subprocess, collections, ast
S = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else '5a862453'
out = os.path.join(S, 'site'); os.makedirs(out, exist_ok=True)
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60); return r.status, r.headers.get('content-type', ''), r.read()
    except urllib.error.HTTPError as e: return e.code, '', b''
def git(rev, p):
    r = subprocess.run(['git', 'show', f'{rev}:{p}'], capture_output=True); return r.stdout if r.returncode == 0 else None
def ls(rev, p): return [x.split('/')[-1] for x in subprocess.run(['git', 'ls-tree', '--name-only', rev, p + '/'], capture_output=True, text=True).stdout.split()]
idx = git(REF, 'painel/index.html').decode('utf-8')
sel = set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx))
ger = git(REF, 'gerar_dashboard_v2.py').decode('utf-8')
lib = ast.literal_eval(re.search(r'^LIBERADAS = (\{.*?\})', ger, re.S | re.M).group(1))
antes = {x[:-3] for x in ls('82cbcee8', 'painel/dados')}
agora = {x[:-3] for x in ls(REF, 'painel/dados')}
h = lambda b: hashlib.sha256(b.replace(b'\r\n', b'\n')).hexdigest()[:16]
def cmp(s, g):
    if g is None: return 'SEM-NO-GIT'
    if s == g: return 'igual'
    if s.replace(b'\r\n', b'\n') == g.replace(b'\r\n', b'\n'): return 'igual-tirando-CRLF'
    return f'DIFERENTE site={len(s)} git={len(g)}'
res = []
t = int(time.time())
st, ct, b = get(f'https://clubeanalitico.pages.dev/?t10={t}'); res.append(('index.html', cmp(b, git(REF, 'painel/index.html')), h(b), ''))
for s in sorted(lib | sel | antes | agora):
    st, ct, b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t10={t}'); g = git(REF, f'painel/dados/{s}.js')
    js = st == 200 and b.lstrip()[:1] != b'<'
    if js: open(os.path.join(out, s + '.js'), 'wb').write(b)
    res.append((s + '.js', cmp(b, g) if js else f'FORA-DO-SITE http={st}', h(b) if js else '', h(g) if g else '',
                ('LIB' if s in lib else '') + (' SEL' if s in sel else '') + (' 82C' if s in antes else '')))
    time.sleep(0.2)
for f in sorted(ls(REF, 'painel/bandeiras')):
    st, ct, b = get(f'https://clubeanalitico.pages.dev/bandeiras/{f}?t10={t}')
    res.append(('bandeiras/' + f, cmp(b, git(REF, f'painel/bandeiras/{f}')) if st == 200 else f'ERRO http={st}', h(b), ''))
    time.sleep(0.1)
fora = sorted(set(os.listdir('data/coleta')) - lib - {'comum'} - {x for x in os.listdir('data/coleta') if x.startswith('comum')})
for s in fora:
    st, ct, b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t10={t}')
    js = st == 200 and b.lstrip()[:1] != b'<'
    res.append(('fora-LIB/' + s + '.js', 'NO-AR!' if js else f'fora-do-site http={st}', h(b) if js else '', ''))
    time.sleep(0.1)
open('revisao/RC6/T10/site_hash.txt', 'w', encoding='utf-8').write(
    f'ref={REF} LIBERADAS={len(lib)} seletor={len(sel)} so_LIBERADAS={sorted(lib - sel)} so_seletor={sorted(sel - lib)} '
    f'dados_82cbcee8={len(antes)} dados_ref={len(agora)} sairam={sorted(antes - agora)} entraram={sorted(agora - antes)} fora_LIB={len(fora)}\n'
    + '\n'.join('\t'.join(r) for r in res) + '\n')
print(len(lib), len(sel), sorted(lib - sel), sorted(sel - lib), sorted(antes - agora), len(agora - antes))
print(collections.Counter(r[1].split()[0] for r in res)); print([r for r in res if not (r[1].startswith('igual') or r[1].startswith('fora-do-site'))])
