"""Revisão TAHC (23/12/2026): finais da tah-copa (pacote) x Wikipédia es (finalista e placar) e en (campeão), fontes
que a coleta não usou. Só leitura. Uso (raiz): python -I revisao/TAHC/comparar_wiki.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/tah-copa/pacote/'
eds = {e['ano_fim']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
fin = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Final':
        fin.setdefault(j['temporada'], []).append(j)
def lk(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|\{\{[^}]*\}\}', '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s))).strip()
def nm(s):
    s = lk(s).replace('Fei-Pi', 'Fei Pi').replace('AS ', '').replace('A.S. ', '').strip()
    return {'Temanava': 'Tamarii Temanava', 'Tirae Hinano': 'Tiare Hinano', 'Tahití Sub-20': 'Tahiti U-20', 'Marine': 'Marine'}.get(s, s)
es = json.load(open('data/cache/revisao/TAHC/wiki_es.json', encoding='utf-8'))['parse']['wikitext']
es = es.split('=== Coupe de Polyn')[1].split('== Títulos')[0]
E = {}
for b in es.split('|-')[1:]:
    cel = [c.strip() for c in re.split(r'\|\||\n\|', b) if c.strip()]
    cel = [re.sub(r'<center>', '', c).strip() for c in cel]
    if cel and re.match(r'\d{4}', cel[0]):
        E[cel[0][:4]] = [nm(c) for c in cel[1:4]] + [''] * (3 - len(cel[1:4]))
en = json.load(open('data/cache/revisao/TAHC/wiki_en.json', encoding='utf-8'))['parse']['wikitext']
en = en.split('==List of Winners Coupe de Tahiti==')[0]
N = {m.group(1): nm(m.group(2)) for m in re.finditer(r'^\*(?:\[\[[^|]*\|)?(\d{4})(?:\]\])?: (.*)$', en, re.M)}
ok = dif = 0
for ano in sorted(set(eds) | set(E) | set(N)):
    e = eds.get(ano)
    c = nm(e['campeao']) if e and e['campeao'] else ''
    v = nm(e['vice']) if e and e['vice'] else ''
    js = fin.get(e['temporada'], []) if e else []
    pl = ' / '.join(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" + (f" pen {j['penaltis_mandante']}-{j['penaltis_visitante']}" if j['penaltis_mandante'] else '') + (' [' + j['resultado_especial'] + ']' if j['resultado_especial'] else '') + (f" {j['data']}" if j['data'] else '') for j in js)
    w = E.get(ano, ['', '', '']); n_ = N.get(ano, '')
    flag = []
    if w[0] and w[0] != c: flag.append('CAMPEÃO es')
    if w[2] and v and w[2] != v: flag.append('VICE es')
    if w[2] and not v: flag.append('vice só no es')
    if n_ and n_ != c and not n_.startswith("''"): flag.append('CAMPEÃO en')
    if flag: dif += 1
    else: ok += 1
    print(f"{ano} {'<<< ' + ', '.join(flag) if flag else 'ok'} | pacote {e['temporada'] if e else '-'}: {c} / {v} | {pl} | es: {w[0]} {w[1]} {w[2]} | en: {n_}")
print('ok', ok, 'com diferença', dif)
