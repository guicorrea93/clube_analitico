"""Revisão SWE1: lista para a coleta dos jogos com a data do ogol errada (transfermarkt e RSSSF dão outra, a mesma),
com o código do ogol e a data certa. Uso (raiz): python -I revisao/SWE1/datas_lista.py > revisao/SWE1/datas_erradas.txt"""
import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')
pk = {}
for j in csv.DictReader(open('data/coleta/swe-1/pacote/partidas.csv', encoding='utf-8')):
    pk[(j['temporada'], j['data'], j['mandante'], j['visitante'])] = j
print('temporada\tdata_pacote\tmandante\tplacar\tvisitante\tdata_certa\tfonte_id\tprova')
n = 0
for l in open('revisao/SWE1/datas_3fontes.txt', encoding='utf-8'):
    t, jogo, tm, ver, url = l.rstrip('\n').split('\t')
    if ver != 'RSSSF = transfermarkt':
        continue
    m = re.match(r'(\S+) (.+?) (\d+-\d+) (.+)$', jogo)
    d, a, pl, b = m.groups()
    dc = tm.split()[1]
    j = pk.get((t, d, a, b))
    print(f"{t}\t{d}\t{a}\t{pl}\t{b}\t{dc}\t{j['fonte_id'] if j else '?'}\ttransfermarkt SE1 + {url}")
    n += 1
print(f'# {n} jogos', file=sys.stderr)
