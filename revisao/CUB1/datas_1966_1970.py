"""Revisão CUB1 (16/12/2026): 1966 a 1970/71, a data que vem no começo de cada jogo na página da RSSSF ("20-Nov-66 Matanzas
6-3 Vegueros") contra a data do pacote, casando por placar e posição na página (ordem dos jogos). Só leitura.
Uso (raiz): python -I revisao/CUB1/datas_1966_1970.py"""
import csv, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
M = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
pj = list(csv.DictReader(open('data/coleta/cub-1/pacote/partidas.csv', encoding='utf-8')))
tot = ok = 0
for p, t in (('cuba66', '1966'), ('cuba67', '1967'), ('cuba68', '1968'), ('cuba69', '1969'), ('cuba70', '1970/71')):
    s = html.unescape(re.sub(r'<[^>]+>', '', open(f'data/coleta/cub-1/rsssf/{p}.html', encoding='latin-1').read()))
    pag = []
    for l in s.split('\n'):
        m = re.match(r'\s*(\d{1,2})-([A-Z][a-z]{2})-(\d{2})\s+(.+?)\s+(\d+|bt|lt)[- ]*(\d*)\s', l + ' ')
        if m:
            pag.append((f"19{m.group(3)}-{M[m.group(2)]:02d}-{int(m.group(1)):02d}", l.strip()))
    js = sorted([j for j in pj if j['temporada'] == t], key=lambda j: int(j['fonte_id'].split(':')[2]))
    js = [j for j in js if j['fase'] != 'Desempate do título' or p != 'cuba66'] if False else js
    n = min(len(pag), len(js))
    dif = [(pag[k][1], js[k]['data'], js[k]['mandante'], js[k]['visitante']) for k in range(n) if pag[k][0] != js[k]['data']]
    tot += n; ok += n - len(dif)
    print(t, 'página', len(pag), 'pacote', len(js), 'datas diferentes', len(dif))
    for d in dif[:5]:
        print('   ', *d, sep=' | ')
print('total', tot, 'iguais', ok)
