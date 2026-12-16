"""Revisão SEN1 (ideia de revisao/BOT1/fr_relegues.py): rebaixados ("relégué1..n") e campeão do "Tableau d'honneur"
dos artigos de temporada da Wikipédia fr (cópias da coleta em data/coleta/sen-1/wikipedia/fr_*.txt) x as marcas
"rebaixado" do pacote sen-1. Só leitura. Uso (raiz): python -I revisao/SEN1/fr_relegues.py > revisao/SEN1/fr_relegues.txt"""
import csv, glob, re, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/SEN1')
sys.stdout.reconfigure(encoding='utf-8')
from nomes_fr import clube  # noqa: E402

P = 'data/coleta/sen-1/pacote/'
marc = defaultdict(set)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['situacao'] == 'rebaixado':
        marc[r['temporada']].add(r['clube'])
for f in sorted(glob.glob('data/coleta/sen-1/wikipedia/fr_*.txt')):
    rot = f.split('fr_')[-1][:-4]
    if rot == 'liga':
        continue
    temp = rot.replace('-', '/')
    w = open(f, encoding='utf-8').read()
    rel = [m.group(1) for m in re.finditer(r'\|\s*relégué\d*\s*=\s*(.*)', w)]
    rel = [clube(x)[0] for x in rel if x.strip()]
    camp = re.findall(r'\|\s*champion\s*=\s*(.*)', w)
    ok = set(rel) == marc[temp]
    print(temp, 'OK' if ok else 'DIFERE', '| fr:', sorted(rel), '| pacote:', sorted(marc[temp]),
          '| campeão fr:', clube(camp[0])[0] if camp else '-')
