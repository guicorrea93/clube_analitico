"""RC6 EU3: jogos da hun-1 que mudaram entre o pacote de 773deb0b (OLD) e o atual, por temporada (chave: temporada + fase +
mandante + visitante + placar + data + rodada + resultado_especial; nomes da identidade nova aplicados no OLD).
Uso (raiz): python -I revisao/RC6/EU3/diff_jogos.py <pasta_old> > revisao/RC6/EU3/diff_jogos.txt"""
import csv, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
OLD, NEW = sys.argv[1], 'data/coleta/hun-1/pacote'
REN = {('1920/21', 'Zuglói AC'): 'VII. Kerületi SC', ('1975/76', 'Szegedi EOL'): 'Szegedi EAC',
       ('1976/77', 'Szegedi EOL'): 'Szegedi EAC', ('1945/46', 'Zuglói AC'): 'Zuglói SE'}


def chaves(p, ren):
    out = defaultdict(Counter)
    for r in csv.DictReader(open(f'{p}/partidas.csv', encoding='utf-8')):
        t = r['temporada']
        m, v = (REN.get((t, r['mandante']), r['mandante']), REN.get((t, r['visitante']), r['visitante'])) if ren else (r['mandante'], r['visitante'])
        out[t][(r['fase'], m, v, r['gols_mandante'], r['gols_visitante'], r['data'], r['rodada'], r['resultado_especial'],
                r['penaltis_mandante'], r['penaltis_visitante'])] += 1
    return out


o, n = chaves(OLD, True), chaves(NEW, False)
tot = 0
for t in n:
    sai, entra = o[t] - n[t], n[t] - o[t]
    if sai or entra:
        tot += sum(entra.values())
        print(f'### {t}: saíram {sum(sai.values())}, entraram {sum(entra.values())}')
        for k in list(sai)[:6]:
            print('   -', k)
        for k in list(entra)[:6]:
            print('   +', k)
print('total de jogos novos ou mudados', tot)
