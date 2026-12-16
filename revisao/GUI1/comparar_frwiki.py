"""Revisão GUI1: tabelas "Foot classement" dos artigos de temporada da Wikipédia fr (data/cache/revisao/GUI1/fr_*.json)
x classificacao_final.csv do pacote gui-1 (posição, clube, pontos, J, V, E, D, GP, GC). O clube da fr é casado com o do
pacote da mesma temporada por palavras do nome (sem acento). Só leitura.
Uso (raiz): python -I revisao/GUI1/comparar_frwiki.py > revisao/GUI1/comparar_frwiki.txt"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/gui-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


APELIDO = {'kaloum': 'AS Kaloum Star', 'horoya': 'Horoya AC', 'hafia': 'Hafia FC', 'fello': 'Fello Star', 'satellite': 'Satellite FC de Conakry',
           'sequence': 'FC Séquence', 'atletico': 'Atlético Coléah', 'athletico': 'Atlético Coléah', 'elephant': 'Eléphant Coléah', 'ashanti': 'Ashanti GB',
           'bate': 'AS Baté Nafadji', 'kamsar': 'CI Kamsar', 'soumba': 'Soumba FC', 'santoba': 'Santoba FC', 'espoir': 'Espoir de Labé',
           'asfag': 'ASFAG', 'forces armees': 'ASFAG', 'gangan': 'Gangan FC', 'milo': 'Milo FC de Kankan', 'wakriya': 'Wakriya AC',
           'soar': 'Académie SOAR', 'coyah': 'Académie SOAR', 'renaissance': 'FC Renaissance de Conakry', 'flamme': 'Flamme Olympique',
           'loubha': 'Loubha FC', 'louba': 'Loubha FC', 'sangaredi': 'ASM Sangarédi', 'mineurs': 'ASM Sangarédi', 'baraka': 'AS Baraka Djoma',
           'etoile': 'Etoile de Guinee', 'sankaran': 'Sankaran FC', 'tabounsou': 'Tabounsou FC', 'universite': 'UC Kankan',
           'foot elite': 'Guinée Foot Elite', 'rcc': 'RCC Kamsar', 'renaissance caiman': 'RCC Kamsar', 'karfamoriah': 'Karfamoriah FC',
           'niandan': 'Niandan FC', 'ratoma': 'Ratoma', 'kakande': 'CO Kakandé', 'kankande': 'CO Kakandé'}


def clube(nome, temp):
    s = sa(re.sub(r'\{\{[^}]*\}\}', '', nome))
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    cands = [k for k in APELIDO if k in s]
    if 'caiman' in s and 'kamsar' in s:
        return 'RCC Kamsar', s
    if 'rcc' in s:
        return 'RCC Kamsar', s
    cands.sort(key=len, reverse=True)
    if not cands:
        return '?' + s, s
    n = APELIDO[cands[0]]
    if n == 'Etoile de Guinee':
        n = 'Etoile de Guinée'
    return n, s


tot = defaultdict(int)
for f in sorted(glob.glob('data/cache/revisao/GUI1/fr_Championnat_de_Guinée_de_football_*.json')):
    m = re.search(r'football_(\d{4})(?:-(\d{4}))?\.json', f)
    if not m:
        continue
    a1, a2 = m.group(1), m.group(2)
    temp = f'{a1}/{a2[2:]}' if a2 else a1
    if temp == '2011':
        temp = '2010/11'
    if temp == '2013':
        temp = '2012/13'
    j = json.load(open(f, encoding='utf-8'))
    if 'parse' not in j:
        continue
    w = j['parse']['wikitext']['*']
    linhas = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*$', w, re.M)
    if not linhas:
        print('==', temp, 'sem tabela na fr'); continue
    pac = {r['clube']: r for r in cf.get(temp, [])}
    print('==', temp, len(linhas), 'linhas na fr;', len(pac), 'no pacote')
    for pos, resto in linhas:
        # resto: nome |pts|j|v|n|d|bp|bc|...
        partes = [x.strip() for x in re.split(r'\|(?![^\[]*\]\])', resto)]
        nome = partes[0]
        nums = [x for x in partes[1:8]]
        c, s = clube(nome, temp)
        r = pac.get(c)
        tot['linhas'] += 1
        if not r:
            print('   SEM PAR', pos, c, nums); tot['sem_par'] += 1; continue
        fr = [pos] + nums
        pc = [r['posicao'], r['pontos'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]
        if [x.lstrip('0') or '0' for x in fr] == [x.lstrip('0') or '0' for x in pc]:
            tot['iguais'] += 1
        else:
            tot['dif'] += 1
            print('   DIF', c, 'fr', fr, 'pacote', pc)
print(dict(tot))
