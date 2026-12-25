"""RC6/T6: site x GitHub (origin/main) para as dados/<slug>.js do seletor (index.html) e o index.html. Só leitura."""
import sys, os, re, time, hashlib, urllib.request, subprocess, collections
S = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else 'origin/main'
out = os.path.join(S, 'RC6', 'T6', 'site'); os.makedirs(out, exist_ok=True)
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
def git(p): return subprocess.run(['git', 'show', f'{REF}:{p}'], capture_output=True).stdout
idx = git('painel/index.html').decode('utf-8')
slugs = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
res = []
def cmp(nome, s, g):
    if s == g: return 'igual'
    if s.replace(b'\r\n', b'\n') == g.replace(b'\r\n', b'\n'): return 'igual-tirando-CRLF'
    return f'DIFERENTE site={len(s)} git={len(g)}'
b = get('https://clubeanalitico.pages.dev/'); open(os.path.join(out, 'index.html'), 'wb').write(b)
res.append(('index.html', cmp('index', b, git('painel/index.html'))))
for s in slugs:
    try:
        b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t6={int(time.time())}')
        open(os.path.join(out, s + '.js'), 'wb').write(b)
        res.append((s + '.js', cmp(s, b, git(f'painel/dados/{s}.js'))))
    except Exception as e: res.append((s + '.js', f'ERRO {e}'))
    time.sleep(0.5)
# nca-1
try:
    b = get('https://clubeanalitico.pages.dev/dados/nca-1.js'); res.append(('nca-1.js (fora)', f'responde {len(b)} bytes'))
except Exception as e: res.append(('nca-1.js (fora)', f'não responde: {e}'))
open('revisao/RC6/T6/site_hash.txt', 'w', encoding='utf-8').write(f'ref={REF} slugs={len(slugs)}\n' + '\n'.join(f'{a}\t{b}' for a, b in res) + '\n')
print(len(slugs), collections.Counter(b.split()[0] for a, b in res)); print([r for r in res if not r[1].startswith('igual')])
