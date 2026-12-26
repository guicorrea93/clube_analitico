"""Campeão, vice, 3º, nº de clubes, jogos, gols e artilheiro do pacote urs-1 contra a tabela de medalhistas da Wikipédia russa
("Чемпионат СССР по футболу"). Uso: python -I revisao/URS1/podio_ru.py"""
import csv, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
from ru_tabelas import limpa, celulas
sys.stdout.reconfigure(encoding='utf-8')
w = wikitext('URS1', 'Чемпионат СССР по футболу')
mapa = {a: max(c, key=c.get) for a, c in json.load(open('revisao/URS1/mapa_artigos.json', encoding='utf-8')).items()}
RL = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
ed = list(csv.DictReader(open('data/coleta/urs-1/pacote/edicoes.csv', encoding='utf-8')))
cf = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/urs-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
conf = {r['temporada']: r for r in csv.DictReader(open('data/coleta/urs-1/pacote/conferencia.csv', encoding='utf-8'))}
art = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/urs-1/pacote/artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)
# blocos da tabela: linha "!N" seguida de "![[Чемпионат ... 19xx]]"
blocos = re.split(r"\n\|-\s*\n", w)
linhas = []
for b in blocos:
    m = re.search(r"!\s*\[\[(Чемпионат СССР по футболу (19\d\d)[^|\]]*)\|([^\]]+)\]\]", b)
    if not m or int(m.group(2)) < 1936:
        continue
    resto = b[m.end():]
    cels = [c for c in re.split(r"\n\|", resto)[1:] if c.strip()]
    linhas.append((m.group(3), cels))
assert len(linhas) == len(ed), (len(linhas), len(ed))
ok = tot = 0
for (rot, cels), e in zip(linhas, ed):
    t = e['temporada']
    def clube(c):
        mm = [x for x in RL.finditer(c) if not x.group(1).startswith('Файл')]
        return mapa.get(mm[0].group(1).strip(), mm[0].group(1)) if mm else limpa(c)
    camp, vice, ter = clube(cels[0]), clube(cels[1]), clube(cels[2])
    ncl, nj, ng = [num for num in (limpa(c) for c in cels[3:6])]
    artil = re.sub(r"\s+", " ", limpa(RL.sub(lambda x: x.group(2) or x.group(1), cels[7]))).strip()
    gart = limpa(cels[8]) if len(cels) > 8 else ''
    p3 = next((r['clube'] for r in cf[t] if r['posicao'] == '3'), '')
    nj_p, ng_p = conf[t]['jogos'], conf[t]['gols']
    probs = []
    if camp != e['campeao']: probs.append(f'campeão ru {camp} pac {e["campeao"]}')
    if vice != e['vice']: probs.append(f'vice ru {vice} pac {e["vice"]}')
    if ter != p3: probs.append(f'3º ru {ter} pac {p3}')
    if ncl != e['num_clubes']: probs.append(f'clubes ru {ncl} pac {e["num_clubes"]}')
    if nj != nj_p: probs.append(f'jogos ru {nj} pac {nj_p}')
    if ng != ng_p: probs.append(f'gols ru {ng} pac {ng_p}')
    pa = '; '.join(f"{r['jogador']} ({r['clube']}) {r['gols']}" for r in art[t])
    gols_ru = re.findall(r"\d+", gart)
    gols_pa = [r['gols'] for r in art[t]]
    if not gols_pa or (gols_ru and gols_ru[0] != gols_pa[0]):
        probs.append(f'artilheiro ru "{artil}" {gart} | pac {pa}')
    tot += 1
    if probs:
        print(f'{t}: ' + ' | '.join(probs))
    else:
        ok += 1
print(f'\n{ok} de {tot} temporadas sem diferença (campeão, vice, 3º, nº de clubes, jogos, gols, gols do artilheiro)')
