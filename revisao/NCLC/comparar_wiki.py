"""Revisão NCLC (23/12/2026): finais da ncl-copa (pacote) x Wikipédia nl e de (fontes que a coleta não usou). Só leitura.
Uso (raiz): python -I revisao/NCLC/comparar_wiki.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ncl-copa/pacote/'
eds = {e['ano_fim']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
fin = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Final':
        fin.setdefault(j['temporada'], []).append(j)
def lk(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|\{\{[^}]*\}\}', '', re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s))).strip()
nl = json.load(open('data/cache/revisao/NCLC/wiki_nl.json', encoding='utf-8'))['parse']['wikitext']
W = {}
for m in re.finditer(r'^\| (\d{4}) \|\|(.*?)\|\|(.*?)\|\|(.*)$', nl, re.M):
    W[m.group(1)] = (lk(m.group(2)), lk(m.group(3)), lk(m.group(4)))
de = json.load(open('data/cache/revisao/NCLC/wiki_de.json', encoding='utf-8'))['parse']['wikitext']
D = {}
for b in de.split('|- style')[1:]:
    ls = [l[1:] for l in b.split('\n')[1:] if l.startswith('|')]
    if len(ls) >= 4:
        a = re.search(r'\d{4}', ls[0])
        k = a.group(0) if a else D_last + 'R'
        D_last = k if a else D_last
        D[k] = (lk(ls[1]).strip("'"), lk(ls[2]).strip("'"), lk(ls[3]))
for ano in sorted(set(eds) | set(W)):
    e = eds.get(ano)
    js = fin.get(e['temporada'], []) if e else []
    pl = ' / '.join(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" + (f" pen {j['penaltis_mandante']}-{j['penaltis_visitante']}" if j['penaltis_mandante'] else '') + (' [' + j['resultado_especial'] + ']' if j['resultado_especial'] else '') + (' aet' if 'prorroga' in j['observacao'] else '') + (f" {j['data']}" if j['data'] else '') for j in js)
    print(f"{ano} PACOTE {e['campeao'] + ' / ' + e['vice'] if e else '-'} | {pl}")
    print(f"     NL     {' / '.join(W.get(ano, ('-',)))}")
    print(f"     DE     {' / '.join(D.get(ano, ('-',)))}" + (f"  || replay {' / '.join(D[ano + 'R'])}" if ano + 'R' in D else ''))
