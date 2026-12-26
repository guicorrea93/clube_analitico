"""Imprime o texto de uma página do ozfootball (uma linha por célula), com filtro opcional (regex) e contexto."""
import re, html, sys
sys.stdout.reconfigure(encoding='utf-8')
s = open(sys.argv[1], encoding='latin-1').read()
s = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', '', s)
s = re.sub(r'(?i)<br\s*/?>|</tr>|</p>|</td>|</th>|</h\d>|</div>', '\n', s)
s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ')
L = [x.strip() for x in s.split('\n') if x.strip()]
pat = sys.argv[2] if len(sys.argv) > 2 else None
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
for i, x in enumerate(L):
    if pat is None:
        print(x)
    elif re.search(pat, x):
        print(f'--- {i}')
        for y in L[max(0, i - ctx): i + ctx + 1]:
            print('   ', y)
