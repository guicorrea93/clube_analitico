"""Revisão LBY1: vice do pacote lby-1 x os dois primeiros de cada tabela ({{Foot classement}}) dos artigos de temporada da
Wikipédia fr (cache data/cache/revisao/LBY1/fr_*.json); conta como certo se campeão e vice são os dois primeiros de
alguma tabela do artigo (a da fase final, quando há). Só leitura. Uso (raiz): python -I revisao/LBY1/vices_fr.py"""
import json, glob, re, os, sys, csv
sys.path.insert(0, 'revisao/LBY1')
import comparar_frwiki as C
sys.stdout.reconfigure(encoding='utf-8')
ed = {r['temporada']: r for r in csv.DictReader(open('data/coleta/lby-1/pacote/edicoes.csv', encoding='utf-8'))}
ok = dif = 0
for f in sorted(glob.glob('data/cache/revisao/LBY1/fr_Championnat_*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if 'parse' not in d:
        continue
    t = C.temp(os.path.basename(f)[:-5].replace('_', ' '))
    if t not in ed or not ed[t]['vice']:
        continue
    ls = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|\s*\[\[([^\]]+)\]\]', d['parse']['wikitext'])
    blocos, cur = [], []
    for p, c in ls:
        if p == '1' and cur:
            blocos.append(cur); cur = []
        cur.append(C.nome(c))
    if cur:
        blocos.append(cur)
    if not blocos:
        continue
    par = {ed[t]['campeao'], ed[t]['vice']}
    hit = any(set(b[:2]) == par for b in blocos)
    print(t, 'OK' if hit else 'DIFERE', ed[t]['campeao'], '/', ed[t]['vice'], '| fr: os 2 primeiros de cada tabela', [b[:2] for b in blocos])
    ok += hit; dif += not hit
print('certos', ok, 'diferentes', dif)
