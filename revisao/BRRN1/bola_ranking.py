"""Revisão BRRN1/BRPB1 (23/12/2026): lê o almanaque da Bola n@ Área (estaduais_<uf>_ranking.htm: ano, campeão, vice,
artilheiro, gols) do cache e grava revisao/<P>/bola_ranking.json. Uso (raiz): python -I revisao/BRRN1/bola_ranking.py <uf> <P>"""
import glob, html, json, re, sys
uf, P = sys.argv[1], sys.argv[2]
f = glob.glob(f'data/cache/revisao/{P}/www.bolanaarea.com_estaduais_{uf}_ranking.htm_*')[0]
t = open(f, 'rb').read().decode('cp1252', errors='replace')
linhas = []
for tr in re.split(r'<tr', t, flags=re.I)[1:]:
    tds = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.split(r'<td', tr, flags=re.I)[1:]]
    tds = [re.sub(r'^[^>]*>', '', x).strip() for x in tds]
    if tds and re.fullmatch(r'\d{4}', tds[0]):
        linhas.append({'ano': tds[0], 'campeao': tds[1] if len(tds) > 1 else '', 'vice': tds[2] if len(tds) > 2 else '',
                       'artilheiro': tds[3] if len(tds) > 3 else '', 'gols': tds[4] if len(tds) > 4 else '', 'resto': tds[5:]})
json.dump(linhas, open(f'revisao/{P}/bola_ranking.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(linhas), linhas[:2], linhas[-3:])
