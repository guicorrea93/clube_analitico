"""Revisão UZB1: a tabela refeita da matriz de resultados da Wikipédia ru fecha com a tabela publicada da RSSSF (pacote,
tabelas_publicadas.csv)? E a tabela dos jogos do pacote? Para as edições com jogos que faltam ou mando repetido (1996,
1997, 1999, 2000, 2001) e as de jogos dados (1992, 1994, 1995), e 2002 e 2005. Jogos "+:-" contam como vitória sem gols.
Lista também os jogos da matriz ru que o pacote não tem. Uso (raiz): python -I revisao/UZB1/ru_matriz_tabela.py"""
import csv, sys, re
from collections import defaultdict
sys.path.insert(0, 'revisao/UZB1')
import ru
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/uzb-1/pacote/'
pub = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    pub[r['temporada']].append(r)
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
jg = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jg[j['temporada']].append(j)


def soma(t, m, v, gm, gv, pv, sem_gols=False):
    for c, a, b in ((m, gm, gv), (v, gv, gm)):
        x = t[c]
        x['j'] += 1
        if not sem_gols:
            x['gp'] += a; x['gc'] += b
        if a > b: x['v'] += 1; x['p'] += pv
        elif a == b: x['e'] += 1; x['p'] += 1
        else: x['d'] += 1


def novo():
    return defaultdict(lambda: dict(j=0, v=0, e=0, d=0, gp=0, gc=0, p=0))


for tp in sys.argv[1:] or ['1992', '1994', '1995', '1996', '1997', '1999', '2000', '2001', '2002', '2005']:
    pv = int(eds[tp]['pontos_vitoria'] or 3)
    mz = ru.matriz(int(tp))
    tr, tpac = novo(), novo()
    for (m, v), r in mz.items():
        mm = re.match(r'(\d+)\s*[:\-–]\s*(\d+)', r)
        if mm:
            soma(tr, m, v, int(mm.group(1)), int(mm.group(2)), pv)
        elif r.startswith('+'):
            soma(tr, m, v, 1, 0, pv, True)
        elif r.startswith('-'):
            soma(tr, m, v, 0, 1, pv, True)
    for j in jg[tp]:
        if j['gols_mandante'] == '':
            continue
        soma(tpac, j['mandante'], j['visitante'], int(j['gols_mandante']), int(j['gols_visitante']), pv, j['resultado_especial'] == 'awd')
    print('=====', tp, 'matriz ru:', len(mz), 'jogos; pacote:', len(jg[tp]))
    ok_r = ok_p = 0
    for r in pub[tp]:
        c = r['clube']
        alvo = tuple(int(r[k] or -1) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos'))
        a = tuple(tr[c][k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc', 'p'))
        b = tuple(tpac[c][k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc', 'p'))
        aj = alvo[6] - (pv * alvo[1] + alvo[2])
        a = a[:6] + (a[6] + aj,); b = b[:6] + (b[6] + aj,)
        ok_r += a == alvo; ok_p += b == alvo
        if a != alvo or b != alvo:
            print('  %-20s RSSSF %s | matriz ru %s%s | jogos do pacote %s%s' % (c, alvo, a, '' if a == alvo else ' X', b, '' if b == alvo else ' X'))
    print('  linhas iguais à RSSSF: matriz ru %d/%d; jogos do pacote %d/%d' % (ok_r, len(pub[tp]), ok_p, len(pub[tp])))
    tem = {(j['mandante'], j['visitante']) for j in jg[tp]}
    falta = [(k, v) for k, v in mz.items() if k not in tem]
    if falta:
        print('  na matriz ru e não no pacote:', len(falta), falta[:80])
