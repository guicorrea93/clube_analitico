"""Revisão MTQ1/GLP1 (24/12/2026): tabelas das páginas da RSSSF da coleta com a linha tracejada ("-----") de corte: quem
fica abaixo da linha, se o pacote marca rebaixado e se o clube joga a 1ª divisão no ano seguinte (pacote). Os nomes da
página viram os do pacote pela função clube() da própria coleta (coleta/<slug>/clubes_*.py; só leitura).
Uso (raiz): python -I revisao/MTQ1/linha_corte.py <slug> <pagina> [<pagina> ...]"""
import csv, html, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
sys.path.insert(0, f'coleta/{S}')
clube = __import__('clubes_mtq' if S == 'mtq-1' else 'clubes_glp').clube
P = f'data/coleta/{S}/pacote/'
eds = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
jog = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jog[j['temporada']] |= {j['mandante'], j['visitante']}
TEMP = re.compile(r'^(\d{4}(?:/\d{2})?)\s{2,}\S')
LIN = re.compile(r'^\s*(\d{1,2})\.\s*([^\d\[]+?)\s{2,}')
for pag in sys.argv[2:]:
    L = html.unescape(re.sub(r'<[^>]+>', '', open(f'data/coleta/{S}/rsssf/{pag}.html', encoding='latin-1').read())).split('\n')
    m = re.search(r'(\d{2})$', pag)
    temp = None
    if m and not pag.endswith('pre61'):
        a = int(m.group(1)); a = 1900 + a if a > 30 else 2000 + a
        temp = f'{a - 1}/{str(a)[2:]}'
    abaixo, em_tab, nivel1 = [], False, True
    for l in L:
        mt = TEMP.match(l)
        if mt and pag.endswith('pre61'):
            temp, abaixo, em_tab, nivel1 = mt.group(1), [], False, True
            continue
        if re.search(r'(?i)premi[eè]re division|seconde division|promotion d|second level|deuxi', l):
            nivel1 = False
        if not nivel1 or not temp:
            continue
        if re.match(r'^\s*-{10,}\s*$', l):
            em_tab = True; continue
        mm = LIN.match(l)
        if mm and em_tab:
            nome = mm.group(2).strip()
            ano = int(temp[:4])
            c = clube(nome, ano) or '?' + nome
            if temp not in eds:
                continue
            i = eds.index(temp)
            prox = eds[i + 1] if i + 1 < len(eds) else None
            joga = prox and (c in cf[prox] or c in jog[prox])
            r = cf[temp].get(c)
            print(f"{pag}\t{temp}\t{mm.group(1)}º\t{c}\tpacote: {r['situacao'] or '(sem marca)' if r else 'fora da classificação'}\t{prox}: {'JOGA' if joga else ('não joga' if prox and (cf[prox] or jog[prox]) else 'sem dados')}\t| {l.strip()[:70]}")
        elif not mm and l.strip() == '':
            em_tab = False
