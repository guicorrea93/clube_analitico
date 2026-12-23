"""Artilheiro de cada edição: pacote x Futebol Nacional (resumo) x Bola n@ Área (almanaque). D-75: só com duas fontes
que se conferem. Uso: python -I revisao/BRDF1/artilheiros.py <slug>"""
import csv, json, re, sys, unicodedata, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import PREFIXO  # noqa: E402
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
slug = sys.argv[1]
pref = PREFIXO[slug]


def ch(s):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower())


fn = {r['temporada'].replace(' (Amador)', ' Amador'): r['artilheiro'] for r in json.load(open(RAIZ / 'revisao' / pref / 'fn_resumo.json', encoding='utf-8'))}
bola = {}
for k, v in json.load(open(RAIZ / 'revisao' / pref / 'listas.json', encoding='utf-8'))['bola'].items():
    for l in v:
        if len(l) >= 4:
            bola.setdefault(k.strip()[:4], '%s %s' % (l[2], l[3]))
art = collections.defaultdict(list)
for a in csv.DictReader(open(RAIZ / 'data' / 'coleta' / slug / 'pacote' / 'artilheiros.csv', encoding='utf-8')):
    art[a['temporada']].append(a)
tot = collections.Counter()
for t, lst in sorted(art.items()):
    top = max(int(a['gols']) for a in lst)
    tops = [a for a in lst if int(a['gols']) == top]
    res = {}
    for nome, txt in (('FN', fn.get(t, '')), ('Bola', bola.get(t[:4], '') if 'Amador' not in t else '')):
        if not txt or re.fullmatch(r'[-\s?]*', txt):
            res[nome] = None
            continue
        m = re.search(r'(\d+)\s*(gols?)?\s*$', txt.strip())
        g = int(m[1]) if m else None
        nomes = ch(txt)
        ok_nome = any(ch(a['jogador']) and (ch(a['jogador']) in nomes or ch(a['jogador']).split()[0] in nomes) for a in tops)
        res[nome] = 'ok' if ok_nome and g == top else 'nome' if ok_nome else 'gols' if g == top else 'outro'
    conf = sum(1 for v in res.values() if v == 'ok')
    fonte = tops[0]['fonte']
    tot['edições'] += 1
    tot['confirmado por FN ou Bola'] += conf > 0
    if conf == 0:
        tot['sem 2ª fonte'] += 1
        print(t, '; '.join('%s (%s) %s' % (a['jogador'], a['clube'], a['gols']) for a in tops), '|', fonte[:60], '| FN:', fn.get(t, '')[:70], '| Bola:', bola.get(t[:4], '')[:60])
print(dict(tot))
