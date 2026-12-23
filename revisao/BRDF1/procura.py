"""Procura jogos no pacote: python -I revisao/BRDF1/procura.py <slug> <temporada> <clube1> [clube2]  (trecho do nome)"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
slug, t, a = sys.argv[1:4]
b = sys.argv[4] if len(sys.argv) > 4 else ''
for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    if p['temporada'] == t and any(a.lower() in x.lower() for x in (p['mandante'], p['visitante'])) and \
            (not b or any(b.lower() in x.lower() for x in (p['mandante'], p['visitante']))):
        print(p['id'], p['data'], p['fase'], '|', p['mandante'], p['gols_mandante'], 'x', p['gols_visitante'], p['visitante'],
              p['penaltis_mandante'], p['penaltis_visitante'], p['resultado_especial'], p['fonte'], p['observacao'][:90])
