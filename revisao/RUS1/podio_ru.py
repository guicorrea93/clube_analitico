"""rus-1: campeão, vice e 3º do pacote x tabela "Призёры" da Wikipédia russa; artilheiro x a página de cada temporada
(infobox "лучший бомбардир"). Uso: python -I revisao/RUS1/podio_ru.py"""
import csv, json, os, re, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'URS1'))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
RL = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
w = wikitext('RUS1', 'Чемпионат России по футболу')
mapa = {a: max(c, key=c.get) for a, c in json.load(open('revisao/RUS1/mapa_artigos.json', encoding='utf-8')).items()}
ed = {e['temporada']: e for e in csv.DictReader(open('data/coleta/rus-1/pacote/edicoes.csv', encoding='utf-8'))}
cf = collections.defaultdict(dict)
for r in csv.DictReader(open('data/coleta/rus-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['posicao']] = r['clube']
art = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/rus-1/pacote/artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)
tit = dict(json.load(open('revisao/RUS1/titulos_ruwiki.json', encoding='utf-8')))
sec = w[w.index('== Призёры =='):w.index('== Достижения ==')]
ok = tot = 0
vistos = set()
for l in sec.split('\n'):
    m = re.match(r"\|\s*'''\d+'''\s*\|\|\s*\[\[Чемпионат России по футболу ([\d/]+)\|", l)
    if not m:
        continue
    a = m.group(1)
    temp = a if '/' not in a else a[:4] + '/' + a[-2:]
    if temp not in ed or temp in vistos:
        continue
    vistos.add(temp)
    cels = l.split('||')[2:5]
    clubes = []
    for c in cels:
        lk = RL.search(c)
        clubes.append(mapa.get(lk.group(1).strip(), lk.group(1)) if lk else c.strip())
    p = [cf[temp].get('1'), cf[temp].get('2'), cf[temp].get('3')]
    tot += 1
    if clubes == p:
        ok += 1
    else:
        print(f'{temp}: ru {clubes} | pacote {p}')
print(f'pódio: {ok} de {tot} iguais')
# artilheiros pela infobox de cada temporada
oka = tota = 0
for temp in ed:
    ws = wikitext('RUS1', tit[temp]) or ''
    mb = re.search(r"\|\s*лучший бомбардир\s*=(.*?)\n\|\s*результат бомбардира\s*=\s*([^\n]*)", ws, re.S)
    if not mb:
        print(f'{temp}: sem infobox de artilheiro'); continue
    nomes = re.sub(r"\s+", " ", RL.sub(lambda x: x.group(2) or x.group(1), re.sub(r"\{\{[^{}]*\}\}", "", mb.group(1)))).strip()
    g = re.findall(r"\d+", mb.group(2))
    pa = art.get(temp, [])
    tota += 1
    gp = sorted({r['gols'] for r in pa})
    if pa and g and gp == [g[0]]:
        oka += 1
    else:
        print(f"{temp}: artilheiro ru '{nomes}' {mb.group(2).strip()} | pacote {[(r['jogador'], r['clube'], r['gols']) for r in pa]}")
print(f'artilheiros: {oka} de {tota} com o mesmo número de gols')
