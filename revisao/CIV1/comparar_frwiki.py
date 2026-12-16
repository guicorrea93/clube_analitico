"""Revisão CIV1: tabelas dos artigos de temporada da Wikipédia fr x pacote civ-1 (classificacao_final.csv e
tabelas_publicadas.csv). Para cada linha da fr: acha o clube (NOME_FR) e compara pontos, J, V, E, D, GP, GC com a linha
do pacote de mesmo clube e mesmo número de jogos (classificação final ou tabela publicada). Nas tabelas de fase única
compara também a posição. Uso (raiz): python -I revisao/CIV1/comparar_frwiki.py > revisao/CIV1/comparar_frwiki.txt"""
import csv, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/CIV1')
import fr_tabelas
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

NOME_FR = {'AFAD Djékanou': 'AFAD Djékanou', 'AS Denguelé': 'AS Denguélé', 'AS Dibo': 'AS Dibo', 'AS Oumé': 'AS Oumé',
           'AS Tanda': 'AS Tanda', 'ASC Bouaké': 'ASC Bouaké', 'ASC Ouragahio': 'ASC Ouragahio',
           'ASEC Abidjan': 'ASEC Mimosas', 'ASEC Mimosas': 'ASEC Mimosas', 'ASI Abengourou': 'AS Indenié',
           "ASI d'Abengourou": 'AS Indenié', 'Abidjan Université Club': 'Abidjan Université Club',
           'Africa Sports': 'Africa Sports', 'Alliance Bouaké': 'Alliance Bouaké', 'Bouaké FC': 'Bouaké FC',
           'CO Bouaflé': 'CO Bouaflé', 'CO Korhogo': 'CO Korhogo', 'Club Omnisports de Bouaflé': 'CO Bouaflé',
           'Denguelé Sports': 'AS Denguélé', "Denguelé Sports d'Odienné": 'AS Denguélé', 'EFYM': 'EF Yéo Martial',
           'ES Agboville': 'ES Agboville', 'ES Bingerville': 'ES Bingerville', 'Entente sportive du Bafing': 'ES Bafing',
           'FC Adzopé': 'FC Adzopé', 'FC Mouna': 'Mouna FC', 'FC San-Pédro': 'FC San-Pédro', 'FCOS Abobo': 'OS Abobo',
           'Hiré FC': 'FC Hiré', 'Inova SCA': 'Inova SCA', 'Issia Wazi': 'Issia Wazi', 'Issia Wazy': 'Issia Wazi',
           'JC Abidjan': "Jeunesse Club d'Abidjan", 'JS Bassam': 'USC Bassam', "Jeunesse Club d'Abidjan": "Jeunesse Club d'Abidjan",
           'LYS Sassandra': 'LYS Sassandra', 'Lagoké Football Club': 'Lagoké FC', 'Lakota FC': 'Lakota FC', 'Lazer': 'Lazer',
           'Lys Sasandra': 'LYS Sassandra', 'Man FC': 'FC Man', 'Moossou FC': 'FC Moossou', 'Olympic Sport Abobo': 'OS Abobo',
           'RC Abidjan': "Racing Club d'Abidjan", 'RC Daloa': 'Réveil Club de Daloa', 'RFC Daoukro': 'RFC Daoukro',
           "Racing Club d'Abidjan": "Racing Club d'Abidjan", "Racing d'Abidjan": "Racing Club d'Abidjan",
           "Rio-Sports d'Anyama": "Rio Sports d'Anyama", 'Réveil Club de Daloa': 'Réveil Club de Daloa',
           'SC Adjamé': "Stella Club d'Adjamé", 'Bouna': 'Sabé Sports', 'SC Gagnoa': 'SC Gagnoa', 'SOA': 'SOA', 'SOFC Abobo': 'SOL FC', 'SOL': 'SOL FC',
           'Sabé Sports': 'Sabé Sports', 'Sabé Sports de Bouna': 'Sabé Sports',
           'Sacraboutou Sports de Bondoukou': 'Sacraboutou Sports', 'Satellite FC': 'Satellite FC',
           "Société Omnisports de l'Armée": 'SOA', 'Sporting Club de Gagnoa': 'SC Gagnoa', "Stade d'Abidjan": "Stade d'Abidjan",
           "Stella Club d'Adjamé": "Stella Club d'Adjamé", "Stella d'Adjamé": "Stella Club d'Adjamé",
           'Séwé San Pédro': 'Séwé Sport', 'Séwé Sports': 'Séwé Sport', 'Séwé Sports de San-Pédro': 'Séwé Sport',
           'Toumodi FC': 'Toumodi FC', 'US Tchologo': 'US Tchologo', 'USC Bassam': 'USC Bassam',
           'Union sportive de Yamoussoukro': 'USY Yamoussoukro', 'WAC': 'Williamsville AC', 'Yopougon FC': 'Yopougon FC',
           'Zoman FC': 'Zoman FC', 'Djibetade Tabou': 'Djibetade Tabou', "JC d'Abidjan": "Jeunesse Club d'Abidjan",
           'Lys Sassandra': 'LYS Sassandra', 'Racing Club': "Racing Club d'Abidjan", 'SOL FC': 'SOL FC', 'USCB': 'USC Bassam'}


def temp(rot):
    return rot if '-' not in rot else rot[:4] + '/' + rot[7:9]


P = 'data/coleta/civ-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
tp = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[r['temporada']].append(r)


def num(r):
    k = ('pontos', 'jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')
    return [int(r[x]) if r[x] != '' else None for x in k]


tot = defaultdict(int)
for rot, blocos in fr_tabelas.tabelas().items():
    t = temp(rot)
    unico = len(blocos) == 1
    for sec, ls in blocos:
        for i, x in enumerate(ls, 1):
            cl = NOME_FR.get(x['nome'], '?' + x['nome'])
            fr = x['nums']
            if len(fr) < 2:
                tot['fr sem números'] += 1
                continue
            cands = [r for r in cf[t] if r['clube'] == cl and r['jogos'] == str(fr[1])]
            cands += [r for r in tp[t] if r['clube'] == cl and r['jogos'] == str(fr[1])]
            if not cands:
                print(f'{t}\t{sec}\tSEM PAR\tfr: {x["pos"]} {x["nome"]} {fr}')
                tot['sem par'] += 1
                continue
            melhor = min(cands, key=lambda r: sum(1 for a, b in zip(fr, num(r)) if a != b))
            pn = num(melhor)
            difs = [k for k, a, b in zip(('pts', 'J', 'V', 'E', 'D', 'GP', 'GC'), fr, pn) if a != b]
            onde = 'class' if melhor in cf[t] else 'tab.publ.'
            if difs:
                tot['números diferentes'] += 1
                print(f'{t}\t{sec}\tDIFERENTE {difs}\tfr: {x["pos"]} {x["nome"]} {fr}\tpacote({onde}): {melhor.get("posicao")} {cl} {pn}')
            else:
                tot['igual'] += 1
            if unico and onde == 'class' and x['pos'].isdigit() and int(x['pos']) != int(melhor['posicao']):
                tot['posição diferente'] += 1
                print(f'{t}\t{sec}\tPOSIÇÃO\tfr {x["pos"]} x pacote {melhor["posicao"]} {cl}')
print(dict(tot))
