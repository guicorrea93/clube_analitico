"""RC5 BR3: busca jogos no pacote atual. Uso: python revisao/RC5/BR3/q.py <slug> <temporada-prefixo> <clube1> [clube2]"""
import csv, sys
slug, temp = sys.argv[1], sys.argv[2]
cl = [c.lower() for c in sys.argv[3:]]
for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    if not p['temporada'].startswith(temp):
        continue
    t = (p['mandante'] + ' ' + p['visitante']).lower()
    if all(c in t for c in cl):
        print(p['temporada'], p['data'], p['fase'], p['grupo'], '|', p['mandante'], p['gols_mandante'], '-', p['gols_visitante'], p['visitante'],
              f"pen {p['penaltis_mandante']}-{p['penaltis_visitante']}" if p['penaltis_mandante'] else '', p['resultado_especial'], '|', p['fonte'], '|', p['gols_texto'][:60], '|', p['observacao'][:150])
