"""Revisão SWE1: identidade dos clubes da copa (1896-1925). Para cada jogo do pacote, o link da Wikipédia sueca
(lag1/lag2 dos modelos {{Resultat}}) do mesmo jogo: um nome do pacote com dois artigos diferentes (junção suspeita) ou um
artigo com dois nomes do pacote (separação suspeita). Uso (raiz): python -I revisao/SWE1/identidade_copa.py"""
import csv, glob, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
pk = defaultdict(list)
for j in csv.DictReader(open('data/coleta/swe-1/pacote/partidas.csv', encoding='utf-8')):
    if j['temporada'].isdigit() and int(j['temporada']) <= 1925:
        pk[j['temporada']].append(j)
nome_para_link = defaultdict(lambda: defaultdict(set))
link_para_nome = defaultdict(lambda: defaultdict(set))
for f in sorted(glob.glob('data/coleta/swe-1/wikipedia-sv/*.wiki')):
    ano = re.search(r'(\d{4})\.wiki$', f).group(1)
    t = open(f, encoding='utf-8').read()
    for b in re.finditer(r'\{\{Resultat.*?\n\}\}', t, re.S):
        bl = b.group(0)
        l1 = re.search(r'\|\s*lag1\s*=\s*(.*)', bl); l2 = re.search(r'\|\s*lag2\s*=\s*(.*)', bl)
        if not (l1 and l2):
            continue
        def lk(s):
            m = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]\s*(\([^)]*\))?', s)
            return (m.group(1).strip(), (m.group(2) or m.group(1)).strip(), (m.group(3) or '').strip()) if m else (s.strip(), s.strip(), '')
        a, b2 = lk(l1.group(1)), lk(l2.group(1))
        dt = re.search(r'\|\s*datum\s*=\s*(\d+) (\w+)', bl)
        # o jogo do pacote do mesmo ano com os dois rótulos (pelo começo do nome)
        def bate(rot, nome):
            r = re.sub(r'[^a-z]', '', rot.lower()); n = re.sub(r'[^a-z]', '', nome.lower())
            return r[:6] == n[:6] or r in n or n in r
        cand = [j for j in pk[ano] if bate(a[1], j['mandante']) and bate(b2[1], j['visitante'])]
        if len(cand) >= 1:
            j = cand[0]
            for (alvo, rot, cid), nm in ((a, j['mandante']), (b2, j['visitante'])):
                nome_para_link[nm][alvo + (' ' + cid if cid else '')].add(ano)
                link_para_nome[alvo][nm].add(ano)
print('== nome do pacote com mais de um artigo/cidade na sv')
for nm, d in sorted(nome_para_link.items()):
    if len(d) > 1:
        print(f'  {nm}: ' + ' | '.join(f'{k} ({",".join(sorted(v))})' for k, v in d.items()))
print('== artigo da sv com mais de um nome no pacote')
for lk_, d in sorted(link_para_nome.items()):
    if len(d) > 1:
        print(f'  [[{lk_}]]: ' + ' | '.join(f'{k} ({",".join(sorted(v))})' for k, v in d.items()))
