"""Revisão MTN1 (adaptado de revisao/GUI1/comparar_frwiki.py): tabelas "Foot classement" dos artigos de temporada da
Wikipédia fr (o wikitexto que a coleta guardou em data/coleta/mtn-1/wikipedia/fr_*.txt; só leitura; o leitor da coleta,
wiki_tabelas.py, não lê esse formato) x classificacao_final.csv do pacote mtn-1 (posição, clube, pontos, J, V, E, D, GP,
GC). Nas temporadas com várias tabelas, vale a tabela em que o clube aparece com os números mais parecidos.
Uso (raiz): python -I revisao/MTN1/comparar_frwiki.py > revisao/MTN1/comparar_frwiki.txt"""
import csv, glob, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mtn-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


APELIDO = {'concorde': 'ASAC Concorde', 'tevragh': 'FC Tevragh-Zeïne', 'khairy': 'FC Tevragh-Zeïne', 'nouadhibou': 'FC Nouadhibou',
           'tidjikja': 'Chemal FC', 'chemal': 'Chemal FC', 'ahmedi': 'Chemal FC', 'ksar': 'FC Ksar', 'garde': 'AS Garde Nationale',
           'police': 'ASC Police', 'snim': 'ASC SNIM', 'cansado': 'ASC SNIM', 'kedia': 'ASC Kédia', "king": "Nouakchott King's",
           'zem': "Nouakchott King's", 'nasr': "Nouakchott King's", 'riadh': 'AJ Riadh', 'toujounine': 'FC Toujounine',
           'armee': 'AS Armée Nationale', 'deuz': 'FC Deuz', 'teissir': 'FC Teïssir', 'kaedi': 'Kaédi FC', 'jahe': 'JAHE El Mina', 'jeunesse d.el mina': 'JAHE El Mina', "jeunesse d'el mina": 'JAHE El Mina', 'af nouakchott': 'Nouakchott Académie', 'fci nouakchott': 'FC Inter Nouakchott',
           'sahel': 'FC Sahel', 'medine': 'Trarza AC Médine', 'inter': 'FC Inter Nouakchott',
           'douane': 'AS Douanes', 'gourel': 'FC Gourel Sangué', 'gendrim': 'ASC Gendrim', 'pompier': 'AS Pompiers',
           'entou': 'ASC Entou', 'toulde': 'ASC Touldé', 'nzidane': 'FC Nzidane', 'zidane': 'FC Nzidane', 'hilal': 'Al-Hilal de Omdurman',
           'merrikh': 'Al-Merreikh', 'merreikh': 'Al-Merreikh', 'academie': 'Nouakchott Académie', 'academy': 'Nouakchott Académie',
           'mauritel': 'ASC Mauritel', 'entente': 'ASC Entente Sebkha', 'teyarett': 'ACAS Teyarett', 'trarza': 'FC Trarza',
           'dar naim': 'ASC Dar Naïm', 'barka': 'ASC Dar El Barka', 'imraguen': 'ASC Imraguens', 'lasa': 'UC Lasa',
           'assaba': 'Ittihad Assaba', 'moderne': 'ADK Moderne', 'guemeul': 'ASC Guemeul', 'selibaby': 'ASC Itihad de Sélibaby',
           'nadi': 'FC Trarza Nadi Sporting', 'legwareb': 'FC Legwareb-Trarza', 'amsme': 'AMSME', 'socogim': 'JA SOCOGIM',
           'air mauritanie': 'ASC Air Mauritanie', 'delta': 'Delta FC'}


def clube(nome, temp, pac):
    s = sa(re.sub(r'\{\{[^}]*\}\}', '', nome))
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    cands = sorted([k for k in APELIDO if k in s], key=len, reverse=True)
    if not cands:
        return '?' + s
    n = APELIDO[cands[0]]
    if n == 'FC Trarza' and n not in pac:   # os Trarza de Rosso: o que estiver na temporada
        n = next((c for c in pac if 'Trarza' in c), n)
    return n


tot = defaultdict(int)
for f in sorted(glob.glob('data/coleta/mtn-1/wikipedia/fr_*.txt')):
    rot = f.replace(chr(92), '/').split('/')[-1][3:-4]
    if rot == 'liga':
        continue
    temp = rot if '-' not in rot else rot[:4] + '/' + rot[-2:]
    w = open(f, encoding='utf-8').read()
    blocos = [b for b in w.split('Foot classement début')[1:]]
    tabs = [re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*$', b.split('{{Classement fin')[0], re.M) for b in blocos]
    tabs = [t for t in tabs if t]
    if not tabs:
        print('==', temp, 'sem tabela na fr'); continue
    pac = {r['clube']: r for r in cf.get(temp, [])}
    print('==', temp, [len(t) for t in tabs], 'linhas na fr;', len(pac), 'no pacote')
    vistos = {}
    for ti, t in enumerate(tabs):
        for pos, resto in t:
            partes = [x.strip() for x in re.split(r'\|(?![^\[]*\]\])', resto)]
            c = clube(partes[0], temp, pac)
            nums = partes[1:8]
            r = pac.get(c)
            if not r:
                vistos.setdefault(c, ('SEM PAR', ti, pos, nums)); continue
            pc = [r['pontos'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]
            fr = [x.lstrip('0') or '0' for x in nums]
            dif = sum(a != b for a, b in zip(fr, pc))
            ant = vistos.get(c)
            if ant is None or (ant[0] != 'SEM PAR' and dif < ant[1]) or ant[0] == 'SEM PAR':
                vistos[c] = ('ok' if dif == 0 else 'DIF', dif, ti, pos, fr, r['posicao'], pc)
    for c, v in vistos.items():
        tot['linhas'] += 1
        if v[0] == 'SEM PAR':
            tot['sem_par'] += 1; print('   SEM PAR', c, v)
        elif v[0] == 'ok':
            tot['iguais'] += 1
        else:
            tot['dif'] += 1; print(f'   DIF {c}: fr (tabela {v[2]}, pos {v[3]}) {v[4]} | pacote (pos {v[5]}) {v[6]}')
    falta = set(pac) - set(vistos)
    if falta:
        print('   no pacote e não na fr:', sorted(falta))
print(dict(tot))
