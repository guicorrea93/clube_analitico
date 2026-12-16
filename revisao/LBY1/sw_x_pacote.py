"""Revisão LBY1: jogos do Soccerway (data/cache/revisao/LBY1/sw_<rótulo>.html, ~100 por temporada, o fim de cada uma)
x pacote lby-1: casa por temporada + par de clubes + data mais próxima (até 4 dias), compara placar, mando e data.
Só leitura. Uso (raiz): python -I revisao/LBY1/sw_x_pacote.py > revisao/LBY1/sw_x_pacote.txt"""
import csv, sys, glob, os, datetime as dt
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/LBY1')
from sw_ler import jogos

NOME = {'Abi Al Ashar': 'Abe Al-Ashhar', 'Abu Salim': 'Abu Salim', 'Al Afreeki': 'Al-Afriqi',
        'Al Ahly Benghazi': 'Al-Ahli de Benghazi', 'Al Ahly Tripoli': 'Al-Ahli de Trípoli', 'Al Akhdar': 'Al-Akhdar',
        'Al Amen': 'Al-Amen Al-Aam', 'Al Andalus': 'Al-Andalus', 'Al Ansar': 'Al-Ansar Al-Bayda', 'Al Anwar': 'Al-Anwar',
        'Al Bashaer': 'Al-Bashayer', 'Al Borouq': 'Al-Borouq', 'Al Branes': 'Branes', 'Al Dahra': 'Al-Dhahra',
        'Al Hilal Benghazi': 'Al-Hilal de Benghazi', 'Al Ittihad': 'Al-Ittihad de Trípoli',
        'Al Ittihad Misurata': 'Al-Ittihad de Misrata', 'Al Jazeera': 'Al-Jazeera', 'Al Khmes': 'Al-Khums',
        'Al Korthabea': 'Al-Qurthabia', 'Al Madina': 'Al-Madina de Trípoli', 'Al Majd': 'Al-Majd de Trípoli',
        'Al Malaab El Libby': 'Al-Malaab Al-Libby', 'Al Medina': 'Al-Madina de Trípoli', 'Al Murooj': 'Al-Murooj',
        'Al Mustaqbal': 'Al-Mustaqbal', 'Al Najma': 'Al-Najma', 'Al Nasr': 'Al-Nasr de Benghazi', 'Al Olomby': 'Al-Olympique',
        'Al Ouroba': 'Al-Uruba', 'Al Qadisiyah': 'Al-Qadisiyah de Bani Walid', 'Al Sadaqa': 'Al-Sadaqa',
        'Al Sharara': 'Al-Charara', 'Al Shat': 'Al-Shat', 'Al Shomooa': 'Al-Shomooa', 'Al Sowaihili': 'Al-Swihli',
        'Al Suqoor': 'Al-Soukour', 'Al Taawun': "Al-Ta'awon", 'Al Tahaddi': 'Al-Tahaddi', 'Al Thahra': 'Al-Thahra',
        'Al Watan': 'Al-Watan', 'Al Wehda': 'Al-Wahda de Trípoli', 'Al-Tirsana': 'Al-Tersana', 'Asaria': 'Asarya',
        'Assabah': 'As-Sabah', 'Asswehly': 'Al-Swihli', 'Darnes': 'Darnes', 'Ittihad Gharyan': 'Al-Ittihad de Gharyan',
        'Khaleej Sirte': 'Khaleej Surt', 'Mahalla Tripoli': 'Al-Mahalla', 'Military Union': 'Al-Ittihad Al-Askari',
        'Ngom Ajdabiya': 'Ngom Ajdabiya', 'Olympic Azzaweya': 'Al-Olympique', 'Rafeeq': 'Rafik de Sorman',
        'Shabaab Al Jabal': 'Shabab Al-Jabal', 'Shabab Al Ghar': 'Al-Shabab Al-Ghar', 'Wefaq Ajdabiya': 'Al-Wefaq de Ajdabiya',
        'Wefaq Sabratha': 'Al-Wifaq de Sabratha'}
TEMP = {'2004-2005': '2004/05', '2005-2006': '2005/06', '2006-2007': '2006/07', '2007-2008': '2007/08',
        '2008-2009': '2008/09', '2009-2010': '2009/10', '2010-2011': '2010/11', '2013-2014': '2013/14', '2016': '2016',
        '2017-2018': '2017/18', '2018-2019': '2018/19', '2020-2021': '2021', '2021-2022': '2021/22',
        '2022-2023': '2022/23', '2023-2024': '2023/24', '2024-2025': '2024/25', '2025-2026': '2025/26'}


def d(s):
    return dt.date.fromisoformat(s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    P = 'data/coleta/lby-1/pacote/partidas.csv'
    pac = defaultdict(list)
    for r in csv.DictReader(open(P, encoding='utf-8')):
        pac[(r['temporada'], frozenset((r['mandante'], r['visitante'])))].append(r)


    tot = Counter()
    porT = defaultdict(Counter)
    difs = []
    for f in sorted(glob.glob('data/cache/revisao/LBY1/sw_*.html')):
        rot = os.path.basename(f)[3:-5]
        t = TEMP[rot]
        for j in jogos(f):
            m, v = NOME.get(j['m'], '?' + j['m']), NOME.get(j['v'], '?' + j['v'])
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
