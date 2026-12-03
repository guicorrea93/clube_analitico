"""Datas com '?' na RSSSF ("[May 18?]"): que data o jogo seguinte recebeu no pacote? python -I revisao/OCE/datas_interrogacao.py"""
import csv, re, glob, os
MES = {m: i for i, m in enumerate(['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'], 1)}
for slug in ['nzl-1','tah-1','ncl-1','fij-1','png-1','sol-1','van-1','cok-1','sam-1']:
    P = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
    idx = {}
    for p in P:
        for f in p['fonte_id'].split('|'):
            if f.startswith('rsssf:'):
                x = f.split(':')
                if len(x) == 3 and x[2].isdigit(): idx[(x[1], int(x[2]))] = p
    ruins = certos = 0; ex = []
    for arq in glob.glob(f'data/coleta/{slug}/rsssf/*.html'):
        pg = os.path.basename(arq)[:-5]
        ls = open(arq, encoding='latin-1').read().split('\n')
        for i, l in enumerate(ls, 1):
            m = re.match(r'^\s*\[([A-Z][a-z]{2})[a-z]*\.? (\d{1,2})\?\]', l)
            if not m: continue
            mes, dia = MES.get(m.group(1).lower()), int(m.group(2))
            for j in range(i + 1, i + 6):
                p = idx.get((pg, j))
                if p:
                    if p['data'] and int(p['data'][5:7]) == mes and int(p['data'][8:10]) == dia: certos += 1
                    else:
                        ruins += 1
                        if len(ex) < 3: ex.append((pg, i, l.strip(), p['temporada'], p['data'], p['mandante'], p['visitante']))
                    break
    print(slug, 'datas com ? : jogo seguinte com a data certa', certos, '| com outra data', ruins, ex)
