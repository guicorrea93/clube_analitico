"""Revisão MTN1 (cópia de revisao/MTN1/sw_x_pacote.py): jogos do Soccerway (data/cache/revisao/MTN1/sw_<rótulo>.html, ~120 por temporada, o fim de cada uma)
x pacote mtn-1: casa por temporada + par de clubes + data mais próxima (até 4 dias), compara placar, mando e data.
Só leitura. Uso (raiz): python -I revisao/MTN1/sw_x_pacote.py > revisao/MTN1/sw_x_pacote.txt"""
import csv, sys, glob, os, datetime as dt
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/MTN1')
from sw_ler import jogos

NOME = {'ASAC Concorde': 'ASAC Concorde', 'ASC Entente': 'ASC Entente Sebkha', 'Al Hilal Omdurman': 'Al-Hilal de Omdurman',
        'Al Merreikh': 'Al-Merreikh', 'Armee': 'AS Armée Nationale', 'Chemal': 'Chemal FC', 'Dar El Barka': 'ASC Dar El Barka',
        'Dar Naim': 'ASC Dar Naïm', 'Deuz': 'FC Deuz', 'Douane': 'AS Douanes', 'Entou': 'ASC Entou', 'FC Trarza': 'FC Trarza',
        'Garde Nationale': 'AS Garde Nationale', 'Gendrim': 'ASC Gendrim', 'Gourel Sangue': 'FC Gourel Sangué',
        'Gueumeul': 'ASC Guemeul', 'Imraguens': 'ASC Imraguens', 'Inter Nouakchott': 'FC Inter Nouakchott',
        'Ittihad Assaba': 'Ittihad Assaba', 'JAHE': 'JAHE El Mina', 'Kaedi': 'Kaédi FC', 'Kedia': 'ASC Kédia', 'Ksar': 'FC Ksar',
        'Lasa Nouadhibou': 'UC Lasa', 'Madine Trarza': 'Trarza AC Médine', 'Mauritel Mobile': 'ASC Mauritel',
        'Nasr Sebkha': "Nouakchott King's", 'Nouadhibou': 'FC Nouadhibou', 'Nouakchott Academy': 'Nouakchott Académie',
        "Nouakchott King's": "Nouakchott King's", 'Nzeidane': 'FC Nzidane', 'Police': 'ASC Police', 'Pompiers': 'AS Pompiers',
        'Riadh': 'AJ Riadh', 'SNIM': 'ASC SNIM', 'Sahel': 'FC Sahel', 'Selibaby': 'ASC Itihad de Sélibaby',
        'Teissir dAtar': 'FC Teïssir', 'Tevragh-Zeina': 'FC Tevragh-Zeïne', 'Teyarett': 'ACAS Teyarett', 'Tidjikja': 'Chemal FC',
        'Toujounine': 'FC Toujounine', 'Toulde': 'ASC Touldé', 'Trarza Nadi Sporting': 'FC Trarza Nadi Sporting'}
# nomes do Soccerway que dependem da temporada (o mesmo nome para clubes que o pacote separa)
POR_TEMP = {('Kaedi', '2013/14'): 'ADK Moderne', ('Kaedi', '2014/15'): 'ADK Moderne',
            ('FC Trarza', '2011/12'): 'FC Legwareb-Trarza', ('Teyarett', '2011/12'): "Nouakchott King's",  # o Soccerway chama o Zem Zem de "Teyarett" em 2011/12 (ver o relatório)
            ('Trarza Nadi Sporting', '2012/13'): 'FC Legwareb-Trarza'}
TEMP = {f'{a}-{a + 1}': f'{a}/{str(a + 1)[2:]}' for a in range(2005, 2026)}
TEMP.update({'2009': '2009', '2010': '2010'})


def d(s):
    return dt.date.fromisoformat(s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    P = 'data/coleta/mtn-1/pacote/partidas.csv'
    pac = defaultdict(list)
    for r in csv.DictReader(open(P, encoding='utf-8')):
        pac[(r['temporada'], frozenset((r['mandante'], r['visitante'])))].append(r)


    tot = Counter()
    porT = defaultdict(Counter)
    difs = []
    for f in sorted(x for x in glob.glob('data/cache/revisao/MTN1/sw_*.html') if 'archive' not in x):
        rot = os.path.basename(f)[3:-5]
        t = TEMP.get(rot)
        if not t:
            continue
        for j in jogos(f):
            m = POR_TEMP.get((j['m'], t), NOME.get(j['m'], '?' + j['m'])); v = POR_TEMP.get((j['v'], t), NOME.get(j['v'], '?' + j['v']))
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
