"""Revisão UZB1: pacote x Wikipédia ru (fonte que a coleta não usou), 1992 a 2026.
- tabela: linha a linha (posição, J, V, E, D, GP, GC, pontos) contra classificacao_final.csv (2018: a do 1º estágio contra
  a tabela publicada da RSSSF da fase "Liga");
- matriz: cada placar da matriz "Результаты матчей" contra o jogo do pacote (mesmo mandante e visitante);
- datas: a lista de jogos da ru (2009-2016 e 2019 em diante) contra a data do pacote.
Só leitura. Uso (raiz): python -I revisao/UZB1/comparar_ru.py > revisao/UZB1/comparar_ru.txt"""
import csv, sys, re
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/UZB1')
import ru
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/uzb-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
tp_pub = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp_pub[(r['temporada'], r['fase'])].append(r)
jg = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jg[j['temporada']].append(j)
T = Counter()
print('### TABELAS (ru x pacote)')
for a in range(1992, 2027):
    tp = str(a)
    t = ru.tabela(a)
    if not t:
        print(tp, 'ru sem tabela'); continue
    pac = cf[tp] if tp != '2018' else [dict(posicao=r['posicao'], clube=r['clube'], jogos=r['jogos'], vitorias=r['vitorias'],
                                            empates=r['empates'], derrotas=r['derrotas'], gols_pro=r['gols_pro'],
                                            gols_contra=r['gols_contra'], pontos=r['pontos']) for r in tp_pub[(tp, 'Liga')]]
    pc = {r['clube']: r for r in pac}
    if len(t) != len(pac):
        print(tp, 'NÚMERO DE CLUBES ru', len(t), 'pacote', len(pac))
    for x in t:
        T['linhas'] += 1
        r = pc.get(x['clube'])
        if not r:
            print(tp, 'CLUBE DA ru FORA DO PACOTE', x['clube'], x['nome'][:60]); T['dif'] += 1; continue
        a1 = (int(r['posicao']), int(r['jogos'] or 0), int(r['vitorias'] or 0), int(r['empates'] or 0), int(r['derrotas'] or 0),
              int(r['gols_pro'] or 0), int(r['gols_contra'] or 0), int(r['pontos'] or 0))
        a2 = (x['pos'], x['j'], x['v'], x['e'], x['d'], x['gp'], x['gc'], x['pts'])
        if a1 == a2:
            T['iguais'] += 1
        else:
            T['dif'] += 1
            campos = [n for n, p, q in zip(('pos', 'J', 'V', 'E', 'D', 'GP', 'GC', 'Pts'), a1, a2) if p != q]
            print(tp, x['clube'], '| pacote', a1, '| ru', a2, '| difere:', ','.join(campos))
print(dict(T))
M = Counter()
print('\n### MATRIZES (ru x pacote)')
for a in range(1992, 2027):
    tp = str(a)
    mz = ru.matriz(a)
    if not mz:
        continue
    liga = [j for j in jg[tp] if j['fase'] == 'Liga']
    idx = defaultdict(list)
    for j in liga:
        idx[(j['mandante'], j['visitante'])].append(j)
    for (m, v), r in mz.items():
        if tp == '2018':
            break
        js = idx.get((m, v))
        M['ru'] += 1
        if not js:
            M['par fora do pacote'] += 1
            print(tp, 'PAR SEM JOGO NO PACOTE', m, v, r); continue
        j = js[0]
        rr = r.replace('–', ':').replace('-', ':')
        mm = re.match(r'(\d+):(\d+)', rr)
        pg = (j['gols_mandante'], j['gols_visitante'])
        if mm:
            if (mm.group(1), mm.group(2)) == pg:
                M['iguais'] += 1
            else:
                M['placar'] += 1
                print(tp, 'PLACAR', j['data'], m, '-'.join(pg), v, '| ru', r, '|', j['resultado_especial'], j['observacao'][:120])
        else:
            M['ru sem placar numérico'] += 1
            print(tp, 'ru', repr(r), '| pacote', j['data'], m, '-'.join(pg), v, j['resultado_especial'], j['observacao'][:100])
print(dict(M))
D = Counter()
print('\n### DATAS (lista de jogos da ru x pacote)')
for a in range(1992, 2027):
    tp = str(a)
    js = ru.jogos(a)
    if not js:
        continue
    idx = defaultdict(list)
    for j in jg[tp]:
        idx[(j['mandante'], j['visitante'])].append(j)
    for x in js:
        c = idx.get((x['m'], x['v']))
        if not c:
            D['sem par'] += 1
            print(tp, 'SEM PAR', x); continue
        D['casados'] += 1
        if any(j['data'] == x['data'] for j in c):
            D['data igual'] += 1
        else:
            D['data diferente'] += 1
            print(tp, 'DATA', x['data'], x['m'], x['res'], x['v'], '| pacote', [(j['data'], j['gols_mandante'] + '-' + j['gols_visitante']) for j in c])
print(dict(D))
