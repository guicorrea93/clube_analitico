"""Revisão BER1 (24/12/2026): para cada jogo do pacote da ber-1, acha na página da RSSSF o cabeçalho de data mais próximo
acima da linha do jogo (fonte_id; tags de várias linhas mantêm as quebras) e confere: (1) intervalo de datas no cabeçalho ou na
linha e o jogo com data; (2) a data do pacote x o dia/mês do cabeçalho; (3) o ano da data x a temporada (ago-dez = 1º ano,
jan-jul = 2º ano). Só leitura. Uso (raiz): python -I revisao/BER1/datas_cabecalho.py"""
import csv, html, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from txt import linhas
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
M = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
pags = {}
def txt(p):
    if p not in pags:
        pags[p] = linhas(p)
    return pags[p]
DATA = re.compile(r'[\[(]([^\]\)]*?\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d[^\]\)]*)[\])]')
INTERV = re.compile(r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d{1,2}\s*(?:[-,/&]|and)\s*(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*)?\d{1,2}')
c = Counter(); saida = []
for j in csv.DictReader(open('data/coleta/ber-1/pacote/partidas.csv', encoding='utf-8')):
    if not j['fonte_id'].startswith('rsssf:'):
        c['outra fonte'] += 1; continue
    _, p, n = j['fonte_id'].split(':'); n = int(n)
    tx = txt(p); ln = tx[n] if 0 <= n < len(tx) else ''
    cab = None
    m = DATA.search(ln)
    if m:
        cab = ('linha', m.group(1))
    else:
        for k in range(n - 1, max(-1, n - 60), -1):
            m = DATA.search(tx[k])
            if m and not re.search(r'\d+\s*-\s*\d+\s+\S', tx[k].split('[')[0]):
                cab = (k, m.group(1)); break
            if re.match(r'\s*(Round|Final Table|Table)', tx[k]) and not m:
                cab = (k, None); break
    a0 = int(j['temporada'][:4])
    if j['data']:
        y, mo, d = map(int, j['data'].split('-'))
        esperado = a0 if mo >= 8 else a0 + 1
        if y != esperado:
            c['ano fora da temporada'] += 1; saida.append(('ANO', j['id'], j['data'], j['mandante'], j['visitante'], cab, ln.strip()))
    if cab and cab[1]:
        s = cab[1]
        if INTERV.search(s):
            if j['data']:
                c['intervalo com data'] += 1; saida.append(('INTERVALO COM DATA', j['id'], j['data'], s, ln.strip()))
            else:
                c['intervalo sem data ok'] += 1
                if 'data entre' not in j['observacao']:
                    c['intervalo sem a nota'] += 1; saida.append(('SEM NOTA', j['id'], s, j['observacao'], ln.strip()))
        else:
            mm = re.search(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*(\d{1,2})\b', s)
            if mm and j['data']:
                mo, d = M[mm.group(1)], int(mm.group(2))
                if (int(j['data'][5:7]), int(j['data'][8:10])) != (mo, d):
                    c['data difere do cabeçalho'] += 1; saida.append(('DIFERE', j['id'], j['data'], s, cab[0], ln.strip()))
                else:
                    c['data = cabeçalho'] += 1
            elif mm and not j['data']:
                c['cabeçalho com dia e jogo sem data'] += 1; saida.append(('SEM DATA', j['id'], s, j['observacao'][:60], ln.strip()))
            elif j['data']:
                c['cabeçalho sem dia e jogo com data'] += 1; saida.append(('HERDADA?', j['id'], j['data'], s, cab[0], ln.strip()))
    elif j['data']:
        c['com data sem cabeçalho achado'] += 1; saida.append(('SEM CABEÇALHO', j['id'], j['data'], ln.strip()))
    else:
        c['sem data sem cabeçalho'] += 1
print(dict(c))
for s in saida:
    print(*s, sep=' | ')
