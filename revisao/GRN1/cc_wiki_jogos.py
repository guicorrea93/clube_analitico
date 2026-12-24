"""Revisão GRN1 (24/12/2026, revisor cc): placares da grade de resultados (Sports results, match_A_B) de uma página de
temporada da Wikipédia en contra os jogos do pacote (mandante x visitante na fase de liga). Só leitura.
Uso (raiz): python -I revisao/GRN1/cc_wiki_jogos.py <slug> <PREFIXO> <temporada> <arquivo.json>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
S, PFX, T, F = sys.argv[1:5]
w = json.load(open(f'data/cache/revisao/{PFX}/{F}', encoding='utf-8'))['parse']['wikitext']['*']
w = w[w.index('Sports results'):]
nome = {c: n for c, n in re.findall(r'name_(\w+)\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', w)}
pj = {}
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    if j['temporada'] == T:
        pj.setdefault((j['mandante'], j['visitante']), []).append(j)
def acha(n):
    k = re.sub(r'[^a-z]', '', n.lower())[:6]
    cand = {m for m, _ in pj} | {v for _, v in pj}
    for c in cand:
        if re.sub(r'[^a-z]', '', c.lower()).startswith(k) or k in re.sub(r'[^a-z]', '', c.lower()):
            return c
    return None
ok = dif = 0
for a, b, sc in re.findall(r'match_(\w+?)_(\w+)\s*=\s*([0-9]+[–-][0-9]+)?', w):
    if not sc:
        continue
    A, B = acha(nome.get(a, a)), acha(nome.get(b, b))
    gm, gv = re.split('[–-]', sc)
    js = pj.get((A, B), [])
    if any((j['gols_mandante'], j['gols_visitante']) == (gm, gv) for j in js):
        ok += 1
    else:
        dif += 1
        print('DIF', T, A, 'x', B, 'en', sc, '| pacote', [(j['data'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial']) for j in js])
print(T, 'iguais', ok, 'diferentes', dif)
