"""Revisão BRRN1/BRPB1 (23/12/2026): jogos do pacote com fonte_id 'ogol:X' cujo placar NÃO é o do jogo X do calendário
do ogol baixado pela coleta (par errado na junção RSSSF x ogol: a data e a hora do ogol vão para o jogo errado).
Também lista os ids do ogol usados por mais de um jogo. Só leitura.
Uso (raiz): python -I revisao/BRRN1/ogol_pares.py <slug> <prefixo_arquivo>   (ex.: bra-rn-1 rn1)"""
import csv, json, glob, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
slug, pre = sys.argv[1], sys.argv[2]
og = {}
for f in glob.glob(f'data/coleta/{slug}/ogol/{pre}_*.json'):
    for j in json.load(open(f, encoding='utf-8')):
        og[str(j['id'])] = j
# código do ogol de cada nome do pacote (pelos jogos ligados)
pt0 = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
mapa_id = collections.defaultdict(set)
for p in pt0:
    j = og.get(p['fonte_id'][5:]) if p['fonte_id'].startswith('ogol:') else None
    if j:
        mapa_id[p['mandante']].add(str(j['mandante_id'])); mapa_id[p['mandante']].add(str(j['visitante_id']))
        mapa_id[p['visitante']].add(str(j['visitante_id'])); mapa_id[p['visitante']].add(str(j['mandante_id']))
# nome -> o código mais comum (pelo mando igual)
cont = collections.defaultdict(collections.Counter)
for p in pt0:
    j = og.get(p['fonte_id'][5:]) if p['fonte_id'].startswith('ogol:') else None
    if j:
        cont[p['mandante']][str(j['mandante_id'])] += 1; cont[p['visitante']][str(j['visitante_id'])] += 1
        cont[p['mandante']][str(j['visitante_id'])] += 0
mapa_id = {k: {v.most_common(1)[0][0]} for k, v in cont.items()}
pt = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
uso = collections.Counter(p['fonte_id'] for p in pt if p['fonte_id'].startswith('ogol:'))
ruins = []
for p in pt:
    fid = p['fonte_id']
    if not fid.startswith('ogol:'):
        continue
    j = og.get(fid[5:])
    if not j:
        print('id sem jogo no calendário', p['id'], fid); continue
    if p['gols_mandante'] == '' or j['gols_mandante'] is None:
        continue
    pg = (int(p['gols_mandante']), int(p['gols_visitante']))
    og_ = (j['gols_mandante'], j['gols_visitante'])
    inv = j['mandante_id'] and p['mandante'] != p['visitante'] and str(j.get('visitante_id')) in mapa_id.get(p['mandante'], set())
    if (pg != og_[::-1]) if inv else (pg != og_):
        ruins.append(p)
        # procura o jogo do ogol que tem o placar do pacote (mesmos clubes)
        print(f"{p['temporada']}\t{p['id']}\t{p['fase']}\tpacote {p['data']} {p['mandante']} {pg[0]}-{pg[1]} {p['visitante']}\t"
              f"ogol {fid[5:]} {j['data']} {j['mandante']} {og_[0]}-{og_[1]} {j['visitante']} ({j.get('fase')})")
print('jogos com placar diferente do jogo do ogol ligado:', len(ruins), file=sys.stderr)
print('ids do ogol usados 2x:', [k for k, v in uso.items() if v > 1], file=sys.stderr)
