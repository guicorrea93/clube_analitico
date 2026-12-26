"""Revisão QAT1 (26/12/2026): autores dos gols do pacote da qat-1 (pasta extraída do commit 084313d39).
Soma por jogo x placar, clube do autor (mandante/visitante), nomes com lixo, tipos, minutos, jogos awd com autores,
soma por jogador x artilheiro do pacote. Uso (raiz): python -I revisao/QAT1/gols.py <pasta do pacote>"""
import csv, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
js = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
gs = list(csv.DictReader(open(P + 'gols.csv', encoding='utf-8')))
por = defaultdict(list)
for g in gs:
    por[g['partida_id']].append(g)
print('gols:', len(gs), 'jogos com autor:', len(por), '| fontes:', Counter(g['fonte'] for g in gs).most_common())
print('tipos:', Counter(g['tipo'] for g in gs).most_common())
soma_err, clube_err, lixo, awdg, minuto = [], [], [], [], []
for pid, l in por.items():
    j = js.get(pid)
    if not j:
        print('gol de jogo inexistente', pid); continue
    c = Counter(g['clube'] for g in l)
    if any(k not in (j['mandante'], j['visitante']) for k in c):
        clube_err.append((pid, dict(c), j['mandante'], j['visitante']))
    if j['resultado_especial'] == 'awd':
        awdg.append((pid, j['temporada'], j['mandante'], j['visitante'], dict(c)))
    elif (c[j['mandante']], c[j['visitante']]) != (int(j['gols_mandante']), int(j['gols_visitante'])):
        soma_err.append((pid, j['temporada'], j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'], dict(c), l[0]['fonte']))
    for g in l:
        n = g['jogador']
        if not n or re.search(r"[\d\[\]\(\)\?;:/]|\bog\b|\bpen\b|^\W|\W$|  ", n) or len(n) < 3:
            lixo.append((pid, n, g['fonte']))
        if g['minuto'] and not (0 < int(g['minuto']) <= 130):
            minuto.append((pid, n, g['minuto']))
print('jogos com soma != placar (sem awd):', len(soma_err))
for x in soma_err[:30]:
    print('  ', x)
print('gols de clube que não jogou:', clube_err[:10])
print('jogos awd com autores:', awdg)
print('nomes suspeitos:', len(lixo))
for x in lixo[:40]:
    print('  ', x)
print('minuto fora de 1..130:', minuto[:10])
# por temporada: jogos com autor / jogos; gols com autor / gols
t_j, t_ja, t_g, t_ga = Counter(), Counter(), Counter(), Counter()
for j in js.values():
    t_j[j['temporada']] += 1
    t_g[j['temporada']] += int(j['gols_mandante'] or 0) + int(j['gols_visitante'] or 0)
    if j['id'] in por:
        t_ja[j['temporada']] += 1; t_ga[j['temporada']] += len(por[j['id']])
for t in sorted(t_j):
    if t_ja[t]:
        print(f'  {t}: jogos {t_j[t]}, com autor {t_ja[t]}; gols {t_g[t]}, com autor {t_ga[t]}')
# soma por jogador x artilheiro
art = defaultdict(list)
for r in csv.DictReader(open(P + 'artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)
sp = defaultdict(Counter)
for g in gs:
    if g['tipo'] != 'contra':
        sp[js[g['partida_id']]['temporada']][(g['jogador'], g['clube'])] += 1
print('artilheiro do pacote x soma dos gols com autor (top 3 da soma):')
for t in sorted(sp):
    top = sp[t].most_common(3)
    a = [(r['jogador'], r['gols']) for r in art.get(t, [])]
    print(f'  {t}: pacote {a} | soma {top}')
