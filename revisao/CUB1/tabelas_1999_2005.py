"""Revisão CUB1 (16/12/2026): 1999/00 a 2004/05 e 2017: compara a classificação do pacote (classificacao_final.csv) com a soma
das tabelas que a página da RSSSF publica (1ª fase + 2ª fase; nas temporadas de pênaltis, "V E1/E2 D": E1 empates ganhos nos
pênaltis = 2 pontos, E2 perdidos = 1 ponto). Mostra jogos e pontos de cada clube nas duas contas e a ordem dos eliminados.
Só leitura. Uso (raiz): python -I revisao/CUB1/tabelas_1999_2005.py"""
import csv, html, re, sys
sys.path.insert(0, 'coleta/cub-1')
sys.stdout.reconfigure(encoding='utf-8')
from clubes_cub import clube  # só leitura do mapa de nomes da coleta
PAG = {'1999/00': ('cuba00', [(17, 47), (270, 281)]), '2000/01': ('cuba01', [(38, 67), (75, 90)]),
       '2001/02': ('cuba02', [(12, 41), (221, 234)]), '2002/03': ('cuba03', [(12, 37), (237, 250)]),
       '2003': ('cuba03a', [(150, 180), (189, 215)]), '2004/05': ('cuba04', [(10, 40)])}
RX = re.compile(r'^\s*(\d+)\.\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)(?:\s*/\s*(\d+))?\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)')
def texto(p):
    t = open(f'data/coleta/cub-1/rsssf/{p}.html', encoding='latin-1').read()
    return html.unescape(re.sub(r'<[^>]+>', '', t)).split('\n')
cf = {}
for r in csv.DictReader(open('data/coleta/cub-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], []).append(r)
for t, (p, trechos) in PAG.items():
    L = texto(p)
    tot = {}
    for a, b in trechos:
        for l in L[a - 1:b]:
            m = RX.match(l)
            if not m:
                continue
            nome = re.sub(r'\s*\[.*$', '', m.group(2)).strip()
            c = clube(nome, int(t[:4])) or nome
            j, v, e1, e2, d, gp, gc, pts = (int(x) if x else 0 for x in m.group(3, 4, 5, 6, 7, 8, 9, 10))
            x = tot.setdefault(c, [0, 0, 0, 0, 0, 0])
            for i, y in enumerate((j, v, e1 + e2, d, pts, gp - gc)):
                x[i] += y
    print(f'=== {t} ({p}; linhas {trechos})')
    for r in sorted(cf[t], key=lambda r: int(r['posicao'])):
        x = tot.get(r['clube'])
        pub = f"tabelas: J {x[0]} V {x[1]} E {x[2]} D {x[3]} P {x[4]} saldo {x[5]:+d}" if x else 'tabelas: -'
        print(f"{r['posicao']:>2} {r['clube']:24} pacote: J {r['jogos']:>2} P {r['pontos']:>2} ajuste {r['ajuste_pontos'] or 0} | {pub}")
