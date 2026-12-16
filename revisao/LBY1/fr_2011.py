"""Revisão LBY1: 2010/11 (sem jogos no pacote): tabela de confrontos da Wikipédia fr (fr_..._2010-2011.json) somada x
tabela no abandono da RSSSF guardada no pacote (tabelas_publicadas.csv) x jogos do Soccerway (sw_2010-2011.html).
Só leitura. Uso (raiz): python -I revisao/LBY1/fr_2011.py"""
import json, re, sys, csv
from collections import defaultdict
sys.path.insert(0, 'revisao/LBY1')
import comparar_frwiki as C
from sw_ler import jogos
from sw_x_pacote import NOME
sys.stdout.reconfigure(encoding='utf-8')
w = json.load(open('data/cache/revisao/LBY1/fr_Championnat_de_Libye_de_football_2010-2011.json', encoding='utf-8'))['parse']['wikitext']
bl = re.search(r'\{\{Foot résultat début\|([^}]*)\}\}(.*?)\|\}', w, re.S)
rows = re.findall(r'\{\{Foot résultat\s*\|\s*\[\[([^\]]+)\]\]\s*\|([^}]*)\}\}', bl.group(2))
rn = [C.nome(r[0]) for r in rows]
res = {}
for i, (cl, cel) in enumerate(rows):
    for k, x in enumerate([x.strip() for x in cel.split('|')][:len(rn)]):
        m = re.fullmatch(r'(\d+)\s*[-–]\s*(\d+)', x)
        if m and k != i:
            res[(rn[i], rn[k])] = (int(m.group(1)), int(m.group(2)))
t = defaultdict(lambda: [0] * 6)
for (a, b), (ga, gb) in res.items():
    for x, y, p, q in ((a, b, ga, gb), (b, a, gb, ga)):
        r = t[x]; r[0] += 1; r[4] += p; r[5] += q; r[1 if p > q else 2 if p == q else 3] += 1
pub = {r['clube']: [int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
       for r in csv.DictReader(open('data/coleta/lby-1/pacote/tabelas_publicadas.csv', encoding='utf-8')) if r['temporada'] == '2010/11'}
iguais = 0
for c in sorted(set(pub) | set(t)):
    eq = pub.get(c) == t.get(c)
    iguais += eq
    if not eq:
        print('difere', c, 'RSSSF', pub.get(c), 'matriz fr', t.get(c))
print(f'matriz fr: {len(res)} jogos; {iguais} de {len(set(pub) | set(t))} clubes iguais à tabela da RSSSF')
sw = {(NOME.get(j['m']), NOME.get(j['v'])): j for j in jogos('data/cache/revisao/LBY1/sw_2010-2011.html')}
ig = sum(1 for k, j in sw.items() if j['g'] and res.get(k) == j['g'])
print(f'Soccerway: {len(sw)} jogos; {ig} com o placar igual ao da matriz fr; sem par na matriz: {[k for k in sw if k not in res][:5]}')
