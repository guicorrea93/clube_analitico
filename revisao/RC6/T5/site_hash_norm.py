"""RC6/T5: os arquivos baixados do site (SCRATCH/RC6/T5/site) x o commit e733b0dc, com e sem a troca CRLF -> LF. Só leitura."""
import os, subprocess, sys, hashlib, urllib.request
S = sys.argv[1]; d = os.path.join(S, 'RC6', 'T5', 'site')
req = urllib.request.Request('https://clubeanalitico.pages.dev/', headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
open(os.path.join(d, 'index.html'), 'wb').write(urllib.request.urlopen(req, timeout=60).read())
res = []
for f in sorted(os.listdir(d)):
    p = 'painel/index.html' if f == 'index.html' else f'painel/dados/{f}'
    g = subprocess.run(['git', 'show', f'e733b0dc:{p}'], capture_output=True).stdout
    s = open(os.path.join(d, f), 'rb').read()
    res.append((f, 'igual' if s == g else 'igual-tirando-CRLF' if s.replace(b'\r\n', b'\n') == g.replace(b'\r\n', b'\n') else f'DIFERENTE site={len(s)} git={len(g)}'))
open('revisao/RC6/T5/site_hash.txt', 'w', encoding='utf-8').write('\n'.join(f'{a}\t{b}' for a, b in res) + '\n')
import collections; print(collections.Counter(b.split()[0] for a, b in res)); print([r for r in res if not r[1].startswith('igual')])
