"""Revisão SEN1 (cópia adaptada de revisao/GUI1/comparar_frwiki.py): tabelas "Foot classement" dos artigos de temporada
da Wikipédia fr (cópias da coleta em data/coleta/sen-1/wikipedia/fr_<temporada>.txt, wikitexto da API; só leitura)
x classificacao_final.csv do pacote sen-1. Clube casado por palavras do nome. Só leitura.
Uso (raiz): python -I revisao/SEN1/comparar_frwiki.py > revisao/SEN1/comparar_frwiki.txt"""
import csv, glob, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/sen-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


AP = [('jeanne', "ASC Jeanne d'Arc"), ('jaraaf', 'ASC Jaraaf'), ('diaraf', 'ASC Jaraaf'), ('douane', 'AS Douanes de Dakar'),
      ('goree', 'US Gorée'), ('forces armees', 'ASFA'), ('asfa', 'ASFA'), ('seib', 'SEIB Diourbel'), ('sonacos', 'Sonacos'),
      ('suneor', 'Sonacos'), ('port', 'Port Autonome'), ('ndiambour', 'ASEC Ndiambour'), ('linguere', 'ASC La Linguère'),
      ('ouakam', 'US Ouakam'), ('sotrac-ouakam', 'US Ouakam'), ('eso', 'US Ouakam'), ('casa', 'Casa Sports'), ('diambars', 'Diambars'),
      ('niayes', 'ASC Niayes'), ('sotrac', 'SOTRAC'), ('dakar uc', 'DUC'), ('cassiop', 'Cassiop'), ('fatigue', 'Fatigue'), ('generation', 'Génération Foot'), ('teungueth', 'Teungueth FC'),
      ('rail', 'US Rail'), ('mbosse', 'ASC Mbosse'), ('police', 'ASC Police de Dakar'), ('stade de mbour', 'Stade de Mbour'),
      ('stade mbour', 'Stade de Mbour'), ('petite', 'Mbour Petite Côte'), ('toure', 'Touré Kunda'), ('etics', 'ETICS de Mboro'),
      ('niary', 'ASC Niary Tally'), ('css', 'CSS Richard-Toll'), ('sucriere', 'CSS Richard-Toll'), ('richard', 'CSS Richard-Toll'),
      ('assur', 'CSS Richard-Toll'), ('universite', 'DUC'), ('duc', 'DUC'), ('guediawaye', 'Guédiawaye FC'), ('hlm', 'ASC HLM'),
      ('yakaar', 'ASC Yakaar'), ('yeggo', 'ASC Yeggo'), ('saloum', 'ASC Saloum'), ('xam', 'ASC Xam-Xam'), ('thies', 'Thiès FC'),
      ('cneps', 'CNEPS Excellence'), ('excellence', 'CNEPS Excellence'), ('renaissance sportive', 'RS Yoff'), ('yoff', 'RS Yoff'),
      ('renaissance', 'Renaissance de Dakar'), ('dahra', 'ASC Dahra'), ('ngor', 'Olympique de Ngor'), ('sacre', 'Dakar Sacré-Cœur'),
      ('jamono', 'Jamono Fatick'), ('oslo', 'Oslo FA'), ('wally', 'Wally Daan'), ('ajel', 'AJEL de Rufisque'), ('camberene', 'AS Cambérène'),
      ('pikine', 'AS Pikine'), ('niarry', 'ASC Niary Tally'), ('ngb', 'ASC Niary Tally'), ('khombole', 'ASC Khombole'), ('sidec', 'SIDEC'), ('dial', 'Dial Diop SC'), ('sodefitex', 'SODEFITEX'), ('bignona', 'Espoirs de Bignona'),
      ('diamono', 'ASC Diamono'), ('guet', 'ER Guet-Ndarou'), ('damel', 'Damels de Tivaouane'), ('saltigue', 'Saltigue'), ('talba', 'Talba'),
      ('mbour', 'Stade de Mbour'), ('tivaouane', 'Damels de Tivaouane')]


def clube(nome):
    s = sa(nome)
    s = re.sub(r'\{\{[^}]*\}\}', '', s)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    for k, n in AP:
        if re.search(r'(?<![a-z])' + re.escape(k), s):
            return n, s
    return '?' + s, s


tot = defaultdict(int)
for f in sorted(glob.glob('data/coleta/sen-1/wikipedia/fr_*.txt')):
    rot = f.split('fr_')[-1][:-4]
    if rot == 'liga':
        continue
    temp = rot.replace('-', '/') if '-' in rot else rot
    w = open(f, encoding='utf-8').read()
    linhas = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|(.+)', w)
    if not linhas:
        print(temp, 'sem tabela'); continue
    pac = {r['clube']: r for r in cf[temp]}
    for pos, resto in linhas:
        resto = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', resto)
        resto = re.sub(r'\{\{[^{}]*\}\}', '', resto)
        resto = re.sub(r'\{\{[^{}]*\}\}', '', resto)
        campos = [c.strip().rstrip('}').strip() for c in resto.split('|')]
        nome = campos[0]
        nums = [c for c in campos[1:] if re.fullmatch(r'-?\d+', c)]
        n, s = clube(nome)
        if temp in ('2010/11', '2011/12', '2013') and n == 'Mbour Petite Côte':
            n = 'Touré Kunda'
        r = pac.get(n)
        tot['linhas'] += 1
        if not r:
            print(temp, 'SEM PAR', pos, n, s[:40], nums); tot['sem_par'] += 1; continue
        fr = nums[:8]
        pk = [r['pontos'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]
        pos_ok = str(int(pos)) == r['posicao']
        num_ok = fr[:7] == pk
        if pos_ok and num_ok:
            tot['iguais'] += 1
        else:
            tot['dif'] += 1
            print(temp, 'DIF', 'fr', pos, n, fr[:7], '| pacote', r['posicao'], pk)
print(dict(tot))
