"""Revisão UZB1: placares do pacote conferidos por década com fonte que a coleta não usou: matriz da Wikipédia ru
(1992-2026, menos 2018 e 2019, cuja matriz não se lê) e transfermarkt (2007-2026). Conta o jogo como conferido quando ao
menos uma das duas tem o mesmo placar com o mesmo mando. Uso (raiz): python -I revisao/UZB1/amostra.py"""
import csv, re, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/UZB1')
import ru, tm
from tm_nomes import TM
sys.stdout.reconfigure(encoding='utf-8')
jg = defaultdict(list)
for j in csv.DictReader(open('data/coleta/uzb-1/pacote/partidas.csv', encoding='utf-8')):
    jg[j['temporada']].append(j)
dec = defaultdict(Counter)
for a in range(1992, 2027):
    tp = str(a)
    mz = {} if a in (2018, 2019) else ru.matriz(a)
    tms = {}
    if a >= 2007:
        for t in tm.ler(f'data/cache/revisao/UZB1/tm_{a - 1}.html'):
            if t['gm'] is not None and not (t['gm'] == 0 and t['gv'] == 0 and a == 2016):
                tms.setdefault((TM[t['m']], TM[t['v']]), []).append((t['gm'], t['gv']))
    d = '%ds' % (a // 10 * 10)
    for j in jg[tp]:
        dec[d]['jogos'] += 1
        if j['gols_mandante'] == '':
            continue
        p = (int(j['gols_mandante']), int(j['gols_visitante']))
        par = (j['mandante'], j['visitante'])
        r = mz.get(par)
        okr = bool(r and re.match(r'(\d+)\s*[:\-–]\s*(\d+)', r) and tuple(map(int, re.match(r'(\d+)\s*[:\-–]\s*(\d+)', r).groups())) == p)
        okt = p in tms.get(par, [])
        conf = bool(r) or par in tms
        if conf:
            dec[d]['conferidos'] += 1
            dec[d]['iguais'] += okr or okt or (j['resultado_especial'] == 'awd' and r and r[0] in '+-')
for d in sorted(dec):
    print(d, dict(dec[d]))
