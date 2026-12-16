"""Revisão GUI1 (cópia de revisao/CGO1/sw_x_pacote.py): jogos do Soccerway (data/cache/revisao/GUI1/sw_<rótulo>.html, ~120 por temporada, o fim de cada uma)
x pacote gui-1: casa por temporada + par de clubes + data mais próxima (até 4 dias), compara placar, mando e data.
Só leitura. Uso (raiz): python -I revisao/GUI1/sw_x_pacote.py > revisao/GUI1/sw_x_pacote.txt"""
import csv, sys, glob, os, datetime as dt
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/GUI1')
from sw_ler import jogos

NOME = {'ASFAG': 'ASFAG', 'Ashanti GB': 'Ashanti GB', 'Atletico Coleah': 'Atlético Coléah', 'Bate Nafadji': 'AS Baté Nafadji',
        'CI Kamsar': 'CI Kamsar', 'Elephant Coleah': 'Eléphant Coléah', 'Espoir de Labe': 'Espoir de Labé', 'Fello Star': 'Fello Star',
        'Flamme Olympique': 'Flamme Olympique', 'Foot Elite': 'Guinée Foot Elite', 'Gangan': 'Gangan FC', 'Hafia': 'Hafia FC',
        'Horoya': 'Horoya AC', 'Kaloum Star': 'AS Kaloum Star', 'Karfamoriah': 'Karfamoriah FC', 'Loubha': 'Loubha FC',
        'Milo FC': 'Milo FC de Kankan', 'RCC Kamsar': 'RCC Kamsar', 'Renaissance': 'FC Renaissance de Conakry',
        'SOAR': 'Académie SOAR', 'Sangaredi': 'ASM Sangarédi', 'Santoba': 'Santoba FC', 'Satellite': 'Satellite FC de Conakry',
        'Sequence': 'FC Séquence', 'Soumba': 'Soumba FC', 'Wakriya': 'Wakriya AC'}
TEMP = {f'{a}-{a + 1}': f'{a}/{str(a + 1)[2:]}' for a in range(2013, 2026)}


def d(s):
    return dt.date.fromisoformat(s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    P = 'data/coleta/gui-1/pacote/partidas.csv'
    pac = defaultdict(list)
    for r in csv.DictReader(open(P, encoding='utf-8')):
        pac[(r['temporada'], frozenset((r['mandante'], r['visitante'])))].append(r)


    tot = Counter()
    porT = defaultdict(Counter)
    difs = []
    for f in sorted(glob.glob('data/cache/revisao/GUI1/sw_*.html')):
        rot = os.path.basename(f)[3:-5]
        t = TEMP.get(rot)
        if not t:
            continue
        for j in jogos(f):
            m, v = NOME.get(j['m'], '?' + j['m']), NOME.get(j['v'], '?' + j['v'])
            if t in ('2016/17', '2017/18', '2018/19') and 'Académie SOAR' in (m, v):  # o pacote chama de CO Coyah até 2018? (ver clubes)
                pass
            tot['sw'] += 1
            porT[t]['sw'] += 1
            cands = pac[(t, frozenset((m, v)))]
            if not cands:
                difs.append((t, 'SEM PAR NO PACOTE', j['data'], m, v, j['g'], j['rodada'], ''))
                tot['sem_par'] += 1
                continue

            def dd(r):
                return abs((d(r['data']) - d(j['data'])).days) if r['data'] else 99
            best = min(cands, key=lambda r: (dd(r), r['mandante'] != m))
            if dd(best) > 4:
                difs.append((t, 'DATA LONGE (>4 d)', j['data'], m, v, j['g'], j['rodada'],
                             f"pacote: {[(r['data'], r['mandante'], r['gols_mandante'], r['gols_visitante']) for r in cands]}"))
                tot['data_longe'] += 1
                continue
            tot['casados'] += 1
            porT[t]['casados'] += 1
            gp = (best['gols_mandante'], best['gols_visitante'])
            if best['mandante'] != m:
                tot['mando_inv'] += 1
                difs.append((t, 'MANDO INVERTIDO', j['data'], m, v, j['g'], j['rodada'],
                             f"pacote {best['data']} {best['mandante']} {gp[0]}-{gp[1]} {best['visitante']} {best['resultado_especial']} {best['fonte']}"))
                gp = gp[::-1]
            if j['g'] is None:
                tot['sw_sem_placar'] += 1
            elif gp == ('', ''):
                tot['pacote_sem_placar'] += 1
                difs.append((t, 'PACOTE SEM PLACAR', j['data'], m, v, j['g'], j['rodada'],
                             f"pacote {best['data']} {best['resultado_especial']} {best['observacao'][:80]} {best['fonte']}"))
            elif (int(gp[0]), int(gp[1])) == j['g']:
                tot['placar_igual'] += 1
                porT[t]['placar_igual'] += 1
            else:
                tot['placar_dif'] += 1
                difs.append((t, 'PLACAR', j['data'], m, v, j['g'], j['rodada'],
                             f"pacote {best['data']} {best['mandante']} {best['gols_mandante']}-{best['gols_visitante']} {best['visitante']} {best['resultado_especial']} {best['fonte']} {best['observacao'][:60]}"))
            if best['data'] == j['data']:
                tot['data_igual'] += 1
                porT[t]['data_igual'] += 1
            else:
                tot['data_dif'] += 1
                difs.append((t, 'DATA', j['data'], m, v, j['g'], j['rodada'], f"pacote {best['data']} ({best['fonte']})"))
    print(dict(tot))
    for t in porT:
        print('  ', t, dict(porT[t]))
    por = Counter((x[0], x[1]) for x in difs)
    for k in sorted(por):
        print(k, por[k])
    for x in difs:
        print(' | '.join(map(str, x)))


if __name__ == '__main__':
    main()
