"""Revisão SWE1: nomes da Wikipédia sv -> nomes do pacote (tirado de comparar_svwiki.py)."""
import csv, re, unicodedata
clubes = [r["clube"] for r in csv.DictReader(open("data/coleta/swe-1/pacote/clubes.csv", encoding="utf-8"))]


def norm(s):
    s = unicodedata.normalize('NFKD', str(s).lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s)


ALIAS = {'gais': 'GAIS', 'halsingborgsif': 'Helsingborgs IF', 'aik': 'AIK', 'hacken': 'BK Häcken', 'bkhacken': 'BK Häcken',
         'ifksundsvall': 'IFK Sundsvall', 'ljungskilesk': 'Ljungskile SK', 'ludvikaffi': 'Ludvika FfI', 'ifbrommapojkarna': 'IF Brommapojkarna', 'jonkopingssodra': 'Jönköpings Södra IF', 'vastrafrolunda': 'Västra Frölunda IF'}
NC = {norm(c): c for c in clubes}


def clube(s):
    s = re.sub(r'\s*\((RM|M|U|N|SM|CM|C|UM)\)\s*$', '', str(s)).strip()
    s = re.sub(r'\[.*?\]', '', s).strip()
    n = norm(s)
    return ALIAS.get(n) or NC.get(n) or s


