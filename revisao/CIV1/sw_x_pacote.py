"""Revisão CIV1: jogos do Soccerway (feed da página de resultados, ~2º turno de 2007 a 2025/26 e a temporada toda de 2011 e
2012) x partidas.csv do pacote civ-1. Casa por temporada + mandante + visitante (e data mais próxima). Só leitura.
Uso (raiz): python -I -W ignore revisao/CIV1/sw_x_pacote.py > revisao/CIV1/sw_x_pacote.txt"""
import csv, sys, glob, datetime as dt
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/CIV1')
import sw_ler
sys.stdout.reconfigure(encoding='utf-8')

NOME = {'AS Denguele': 'AS Denguélé', 'ASEC Mimosas': 'ASEC Mimosas', "ASI d'Abengourou": 'AS Indenié',
        'Academie de FAD': 'AFAD Djékanou', 'Adzope': 'FC Adzopé', 'Africa Sports': 'Africa Sports',
        'Agboville': 'ES Agboville', 'Bassam': 'USC Bassam', 'ES Bafing': 'ES Bafing', 'ES Bingerville': 'ES Bingerville',
        'Ecole de Football Yeo Martial': 'EF Yéo Martial', 'Hire': 'FC Hiré', 'ISCA': 'Inova SCA',
        'Issia Wazi': 'Issia Wazi', 'Jeunesse Club': "Jeunesse Club d'Abidjan", 'Korhogo': 'CO Korhogo',
        'Lagoke': 'Lagoké FC', 'Lys Sassandra': 'LYS Sassandra', 'Moossou': 'FC Moossou', 'Mouna': 'Mouna FC',
        'Olympique Sport': 'OS Abobo', 'Omnisport Bouafle': 'CO Bouaflé', 'Ouragahio': 'ASC Ouragahio',
        'RC Daloa': 'Réveil Club de Daloa', "Racing d'Abidjan": "Racing Club d'Abidjan", 'SO Armee': 'SOA',
        'SOL': 'SOL FC', 'Sabe': 'Sabé Sports', 'San Pedro': 'FC San-Pédro', 'Sewe': 'Séwé Sport',
        'Sporting Gagnoa': 'SC Gagnoa', "Stade d'Abidjan": "Stade d'Abidjan", 'Stella Adjame': "Stella Club d'Adjamé",
        'Tanda': 'AS Tanda', 'Tchologo': 'US Tchologo', 'WAC': 'Williamsville AC', 'Yopougon': 'Yopougon FC',
        'Zoman': 'Zoman FC'}


def nome(n, temp):
    if n == 'Bouake':
        return 'ASC Bouaké' if temp < '2014' else 'Bouaké FC'
    return NOME[n]


def temporada(rot):
    return rot if '-' not in rot else rot[:4] + '/' + rot[7:9]


pac = defaultdict(list)
for j in csv.DictReader(open('data/coleta/civ-1/pacote/partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)

res = Counter()
dif_placar, dif_data, falta = [], [], []
for f in sorted(glob.glob('data/cache/revisao/CIV1/sw_20*.html')):
    rot = f.split('sw_')[1][:-5]
    t = temporada(rot)
    js = sw_ler.jogos(f)
    usados = set()
    for s in js:
        m, v = nome(s['m'], t), nome(s['v'], t)
        cand = [j for j in pac[t] if j['mandante'] == m and j['visitante'] == v and j['id'] not in usados]
        if not cand:
            falta.append((t, s['data'], m, v, s['g'], s['rodada']))
            res[(t, 'sem par no pacote')] += 1
            continue
        if s['data']:
            d0 = dt.date.fromisoformat(s['data'])
            cand.sort(key=lambda j: abs((dt.date.fromisoformat(j['data']) - d0).days) if j['data'] else 9999)
        j = cand[0]
        usados.add(j['id'])
        res[(t, 'casado')] += 1
        gp = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
        if s['g'] != gp:
            dif_placar.append((t, j['data'], m, v, gp, j['resultado_especial'], s['g'], s['data'], j['fonte_id'], j['observacao'][:90]))
            res[(t, 'placar diferente')] += 1
        else:
            res[(t, 'placar igual')] += 1
        if s['data'] and j['data'] and s['data'] != j['data']:
            dd = (dt.date.fromisoformat(s['data']) - dt.date.fromisoformat(j['data'])).days
            dif_data.append((t, j['data'], s['data'], dd, m, v, j['fonte_id']))
            res[(t, 'data diferente')] += 1
        elif s['data'] and j['data']:
            res[(t, 'data igual')] += 1
        elif s['data'] and not j['data']:
            res[(t, 'pacote sem data, sw tem')] += 1

ts = sorted({t for t, _ in res})
print('temporada\tcasado\tplacar igual\tplacar dif\tdata igual\tdata dif\tsem par\tpacote sem data')
for t in ts:
    print(t, res[(t, 'casado')], res[(t, 'placar igual')], res[(t, 'placar diferente')], res[(t, 'data igual')],
          res[(t, 'data diferente')], res[(t, 'sem par no pacote')], res[(t, 'pacote sem data, sw tem')], sep='\t')
tot = Counter()
for (t, k), n in res.items():
    tot[k] += n
print('TOTAL', dict(tot))
print('\n== placar diferente (temporada, data pacote, mandante, visitante, pacote, esp, soccerway, data sw, fonte_id, obs)')
for x in dif_placar:
    print(*x, sep=' | ')
print('\n== data diferente (temporada, pacote, sw, dias, m, v, fonte_id)')
for x in dif_data:
    print(*x, sep=' | ')
print('\n== no soccerway e sem par no pacote')
for x in falta:
    print(*x, sep=' | ')
