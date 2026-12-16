"""Revisão MTN1: 1º, 2º e 3º das tabelas da Wikipédia fr (fase final nas temporadas com fases) x campeão e vice do pacote.
Uso (raiz): python -I revisao/MTN1/vices_frwiki.py"""
import sys, re, glob, csv, io, contextlib
sys.path.insert(0, 'revisao/MTN1')
sys.stdout.reconfigure(encoding='utf-8')
_out = sys.stdout
sys.stdout = open(__import__('os').devnull, 'w', encoding='utf-8')
sys.stdout.reconfigure = lambda **k: None
from comparar_frwiki import clube
sys.stdout = _out
eds = {e['temporada']: e for e in csv.DictReader(open('data/coleta/mtn-1/pacote/edicoes.csv', encoding='utf-8'))}
cf = {}
for r in csv.DictReader(open('data/coleta/mtn-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], {})[r['clube']] = r
ig = n = 0
for f in sorted(glob.glob('data/coleta/mtn-1/wikipedia/fr_*.txt')):
    rot = f.replace(chr(92), '/').split('/')[-1][3:-4]
    if rot == 'liga':
        continue
    t = rot if '-' not in rot else rot[:4] + '/' + rot[-2:]
    w = open(f, encoding='utf-8').read()
    tabs = [re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*$', x.split('{{Classement fin')[0], re.M)
            for x in w.split('Foot classement début')[1:]]
    tabs = [x for x in tabs if x]
    nm = lambda x: clube(re.split(r'\|(?![^\[]*\]\])', x)[0], t, cf[t])
    cand = [x for x in tabs if nm(x[0][1]) == eds[t]['campeao']] or [x for x in tabs if x[0][0] == '1']
    t1 = cand[-1]
    p = {pos: nm(resto) for pos, resto in t1}
    ok = (p.get('1'), p.get('2')) == (eds[t]['campeao'], eds[t]['vice'])
    n += 1; ig += ok
    print(('   ' if ok else ' * ') + f"{t}: fr 1º {p.get('1')}, 2º {p.get('2')}, 3º {p.get('3')} | pacote {eds[t]['campeao']} / {eds[t]['vice']}")
print('iguais', ig, 'de', n)
