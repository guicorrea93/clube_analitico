"""RC6 EU3: conferência dos ids HUN1-005 a HUN1-022 no pacote atual da hun-1 (jogos por temporada + data + clubes).
Uso (raiz): python -I revisao/RC6/EU3/conferir_ids.py > revisao/RC6/EU3/conferir_ids.txt"""
import csv, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/hun-1/pacote'
pt = defaultdict(list)
for r in csv.DictReader(open(f'{P}/partidas.csv', encoding='utf-8')):
    pt[r['temporada']].append(r)
cf = defaultdict(list)
for r in csv.DictReader(open(f'{P}/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {r['temporada']: r for r in csv.DictReader(open(f'{P}/edicoes.csv', encoding='utf-8'))}


def jogos(t, a, b=None):
    out = []
    for r in pt[t]:
        cl = {r['mandante'], r['visitante']}
        if a in cl and (b is None or b in cl):
            out.append(r)
    return out


def mostra(r):
    return (f"{r['temporada']} {r['fase']} r{r['rodada']} {r['data'] or '-'} {r['mandante']} {r['gols_mandante']}-"
            f"{r['gols_visitante']} {r['visitante']} {('[' + r['resultado_especial'] + ']') if r['resultado_especial'] else ''}"
            f" pen {r['penaltis_mandante']}-{r['penaltis_visitante']} | {r['observacao'][:110]}")


def tabela(t, fase=None):
    tb = defaultdict(lambda: [0] * 6)
    for r in pt[t]:
        if fase and r['fase'] != fase:
            continue
        if r['resultado_especial'] in ('n/p',) or r['gols_mandante'] == '':
            continue
        gm, gv = int(r['gols_mandante']), int(r['gols_visitante'])
        for c, a, b in ((r['mandante'], gm, gv), (r['visitante'], gv, gm)):
            x = tb[c]
            x[0] += 1
            x[1 if a > b else 2 if a == b else 3] += 1
            x[4] += a
            x[5] += b
    return tb


print('== HUN1-006 tabela dos jogos x classificação (1910/11, 1916/17)')
for t, cs in (('1910/11', ('33 FC', 'Újpest')), ('1916/17', ('BAK', 'Magyar AC'))):
    tb = tabela(t)
    for c in cs:
        l = [r for r in cf[t] if r['clube'] == c]
        print(' ', t, c, 'jogos:', tb[c], '| classif:', [(x['jogos'], x['vitorias'], x['empates'], x['derrotas'], x['gols_pro'], x['gols_contra'], x['pontos']) for x in l], l[0]['observacao'][:80] if l else '')

print('== HUN1-007 mando')
for t, a, b in (('2006/07', 'REAC', 'Honvéd'), ('2009/10', 'Zalaegerszeg', 'Debrecen'), ('2010/11', 'Debrecen', 'Szolnoki MÁV'),
                ('2014/15', 'Kecskemét', 'Pápa'), ('2014/15', 'Puskás Akadémia', 'Videoton'),
                ('2014/15', 'Dunaújváros PASE', 'Nyíregyháza'), ('2023/24', 'Videoton', 'Kisvárda')):
    for r in jogos(t, a, b):
        print('  ' + mostra(r))
for t, cs in (('2023/24', ('Videoton', 'Kisvárda')),):
    tb = tabela(t)
    for c in cs:
        x = tb[c]
        print('  pontos calculados', t, c, x, 'pts', 3 * x[1] + x[2], [(l['pontos'], l['ajuste_pontos']) for l in cf[t] if l['clube'] == c])

print('== HUN1-008 datas')
for t, a, b in (('2013/14', 'Pécsi MFC', 'MTK'), ('2013/14', 'Kecskemét', 'Ferencváros'), ('2013/14', 'Diósgyőr', 'Puskás Akadémia'),
                ('2013/14', 'Haladás', 'Újpest'), ('2004/05', 'Békéscsaba', 'Nyíregyháza'), ('2007/08', 'Nyíregyháza', 'Győri ETO'),
                ('2008/09', 'Győri ETO', 'Haladás'), ('2015/16', 'Békéscsaba', 'MTK'), ('2015/16', 'Haladás', 'Videoton'),
                ('2015/16', 'Békéscsaba', 'Újpest')):
    for r in jogos(t, a, b):
        if r['mandante'] == a:
            print('  ' + mostra(r))
foras = []
for t, ps in pt.items():
    a0, a1 = int(eds[t]['ano_inicio']), int(eds[t]['ano_fim'])
    for r in ps:
        if r['data'] and not (a0 <= int(r['data'][:4]) <= a1):
            foras.append(mostra(r))
        if r['data'][:4] == '0000':
            foras.append('ANO 0000 ' + mostra(r))
print('  datas fora do ano da temporada:', len(foras), foras[:5])

print('== HUN1-009 placares')
for t, a, b in (('1936/37', 'MTK', 'Soroksár'), ('1947/48', 'Elektromos', 'Debrecen'), ('1952', 'Szegedi Honvéd', 'Vasas'),
                ('1967', 'Diósgyőr', 'Salgótarján'), ('1991/92', 'BVSC', 'Honvéd'), ('1992/93', 'BVSC', 'Békéscsaba'),
                ('1993/94', 'SFAC Sopron', 'Pécsi MFC'), ('1996/97', 'Békéscsaba', 'Győri ETO')):
    for r in jogos(t, a, b):
        if r['mandante'] == a:
            print('  ' + mostra(r))

print('== HUN1-013 números da liga (1908/09, 1922/23 a 1925/26) e fases')
for t, c in (('1908/09', 'Ferencváros'), ('1922/23', 'MTK'), ('1923/24', 'MTK'), ('1924/25', 'MTK'), ('1924/25', 'Ferencváros'),
             ('1925/26', 'Ferencváros')):
    print(' ', t, c, [(l['posicao'], l['jogos'], l['pontos']) for l in cf[t] if l['clube'] == c], 'nº na classif:', len(cf[t]),
          'fases dos jogos:', sorted({r['fase'] for r in pt[t]}))

print('== HUN1-015 1999/00')
n = [r for r in pt['1999/00'] if r['resultado_especial']]
print('  especiais:', len(n), {r['resultado_especial'] for r in n}, 'gols vazios:', sum(1 for r in n if r['gols_mandante'] == ''))
print('  ex.:', mostra(n[0]))
g = jogos('1999/00', 'Gázszer')
print('  Gázszer:', len(g), 'com data', sum(1 for r in g if r['data']), 'rodadas', sorted({r['rodada'] for r in g}, key=lambda x: int(x or 0)))
print('  ex.:', [mostra(r) for r in g if r['visitante'] == 'Gázszer' and r['mandante'] == 'Siófok'])
p = jogos('1999/00', 'Pécsi MFC')
print('  Pécsi MFC:', len(p))

print('== HUN1-016 1970 confrontos')
for r in pt['1970']:
    if r['fase'] != 'Liga' and not r['fase'].startswith('Grupo'):
        print('  ' + mostra(r))
print('  fases 1970:', sorted({(r['fase'], r['grupo']) for r in pt['1970']}))

print('== HUN1-022 2020/21 rodadas')
for r in jogos('2020/21', 'Videoton', 'Diósgyőr'):
    print('  ' + mostra(r))

print('== D-71 b / HUN1-005: Zuglói em 1945 e 1945/46; VII. Kerület 1920/21-1921/22; SZEOL')
for t in ('1920/21', '1921/22', '1922/23', '1945', '1945/46', '1970', '1973/74', '1975/76', '1976/77', '1977/78'):
    print(' ', t, sorted({c for c in {l['clube'] for l in cf[t]} if any(k in c for k in ('Zugl', 'VII.', 'Szegedi E'))}))

print('== D-73 Diósgyőr 2003/04 e 2004/05')
for t in ('2003/04', '2004/05'):
    print(' ', t, [(l['posicao'], l['clube'], l['situacao']) for l in cf[t] if l['clube'] in ('Diósgyőr', 'Siófok')])

print('== HUN1-019 / HUN1-020 observações das edições')
for t in ('1905', '1912/13', '1917/18', '1918/19', '1922/23', '1971/72', '1983/84', '1999/00'):
    print(' ', t, '|', eds[t]['observacao'][:400])

print('== varreduras')
viz = []
rep = defaultdict(list)
dia = defaultdict(list)
for t, ps in pt.items():
    for r in ps:
        if r['mandante'] == r['visitante']:
            viz.append(mostra(r))
        if r['data']:
            rep[(t, r['data'], frozenset((r['mandante'], r['visitante'])))].append(r)
            dia[(r['data'], r['mandante'])].append(r)
            dia[(r['data'], r['visitante'])].append(r)
print('  clube contra ele mesmo:', len(viz), viz[:3])
d = [k for k, v in rep.items() if len(v) > 1]
print('  jogo repetido (mesmo dia e clubes):', len(d), d[:5])
d2 = sorted({k for k, v in dia.items() if len(v) > 1})
print('  clube com 2 jogos no mesmo dia:', len(d2), d2[:10])
vsc = [t for t, e in eds.items() if e['vice'] and not e['campeao']]
print('  vice sem campeão:', vsc)
import re
nomes = set()
for ps in pt.values():
    for r in ps:
        nomes |= {r['mandante'], r['visitante']}
for ls in cf.values():
    nomes |= {l['clube'] for l in ls}
print('  nomes só com dígitos ou caractere quebrado:', [n for n in nomes if re.fullmatch(r'\d+', n) or 'Ã' in n or '�' in n or '&' in n])
