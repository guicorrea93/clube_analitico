"""Compara a matriz de resultados (Module:Sports results, match_X_Y) de um artigo de temporada da Wikipédia com os jogos do pacote.
python -I revisao/AFC/wiki_matriz.py <slug> <temporada> <lang> <titulo> [fase]"""
import csv, sys, re, os, unicodedata, difflib
from collections import Counter
sys.path.insert(0, os.path.join(os.getcwd(), 'revisao', 'AFC'))
import wiki
sys.stdout.reconfigure(encoding='utf-8')
slug, temp, lang, titulo = sys.argv[1:5]; fase = sys.argv[5] if len(sys.argv) > 5 and not sys.argv[5].startswith("-") and '=' not in sys.argv[5] else None
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(fc|sc|cd|gd|as|ac|cs|al|sports?|club|clube|de|do|da|du|f\.c\.|s\.c\.|united)\b', ' ', s)
    return re.sub(r'[^a-z0-9 ]', ' ', s).split()
t = wiki.wikitexto(lang, titulo)
names = {}
for m in re.finditer(r'\|\s*name_([A-Za-z0-9]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^\n|\[{])*)', t):
    v = re.sub(r'\{\{[^}]*\}\}', '', m.group(2)); v = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', v).strip()
    names[m.group(1)] = v
res = {}
for m in re.finditer(r'\|\s*match_([A-Za-z0-9]+)_([A-Za-z0-9]+)\s*=\s*((?:(?!\|\s*match_)[^\n])*)', t):
    v = re.sub(r'<ref.*?(</ref>|/>)', '', m.group(3)); v = re.sub(r'\{\{(?:nowrap|Nowrap|0)\|', '', v)
    s = re.search(r'(\d+)\s*[–\-]\s*(\d+)', v)
    if s: res[(m.group(1), m.group(2))] = (int(s.group(1)), int(s.group(2)), v.strip()[:40])
pa = [p for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')) if p['temporada'] == temp and (not fase or p['fase'] == fase) and not p['fase'].startswith('Desempate')]
cl = {}
for c in csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')):
    cl[c['clube']] = [c['clube']] + [x.split(':')[1] for x in c['nomes_fonte'].split('|') if ':' in x]
clubes = sorted({p['mandante'] for p in pa} | {p['visitante'] for p in pa})
mapa = {}
for ab, nm in names.items():
    best = max(clubes, key=lambda c: max(difflib.SequenceMatcher(None, ' '.join(norm(nm)), ' '.join(norm(x))).ratio() for x in cl.get(c, [c])))
    mapa[ab] = best
for a in sys.argv[5:]:
    if '=' in a:
        k, v = a.split('=', 1); mapa[k] = v
inv = Counter(mapa.values())
dup = [c for c, n in inv.items() if n > 1]
jogos = {}
for p in pa:
    jogos.setdefault((p['mandante'], p['visitante']), []).append(p)
ok = dif = falta = 0; difs = []
for (a, b), (gm, gv, txt) in res.items():
    if a not in mapa or b not in mapa: continue
    js = jogos.get((mapa[a], mapa[b]))
    if not js: falta += 1; difs.append(('SO_WIKI', mapa[a], f'{gm}-{gv}', mapa[b], txt)); continue
    if any(j['gols_mandante'] == str(gm) and j['gols_visitante'] == str(gv) for j in js): ok += 1
    else:
        dif += 1; difs.append(('DIF', js[0]['data'], mapa[a], f"pacote {js[0]['gols_mandante']}-{js[0]['gols_visitante']} {js[0]['resultado_especial']}", f'wiki {gm}-{gv} [{txt}]', mapa[b]))
print('   mapa:', {k: (names[k], v) for k, v in mapa.items()} if '-v' in sys.argv else '')
print(f'{slug} {temp} x {lang}:{titulo}: {len(names)} clubes na wiki, {len(res)} resultados; iguais {ok}, diferentes {dif}, só na wiki {falta}; mapeamento duplicado: {dup}')
for d in difs: print('  ', d)
