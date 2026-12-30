"""INVF (30/12/2026): mostra, da fonte guardada, as primeiras linhas que começam com ano e as linhas com o ano de início da linha do inventário."""
import csv, sys, os, re, hashlib, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
C = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\cache\revisao\RC6\INVF'
ordem = sys.argv[1]; ids = sys.argv[2:]
rows = {x['id']: x for x in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';')}
for i in ids:
    x = rows[i]; u = x['fonte']
    f = os.path.join(C, hashlib.md5(u.encode()).hexdigest()[:12] + '.txt')
    L = [l.strip() for l in open(f, encoding='utf-8').read().split('\n') if l.strip()]
    yl = [l for l in L if re.match(r'^(1[89]\d\d|20[0-2]\d)', l)]
    print('=====', x['pos_conf'], i, x['inicio'], x['fim'], x['situacao'])
    for l in yl[:4]: print('   inicio-lista:', l[:150])
    for l in yl[-2:]: print('   fim-lista:', l[:150])
