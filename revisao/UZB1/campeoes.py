"""Revisão UZB1: campeão, vice e 3º do pacote x lista "Все победители и призёры" da Wikipédia ru (1992-2025) e, para
2026, a tabela refeita dos 240 jogos do transfermarkt. Uso (raiz): python -I revisao/UZB1/campeoes.py > revisao/UZB1/campeoes.txt"""
import csv, re, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/UZB1')
import ru, tm
from baixar_wiki import wikitext
from tm_nomes import TM
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/uzb-1/pacote/'
ed = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][int(r['posicao'])] = r['clube']
w = wikitext('ru', 'Чемпионат Узбекистана по футболу')
s = w[w.find('== Все победители'): w.find('== Количество титулов')]
ok = 0
for bloco in re.split(r'\n\|-[^\n]*', s)[1:]:
    m = re.search(r'Чемпионат Узбекистана по футболу (\d{4})', bloco)
    if not m:
        continue
    a = m.group(1)
    links = re.findall(r'\[\[[^\]]+\]\]', bloco)[1:]
    cl = [ru.clube(x, int(a)) for x in links]
    if a == '1992':
        camp, vice, ter = cl[0], '', cl[1]   # "rowspan": Pakhtakor, Sogdiana (3º); o Neftchi vem no bloco seguinte
    else:
        camp, vice, ter = (cl + ['', '', ''])[:3]
    p = (ed[a]['campeao'], ed[a]['vice'], cf[a].get(3, ''))
    r = (camp, vice, ter)
    igual = p == r or (a == '1992' and p[0] == camp and p[2] == ter)
    ok += igual
    print(a, 'pacote', p, '| ru', r, '' if igual else '  <<<')
print('iguais', ok)
# 2026 pelo transfermarkt
t = defaultdict(lambda: [0, 0, 0, 0])
for j in tm.ler('data/cache/revisao/UZB1/tm_2025.html'):
    m, v = TM[j['m']], TM[j['v']]
    if j['gm'] is None:
        continue
    for c, a_, b_ in ((m, j['gm'], j['gv']), (v, j['gv'], j['gm'])):
        t[c][0] += 3 if a_ > b_ else 1 if a_ == b_ else 0
        t[c][1] += a_ - b_; t[c][2] += a_; t[c][3] += 1
o = sorted(t, key=lambda c: (-t[c][0], -t[c][1], -t[c][2]))
print('2026 pelo transfermarkt:', [(c, t[c]) for c in o[:4]], '| pacote', ed['2026']['campeao'], ed['2026']['vice'], cf['2026'][3])
