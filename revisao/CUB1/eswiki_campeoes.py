"""Revisão CUB1 (16/12/2026): lê a tabela "Títulos nacionales por años" da Wikipédia es (Campeonato Nacional de Fútbol de
Cuba; cache data/cache/revisao/CUB1/es_campeonato.txt) e compara campeão, vice e 3º com o pacote (edicoes.csv e
classificacao_final.csv) e com a lista da RSSSF (3º lugar). Só leitura. Uso (raiz): python -I revisao/CUB1/eswiki_campeoes.py"""
import csv, re, sys, unicodedata, html
sys.stdout.reconfigure(encoding='utf-8')
W = open('data/cache/revisao/CUB1/es_campeonato.txt', encoding='utf-8').read()
sec = W[W.index('== Títulos nacionales por años'):W.index('== Títulos por club')]
linhas = []
for bloco in sec.split('\n|-')[1:]:
    cel = [re.sub(r'^.*?\|\s*(?=[^|]*$)', '', c).strip() if '|' in c else c.strip() for c in re.findall(r'^\|(?!\-)(.*)$', bloco, re.M)]
    cel = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c) for c in cel]
    cel = [re.sub(r"\{\{[^}]*\}\}|<ref[^>]*/>|<ref.*?</ref>|'''?", '', c).strip() for c in cel]
    if cel and re.match(r'^\d{4}', cel[0]):
        linhas.append(cel)
def k(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(cuba\)|\bfc\b|\bsc\b|\bcd\b|\bac\b|\bfbc\b|club|deportivo|ciudad de|ciudad|provincia de', ' ', s)
    return re.sub(r'[^a-z]', '', s)
P = 'data/coleta/cub-1/pacote/'
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
terc = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['posicao'] == '3':
        terc[r['temporada']] = r['clube']
def norm_t(t):
    t = t.replace('–', '-').replace('—', '-')
    m = re.match(r'(\d{4})\s*[-/]\s*(\d{2,4})', t)
    if m:
        return f"{m.group(1)}/{m.group(2)[-2:]}"
    return t[:4]
ok_c = ok_v = n_c = n_v = 0
for cel in linhas:
    t = norm_t(cel[0])
    camp = cel[2] if len(cel) > 2 else ''
    vice = cel[3] if len(cel) > 3 else ''
    gol = ' | '.join(cel[4:7]) if len(cel) > 4 else ''
    p = ed.get(t)
    if not p:
        print('es sem edição no pacote:', cel[0], camp, vice)
        continue
    n_c += 1
    sc = k(camp) == k(p['campeao']) or (k(camp) in k(p['campeao']) and k(camp)) or (k(p['campeao']) in k(camp) and k(p['campeao']))
    ok_c += bool(sc)
    sv = None
    if vice and p['vice']:
        n_v += 1
        sv = k(vice) == k(p['vice']) or k(vice) in k(p['vice']) or k(p['vice']) in k(vice)
        ok_v += bool(sv)
    marca = ('' if sc else ' CAMPEÃO DIFERENTE') + ('' if sv in (None, True) else ' VICE DIFERENTE') + (' VICE SÓ NA ES' if vice and not p['vice'] else '')
    print(f"{t:8} es: {camp} / {vice} | pacote: {p['campeao']} / {p['vice']} | 3º pacote: {terc.get(t, '')} | gol: {gol}{marca}")
print(f'campeões iguais {ok_c} de {n_c}; vices iguais {ok_v} de {n_v}')
print('sem linha na es:', sorted(set(ed) - {norm_t(c[0]) for c in linhas}))
