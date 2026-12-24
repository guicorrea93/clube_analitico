"""Revisão GRN1 (24/12/2026): tabelas de classificação das páginas de temporada da Wikipédia en (cache em
data/cache/revisao/GRN1/wiki_en_<temporada>.html) x classificacao_final.csv do pacote da grn-1. Casa pelo nome (mapa abaixo).
Só leitura. Uso (raiz): python -I revisao/GRN1/wiki_tabelas.py"""
import csv, html, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/GRN1/'
ED = {'2014': '2014', '2015': '2015', '2016': '2016', '2017-18': '2017/18', '2018-19': '2018/19'}
MAPA = [('paradise', 'Paradise FC'), ('hurrican', 'Hurricanes FC'), ('hard rock', 'Hard Rock FC'), ('john', "St. John's Sports"),
        ('queens park|qpr', 'Queens Park Rangers'), ('gbss|grenada boys', 'GBSS'), ('fontenoy', 'Fontenoy United'),
        ('eagles', 'Eagles Super Strikers'), ('chantimelle', 'Chantimelle FC'), ('mount rich', 'Mount Rich SC'),
        ('boca', 'Boca Juniors (Granada)'), ('gouyave', 'Gouyave FC'), ('happy hill', 'Happy Hill SC'), ('five stars', 'Five Stars'),
        ('hampshire', 'New Hampshire United'), ('spartans', 'SAB Spartans'), ('marryshow|tamcc', 'TAMCC'), ('camerhogne', 'FC Camerhogne'),
        ('police', 'Police (Granada)')]
def nome(s):
    s = s.lower()
    for rx, n in MAPA:
        if re.search(rx, s): return n
    return '?' + s
def cel(x):
    x = re.sub(r'(?s)<sup.*?</sup>', '', x)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
pac = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/grn-1/pacote/classificacao_final.csv', encoding='utf-8')):
    pac[r['temporada']][r['clube']] = r
tot = ok = 0
for arq, t in ED.items():
    h = open(C + f'wiki_en_{arq}.html', encoding='utf-8').read()
    linhas = []
    for tr in re.findall(r'(?s)<tr\b.*?</tr>', h):
        cs = [cel(c) for c in re.findall(r'(?s)<t[hd]\b[^>]*>(.*?)</t[hd]>', tr)]
        if len(cs) >= 10 and re.fullmatch(r'\d{1,2}', cs[0]) and re.fullmatch(r'\d{1,2}', cs[2] or ''):
            linhas.append(cs)
    vistos = set()
    print('==', t, len(linhas), 'linhas na Wikipédia')
    for cs in linhas:
        n = nome(re.sub(r'\(.\)', '', cs[1]))
        if n in vistos: continue
        vistos.add(n)
        w = [int(cs[0])] + [int(x) for x in cs[2:6]] + [int(x) for x in cs[6:8]] + [int(re.sub(r'\D', '', cs[9]) or 0)]
        p = pac[t].get(n)
        if not p:
            print('  SEM NO PACOTE', n, w); tot += 1; continue
        pv = [int(p['posicao'])] + [int(p[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
        tot += 1
        if pv == w:
            ok += 1
        else:
            print('  DIFERE', n, 'wiki', w, 'pacote', pv, p['situacao'])
    print('  ', t, 'situação no pacote:', {c: r['situacao'] for c, r in pac[t].items() if r['situacao']})
print('linhas:', tot, 'iguais:', ok)
