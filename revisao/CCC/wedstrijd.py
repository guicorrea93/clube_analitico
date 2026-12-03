"""Jogos do 'Wedstrijd van het Jaar' (jogo-exibição, repetição de um jogo da temporada anterior) que entraram no sur-1."""
import csv, re, glob, os
ped = {}
for f in glob.glob('data/coleta/sur-1/rsssf/*.html'):
    L = open(f, 'rb').read().decode('latin-1').splitlines()
    for i, l in enumerate(L):
        if 'Wedstr' in l:
            ped[os.path.basename(f)[:-5]] = i + 1
print(ped)
for r in csv.DictReader(open('data/coleta/sur-1/pacote/partidas.csv', encoding='utf-8')):
    m = re.match(r'rsssf:([^:]+):(\d+)', r['fonte_id'])
    if m and m.group(1) in ped and ped[m.group(1)] < int(m.group(2)) < ped[m.group(1)] + 12:
        print(r['temporada'], r['fase'], r['data'], r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante'], r['fonte_id'])
