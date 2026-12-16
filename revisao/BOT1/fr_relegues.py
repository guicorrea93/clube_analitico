"""Revisão BOT1: rebaixados do "Tableau d'honneur" dos artigos de temporada da Wikipédia fr (relégué1..n) x as marcas
"rebaixado" do classificacao_final.csv do pacote bot-1. Só leitura. Uso (raiz): python -I revisao/BOT1/fr_relegues.py"""
import csv, json, re, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/BOT1')
from nomes import nome
from wiki_ler import temporada, limpa
sys.stdout.reconfigure(encoding='utf-8')
P = json.load(open('data/cache/revisao/BOT1/wiki_temporadas.json', encoding='utf-8'))
reb = defaultdict(set)
for r in csv.DictReader(open('data/coleta/bot-1/pacote/classificacao_final.csv', encoding='utf-8')):
    if r['situacao'] == 'rebaixado':
        reb[r['temporada']].add(r['clube'])
for tit, t in sorted(P.items()):
    if not tit.startswith('Championnat'):
        continue
    tp = temporada(tit)
    fr = {nome(limpa(v)) for v in re.findall(r'\|\s*relégué\d+\s*=\s*([^\n|]+(?:\|[^\]\n]+\]\])?)', t) if limpa(v)}
    pk = reb.get(tp, set())
    marca = 'ok' if fr == pk else 'DIFERENTE'
    print(tp, marca, '| fr:', sorted(fr), '| pacote:', sorted(pk))
