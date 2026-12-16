"""Revisão SEN1: casamento de nomes da Wikipédia fr com os do pacote sen-1 (tirado de comparar_frwiki.py)."""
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


