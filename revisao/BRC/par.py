"""Mostra os jogos de um par de clubes numa edição: pacote, Futebol Nacional e Bola n@ Área.
Uso: python -I revisao/BRC/par.py <slug> <ano> <trecho clube 1> <trecho clube 2>"""
import sys, os, json, unicodedata, re
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote
AQUI = os.path.dirname(__file__)
slug, ano, a, b = sys.argv[1:5]
def ch(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())
def tem(x, t): return ch(t) in ch(x)
sys.stdout.reconfigure(encoding='utf-8')
for p in pacote(slug, 'partidas.csv'):
    if p['temporada'] == ano and ((tem(p['mandante'], a) and tem(p['visitante'], b)) or (tem(p['mandante'], b) and tem(p['visitante'], a))):
        print('pacote', p['id'], p['fase'], p['rodada'], p['data'], p['mandante'], p['gols_mandante'], 'x', p['gols_visitante'], p['visitante'], p['fonte'], p['observacao'][:60])
for f in ['fn_jogos.json', 'bola_jogos.json']:
    d = json.load(open(os.path.join(AQUI, f), encoding='utf-8')).get(slug, {}).get(ano)
    if d:
        for j in d['jogos']:
            if (tem(j['mandante'], a) and tem(j['visitante'], b)) or (tem(j['mandante'], b) and tem(j['visitante'], a)):
                print(f[:4], j['fase'], j['data'], j['mandante'], j['placar'], j['visitante'], j['nota'][:60])
        print('   ', d['url'])
