"""RC6/T7 (cópia do T6): site x GitHub (933b90a6) para as dados/<slug>.js da LIBERADAS (gerador) e do seletor (index.html)
e o index.html, com sha256. Só leitura. Saída: revisao/RC6/T7/site_hash.txt."""
import sys, os, re, time, hashlib, urllib.request, subprocess, collections, ast
S = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else '933b90a6'
out = os.path.join(S, 'RC6', 'T7', 'site'); os.makedirs(out, exist_ok=True)
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
def git(p): return subprocess.run(['git', 'show', f'{REF}:{p}'], capture_output=True).stdout
idx = git('painel/index.html').decode('utf-8')
sel = set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx))
ger = git('gerar_dashboard_v2.py').decode('utf-8')
m = re.search(r'^LIBERADAS = (\{.*?\})', ger, re.S | re.M); lib = ast.literal_eval(m.group(1))
h = lambda b: hashlib.sha256(b.replace(b'\r\n', b'\n')).hexdigest()[:16]
res = []
def cmp(s, g):
    if s == g: return 'igual'
    if s.replace(b'\r\n', b'\n') == g.replace(b'\r\n', b'\n'): return 'igual-tirando-CRLF'
    return f'DIFERENTE site={len(s)} git={len(g)}'
b = get(f'https://clubeanalitico.pages.dev/?t7={int(time.time())}'); g = git('painel/index.html')
res.append(('index.html', cmp(b, g), h(b), h(g)))
for s in sorted(lib | sel):
    try:
        b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t7={int(time.time())}'); g = git(f'painel/dados/{s}.js')
        open(os.path.join(out, s + '.js'), 'wb').write(b)
        res.append((s + '.js', cmp(b, g), h(b), h(g)))
    except Exception as e: res.append((s + '.js', f'ERRO {e}', '', ''))
    time.sleep(0.3)
open('revisao/RC6/T7/site_hash.txt', 'w', encoding='utf-8').write(
    f'ref={REF} LIBERADAS={len(lib)} seletor={len(sel)} so_LIBERADAS={sorted(lib - sel)} so_seletor={sorted(sel - lib)}\n'
    + '\n'.join('\t'.join(r) for r in res) + '\n')
print(len(lib), len(sel), sorted(lib - sel), sorted(sel - lib), collections.Counter(r[1].split()[0] for r in res)); print([r for r in res if not r[1].startswith('igual')])
