"""Amostra de placares por década: pacote x matriz da Wikipédia em turco/grego (fonte que a coleta não usou)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from comparar_matriz import comparar
L = []
for a in (1960, 1965, 1970, 1980, 1985, 1990):
    L.append(('tur-1', f'{a}/{str(a+1)[-2:]}', 'tr', f'{a}-{str(a+1)[-2:]} Türkiye 1. Futbol Ligi' if a >= 1963 else f'{a}-{str(a+1)[-2:]} Millî Lig', None))
for a in (1960, 1965, 1970, 1980, 1985, 1990):
    L.append(('gre-1', f'{a}/{str(a+1)[-2:]}', 'el', f'Α΄ Εθνική ποδοσφαίρου ανδρών {a}-{a+1}', 'αποτελεσμάτων'))
for a in (1937, 1948, 1955, 1965, 1970, 1980, 1985, 1990):
    L.append(('cyp-1', f'{a}/{str(a+1)[-2:]}', 'el', f'Α΄ κατηγορία ποδοσφαίρου ανδρών Κύπρου {a}-{str(a+1)[-2:]}', 'Αποτελέσματα'))
tot = {}
for slug, t, lang, tit, marca in L:
    r = comparar(slug, t, lang, tit, marca)
    if r:
        tot.setdefault(slug, [0, 0]); tot[slug][0] += r[0]; tot[slug][1] += r[1]
print(tot)
