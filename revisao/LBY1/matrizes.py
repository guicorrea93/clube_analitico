"""Revisão LBY1: tabelas de confrontos ("Team  AFR AAB ...") das páginas da RSSSF guardadas pela coleta x jogos do pacote
lby-1 (1968/69, 1971/72 a 1974/75, 1982/83 a 1984/85). A linha i da matriz é o clube da coluna i (mesma ordem);
a célula é lida pela posição da sigla no cabeçalho. Casa cada célula (mandante, visitante) com o jogo do pacote do mesmo
par e mando. Só leitura. Uso (raiz): python -I revisao/LBY1/matrizes.py > revisao/LBY1/matrizes.txt"""
import csv, sys, re, html
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
PAG = {'lib69': '1968/69', 'lib72': '1971/72', 'lib73': '1972/73', 'lib74': '1973/74', 'lib75': '1974/75',
       'lib83': '1982/83', 'lib84': '1983/84', 'lib85': '1984/85'}


def texto(p):
    raw = open(f'data/coleta/lby-1/rsssf/{p}.html', 'rb').read()
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('latin-1')
    return html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\t', '        ').split('\n')


SIGLA = {'ASA': 'Ahli Sabha', 'AFR': 'Al-Afriqi', 'AAB': 'Al-Ahli de Benghazi', 'AAT': 'Al-Ahli de Trípoli',
         'HIL': 'Al-Hilal de Benghazi', 'ITT': 'Al-Ittihad de Trípoli', 'MAD': 'Al-Madina de Trípoli', 'NAH': 'Al-Nahda',
         'NAJ': 'Al-Najma', 'WAH': 'Al-Wahda de Trípoli', 'WAD': 'Al-Wahda de Trípoli', 'DAR': 'Darnes', 'POL': 'Al-Shurta',
         'SHU': 'Al-Shurta', 'TAH': 'Al-Tahaddi', 'TAY': 'Al-Tayaran', 'NAS': 'Al-Nasr de Benghazi', 'MOU': 'Al-Murooj',
         'SHA': 'Al-Shabab Al-Arabe', 'SOA': 'Al-Soahel', 'BAS': 'Al-Bashaer', 'CHA': 'Al-Charara', 'SWI': 'Al-Swihli',
         'DHA': 'Al-Dhahra', 'KUD': 'Al-Kudos', 'REM': 'Al-Remal', 'MAH': 'Al-Mahalla', 'SOU': 'Al-Soukour'}
pac = defaultdict(list)
for j in csv.DictReader(open('data/coleta/lby-1/pacote/partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)

for p, temp in PAG.items():
    ls = texto(p)
    js = [j for j in pac[temp] if j['fase'] in ('Fase única', 'Primeira fase')]
    for i, l in enumerate(ls):
        if not re.match(r'^Team\s+[A-Z]{3}\s', l):
            continue
        cab = [(m.start(), m.group()) for m in re.finditer(r'[A-Z]{3}', l)]
        linhas = []
        for l2 in ls[i + 1:]:
            if not l2.strip():
                break
            linhas.append(l2)
        n = len(cab)
        # clubes da matriz: pela sigla do cabeçalho (a linha i é o clube da coluna i)
        nomes = [SIGLA.get(sig, '?' + sig) for _, sig in cab]
        if any(x.startswith('?') for x in nomes):
            print(p, temp, 'siglas sem clube:', nomes)
        # o grupo: os jogos do pacote entre os clubes da matriz
        sel = set(nomes)
        jj = defaultdict(list)
        for j in js:
            if j['mandante'] in sel and j['visitante'] in sel:
                jj[(j['mandante'], j['visitante'])].append(j)
        cel = 0; iguais = 0; difs = []
        for r, l2 in enumerate(linhas[:n]):
            for c, (pos, sig) in enumerate(cab):
                if r == c:
                    continue
                trecho = l2[max(0, pos - 2):pos + 5]
                m = re.search(r'(\d+)-(\d+)', trecho)
                k = (nomes[r], nomes[c])
                if not m:
                    if jj.get(k):
                        difs.append((k, 'matriz em branco', [(x['data'], x['gols_mandante'], x['gols_visitante'], x['resultado_especial']) for x in jj[k]]))
                    continue
                cel += 1
                g = (m.group(1), m.group(2))
                ps = [(x['gols_mandante'], x['gols_visitante']) for x in jj.get(k, [])]
                if g in ps:
                    iguais += 1
                else:
                    difs.append((k, f'matriz {g[0]}-{g[1]}', [(x['data'], x['gols_mandante'], x['gols_visitante'], x['resultado_especial'], x['fonte_id']) for x in jj.get(k, [])]))
        print(f'== {temp} ({p}, linha {i}): {cel} células com placar, {iguais} iguais ao pacote')
        for d in difs:
            print('   ', d)
