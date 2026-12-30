"""INVF (30/12/2026): procura um termo no texto guardado da fonte de uma linha (com contexto)."""
import csv, sys, os, re, hashlib, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
C = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\cache\revisao\RC6\INVF'
ordem, i, termo = sys.argv[1], sys.argv[2], sys.argv[3]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 3
rows = {x['id']: x for x in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';')}
u = rows[i]['fonte']; f = os.path.join(C, hashlib.md5(u.encode()).hexdigest()[:12] + '.txt')
L = [l for l in open(f, encoding='utf-8').read().split('\n') if l.strip()]
print('##', i, u)
for k, l in enumerate(L):
    if re.search(termo, l, re.I):
        print('\n'.join('   ' + m[:140] for m in L[max(0, k - 1):k + n])); print('   ...')
