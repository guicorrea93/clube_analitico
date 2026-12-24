"""RC6 T4 (cópia adaptada de revisao/RC5/site_hash.py): site x HEAD nas 31 da Oceania + index.html. Só leitura.
Uso: python revisao/RC6/T4/site_hash.py SCRATCH"""
import sys, os, time, hashlib, urllib.request, urllib.error, subprocess
S = sys.argv[1]; out = os.path.join(S, 'RC6', 'T4', 'site'); os.makedirs(out, exist_ok=True)
OC = "nzl-1 nzl-2 nzl-copa tuv-1 tuv-copa kir-1 sol-1 sol-copa fij-1 fij-2 fij-copa ncl-1 ncl-2 ncl-copa tah-1 tah-2 tah-copa cok-1 cok-copa sam-1 sam-2 sam-copa asa-1 asa-2 asa-copa tga-1 tga-2 tga-copa van-1 van-2 png-1".split()
H = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
res = []
def baixa(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60).read(), None
    except urllib.error.HTTPError as e:
        return None, f'HTTP {e.code}'
for s in OC:
    f = f'{s}.js'
    git = subprocess.run(['git', 'show', f'HEAD:painel/dados/{f}'], capture_output=True)
    loc = git.stdout if git.returncode == 0 else None
    b, err = baixa(f'https://clubeanalitico.pages.dev/dados/{f}?r={int(time.time())}')
    if b is not None:
        open(os.path.join(out, f), 'wb').write(b)
    if loc is None and b is None: r = f'ausente nos dois (site {err})'
    elif loc is None: r = f'só no site ({len(b)} bytes; começa {b[:60]!r})'
    elif b is None: r = f'ERRO site {err}'
    else: r = 'igual' if hashlib.sha1(b).digest() == hashlib.sha1(loc).digest() else f'DIFERENTE site={len(b)} git={len(loc)}'
    res.append((f, r)); time.sleep(1)
b, err = baixa('https://clubeanalitico.pages.dev/')
loc = subprocess.run(['git', 'show', 'HEAD:painel/index.html'], capture_output=True).stdout
res.append(('index.html', 'igual' if b == loc else f'DIFERENTE site={len(b or b"")} git={len(loc)} {err or ""}'))
if b: open(os.path.join(out, 'index.html'), 'wb').write(b)
open(os.path.join(S, 'RC6', 'T4', 'site_hash.txt'), 'w', encoding='utf-8').write('\n'.join(f'{a}\t{b}' for a, b in res))
import collections; print(collections.Counter(b.split()[0] for a, b in res)); print([r for r in res if r[1] != 'igual'])
# 2ª passada: o site serve os arquivos com fim de linha CRLF (publicado da pasta do Windows); compara sem os \r
res2 = []
for a, r in res:
    p = os.path.join(out, a)
    if not os.path.exists(p) or a == 'ncl-2.js':
        res2.append((a, r)); continue
    loc = subprocess.run(['git', 'show', f'HEAD:painel/{"dados/" if a.endswith(".js") else ""}{a}'], capture_output=True).stdout
    b = open(p, 'rb').read()
    res2.append((a, 'igual sem CRLF' if b.replace(b'\r\n', b'\n') == loc.replace(b'\r\n', b'\n') else r))
open(os.path.join(S, 'RC6', 'T4', 'site_hash.txt'), 'w', encoding='utf-8').write('\n'.join(f'{a}\t{b}' for a, b in res2))
print(collections.Counter(b for a, b in res2)); print([r for r in res2 if not r[1].startswith('igual')])
