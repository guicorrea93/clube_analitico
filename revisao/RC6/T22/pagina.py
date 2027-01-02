"""RC6/T22 (02/01/2027; novo): texto de uma página guardada no commit (html sem as tags), com as linhas que casam com
os padrões (regex, sem distinguir maiúsculas) e N linhas em volta. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T22/pagina.py REV caminho N padrão ..."""
import sys, re, subprocess, html
rev, cam, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
b = subprocess.run(['git', 'show', f'{rev}:{cam}'], capture_output=True).stdout
for enc in ('utf-8', 'cp1252', 'latin-1'):
    try: t = b.decode(enc); break
    except UnicodeDecodeError: pass
t = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?is)<(script|style).*?</\1>', '', t)))
L = t.splitlines(); marca = set()
for i, l in enumerate(L):
    if any(re.search(p, l, re.I) for p in sys.argv[4:]): marca.update(range(max(0, i - n), min(len(L), i + n + 1)))
ult = -2
for i in sorted(marca):
    if i != ult + 1: print('----')
    print(f'{i:5d}: {L[i]}'); ult = i
