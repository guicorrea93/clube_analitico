"""Revisão CIV1: rebaixados do pacote civ-1 x presença na temporada seguinte x "Relégués" dos artigos da Wikipédia fr
(seção "Promotions et relégations" e infobox "relégués"/"promu début"). Só leitura.
Uso (raiz): python -I revisao/CIV1/rebaixados.py > revisao/CIV1/rebaixados.txt"""
import csv, json, re, glob, os, sys, io, contextlib
from collections import defaultdict
sys.path.insert(0, 'revisao/CIV1')
with contextlib.redirect_stdout(io.StringIO()):
    from comparar_frwiki import NOME_FR, temp
sys.stdout.reconfigure(encoding='utf-8')

P = 'data/coleta/civ-1/pacote/'
eds = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
com_tabela = [t for t in eds if len(cf[t]) > 2]


def nomes(txt):
    out = []
    for m in re.finditer(r"\[\[([^\]|]*\|)?([^\]]*)\]\]|(?:<br\s*/?>|\|\|)\s*([A-Z][\w' .-]+?)\s*(?=<br|$|\n)", txt):
        n = (m.group(2) or m.group(3) or '').strip()
        if n:
            out.append(NOME_FR.get(n, '?' + n))
    return out


fr_rel, fr_prom = {}, {}
for f in sorted(glob.glob('data/cache/revisao/CIV1/fr_[12]*.json')):
    t = temp(os.path.basename(f)[3:-5])
    w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']
    m = re.search(r"Rel.gu.s en \{\{2e\|division\}\}\|\|([^\n]*)", w)
    if m:
        fr_rel[t] = (m.group(1)[:200], nomes(m.group(1)))
    m = re.search(r"promu d.but\s*=([^\n]*)", w)
    if m:
        fr_prom[t] = nomes(m.group(1))

for i, t in enumerate(eds):
    if t not in com_tabela:
        continue
    reb = {r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado'}
    clubes = {r['clube'] for r in cf[t]}
    prox = eds[i + 1] if i + 1 < len(eds) else None
    seg = {r['clube'] for r in cf[prox]} if prox in com_tabela else None
    linha = [t, 'rebaixados no pacote: ' + ', '.join(sorted(reb))]
    if seg is not None:
        sairam = clubes - seg
        linha.append('saíram (não estão em %s): %s' % (prox, ', '.join(sorted(sairam))))
        if reb - sairam:
            linha.append('MARCADO E ESTÁ NA SEGUINTE: ' + ', '.join(sorted(reb - sairam)))
        if sairam - reb:
            linha.append('SAIU SEM MARCA: ' + ', '.join(sorted(sairam - reb)))
    else:
        linha.append(f'seguinte ({prox}) sem tabela completa')
    if t in fr_rel:
        fr = set(fr_rel[t][1])
        linha.append('fr relégués: ' + fr_rel[t][0])
        if fr != reb:
            linha.append('DIFERE DA FR: só pacote %s; só fr %s' % (sorted(reb - fr), sorted(fr - reb)))
    if prox in fr_prom:
        linha.append(f'fr promus em {prox}: ' + ', '.join(fr_prom[prox]))
    print('\n   '.join(linha))
