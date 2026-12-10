"""Revisão HUN1: campeão, vice, 3º e artilheiro de cada temporada — pacote x Wikipédia húngara
("Magyar labdarúgó-bajnokság (első osztály)", seção "Eddigi bajnokságok"). Uso (raiz): python -I revisao/HUN1/comparar_podio_artilheiros.py"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
sys.path.insert(0, 'revisao/HUN1')
sys.stdout.reconfigure(encoding='utf-8')
import comparar_huwiki as H  # noqa: E402  (só CHAVES/mapa)

w = json.load(open('data/cache/revisao/HUN1/huwiki_nb1.json', encoding='utf-8'))['parse']['wikitext']
seg = w[w.find('== Eddigi bajnokságok =='):w.find('== Összesített eredmények ==')]
eds = {r['temporada']: r for r in csv.DictReader(open('data/coleta/hun-1/pacote/edicoes.csv', encoding='utf-8'))}
cf = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][int(r['posicao'])] = r['clube']
art = defaultdict(list)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/artilheiros.csv', encoding='utf-8')):
    art[r['temporada']].append(r)


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def temporada(rot):
    rot = re.sub(r'\[\[[^|\]]*\|', '', rot).replace(']]', '').strip()
    m = re.match(r'(\d{4})(?:\s*[–-]\s*(\d{4}))?', rot)
    if not m:
        return None, rot
    return (f'{m.group(1)}/{m.group(2)[2:]}' if m.group(2) else m.group(1)), rot


def links(cel):
    return re.findall(r'\[\[([^\]|]+)\|?([^\]]*)\]\]', cel)


ok = {'campeao': 0, 'vice': 0, 'terceiro': 0, 'artilheiro': 0}
tot = dict.fromkeys(ok, 0)
for bl in seg.split('\n|-')[1:]:
    cels = [c.strip() for c in re.split(r'\n\|\s*', '\n' + bl.strip()) if c.strip()]
    if len(cels) < 4:
        continue
    t, rot = temporada(cels[0].replace('align="center" |', ''))
    if t not in eds:
        if t:
            print('fora do pacote:', rot[:60], '|', ' / '.join(x[1] or x[0] for c in cels[1:3] for x in links(c)[:1]))
        continue
    clubes = set(cf[t].values())
    lado = []
    for i, k in enumerate(('campeao', 'vice', 'terceiro')):
        ls = links(cels[1 + i]) if len(cels) > 1 + i else []
        hu = H.mapa(ls[0][0], ls[0][1] or ls[0][0], clubes) if ls else None
        pkv = cf[t].get(1 + i)
        tot[k] += 1
        if hu == pkv:
            ok[k] += 1
        else:
            lado.append(f"{k}: pacote {pkv} | hu {ls[0] if ls else cels[1 + i][:40]} -> {hu}")
    # artilheiro(s)
    if len(cels) > 4:
        gols_hu = re.findall(r'(\d+)\s*gól', cels[4])
        nomes_hu = [sem_acento(x[1] or x[0]) for x in links(cels[4])]
        pa = art[t]
        tot['artilheiro'] += 1
        gp = {r['gols'] for r in pa}
        sob = [sem_acento(r['jogador']).split()[-1] for r in pa]
        if gols_hu and set(gols_hu) <= gp | set() and any(any(s in n for n in nomes_hu) for s in sob):
            ok['artilheiro'] += 1
        else:
            lado.append(f"artilheiro: pacote {[(r['jogador'], r['clube'], r['gols']) for r in pa]} | hu {re.sub(r'<[^>]+>', '', cels[4])[:160]}")
    if lado:
        print(f'### {t}')
        for l in lado:
            print('   ', l)
print('certos', ok, 'de', tot)
