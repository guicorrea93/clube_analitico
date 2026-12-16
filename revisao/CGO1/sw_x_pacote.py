"""Revisão CGO1: jogos do Soccerway (data/cache/revisao/CGO1/sw_<rótulo>.html, ~120 por temporada, o fim de cada uma)
x pacote cgo-1: casa por temporada + par de clubes + data mais próxima (até 4 dias), compara placar, mando e data.
Só leitura. Uso (raiz): python -I revisao/CGO1/sw_x_pacote.py > revisao/CGO1/sw_x_pacote.txt"""
import csv, sys, glob, os, datetime as dt
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/CGO1')
from sw_ler import jogos

NOME = {'ACJM': 'ACJM de Pointe-Noire', 'AS BNG': 'Bana Nouvelle Génération', 'AS Penarol': 'AS Penarol',
        'AS Police': 'AS Police de Brazzaville', 'ASICO': 'ASICO Sport de Dolisie', 'Ajax de Ouenze': 'Ajax de Ouenzé',
        'Bilombe': 'FC Bilombé', 'Bougainvillees': 'JS Bougainvillées', 'CARA Brazzaville': 'CARA', 'CD Jeunes': 'Club des Jeunes',
        'Cheminots': 'AS Cheminots de Pointe-Noire', 'Cuvette': 'FC Cuvette', 'Diables Noirs': 'Diables Noirs',
        'Etoile du Congo': 'Etoile du Congo de Brazzaville', 'Inter Club': 'Inter Club de Brazzaville', 'Inter PN': 'Inter Club de Pointe-Noire',
        'JS Talangai': 'JS Talangaï', 'Jeunes Fauves': 'Jeunes Fauves de Dolisie', 'Juk': 'AS Jeunesse Unie de Kintélé',
        'Kimbonguila Kinkala': 'AS Kimbonguéla de Kinkala', 'Kondzo': 'FC Kondzo', 'La Mancha': 'CS La Mancha',
        'Leopard': 'AC Léopards de Dolisie', 'Moranzambe': 'Arc-en-Ciel Morandzambé', 'Muni Sport': 'Munisport',
        'Nathalys': "FC Nathaly's", 'Nico-Nicoye': 'Nico-Nicoyé', 'Olympic de Nkayi': 'Olympic de Nkayi',
        'Olympique Vision': 'Olympic Vision', "Otoho d'Oyo": 'AS Otohô', 'Patronage Sainte-Anne': 'Patronage Sainte-Anne',
        'Pigeon Vert': 'Pigeon Vert', 'Pontenegrine': 'AS Ponténégrine', 'Poto-Poto': 'JS Poto-Poto',
        'RCB': 'Racing Club de Brazzaville', 'RCST': 'RCST de Dolisie', 'Racine': 'FC Racine',
        'Saint Michel de Loukolela': 'Saint Michel de Loukoléla', 'Saint-Pierre': 'US Saint-Pierre',
        'St-Michel Ouenze': 'Saint Michel de Ouenzé', 'St. Michel de Madingou': 'Saint-Michel de Madingou',
        'Tongo FC Jambon': 'Tongo FC', 'V. Club Mokanda': 'V.Club Mokanda', 'Vegas': 'AS Vegas'}
TEMP = {'2011': '2011', '2012': '2012', '2013': '2013', '2014': '2014', '2015': '2015', '2016': '2016', '2017': '2017',
        '2018': '2018', '2018-2019': '2018/19', '2019-2020': '2019/20', '2020-2021': '2021', '2021-2022': '2021/22',
        '2022-2023': '2022/23', '2023-2024': '2023/24', '2024-2025': '2025'}


def d(s):
    return dt.date.fromisoformat(s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    P = 'data/coleta/cgo-1/pacote/partidas.csv'
    pac = defaultdict(list)
    for r in csv.DictReader(open(P, encoding='utf-8')):
        pac[(r['temporada'], frozenset((r['mandante'], r['visitante'])))].append(r)


    tot = Counter()
    porT = defaultdict(Counter)
    difs = []
    for f in sorted(glob.glob('data/cache/revisao/CGO1/sw_*.html')):
        rot = os.path.basename(f)[3:-5]
        t = TEMP.get(rot)
        if not t:
            continue
        for j in jogos(f):
            m, v = NOME.get(j['m'], '?' + j['m']), NOME.get(j['v'], '?' + j['v'])
            if t in ('2011', '2012'):  # o pacote chama de AS Kondzo até 2012
                m, v = [('AS Kondzo' if x == 'FC Kondzo' else x) for x in (m, v)]
            if t == '2014':  # o Soccerway chama o AS Ponténégrine (ASP) de "AS Police" em 2014
                m, v = [('AS Ponténégrine' if x == 'AS Police de Brazzaville' else x) for x in (m, v)]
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
