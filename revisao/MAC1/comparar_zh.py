"""Revisão MAC1 (02/01/2027): classificação do pacote x as tabelas ("Sports table") dos artigos de temporada da Wikipédia
em chinês (zh_<ano>.json no cache; a fonte que elas citam é o site da federação, macaufa.com). Para cada tabela do artigo:
as linhas (V-E-D, gols) que batem com uma linha do pacote (mesma fase na observação quando há duas fases) e as que não
batem. Os nomes chineses não são traduzidos: a linha casa pelos números, e o código da equipe (ex.: BEN) mostra qual é.
Uso (raiz): python -I revisao/MAC1/comparar_zh.py <pasta do pacote> <ano> [...]"""
import csv, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
pub = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    pub[r['temporada']].append(r)
for ano in sys.argv[2:]:
    w = json.load(open(f'data/cache/revisao/MAC1/zh_{ano}.json', encoding='utf-8')).get('parse', {}).get('wikitext', {}).get('*', '')
    tabs = re.findall(r'\{\{#invoke:[Ss]ports table\|main(.*?)\n\}\}', w, re.S)
    linhas_p = [(r['clube'], tuple(int(r[k] or -1) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')), 'final') for r in cf[ano]]
    linhas_p += [(r['clube'], tuple(int(r[k] or -1) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')), r['fase'] + ' ' + r['grupo']) for r in pub[ano]]
    for i, tb in enumerate(tabs):
        upd = re.search(r'\|update=([^\n|]*)', tb)
        times = re.findall(r'win_(\w+)\s*=\s*(\d+)\s*\|draw_\1\s*=\s*(\d+)\s*\|loss_\1\s*=\s*(\d+)\s*\|gf_\1\s*=\s*(\d+)\s*\|ga_\1\s*=\s*(\d+)', tb)
        ok, nao = [], []
        for cod, *n in times:
            n = tuple(int(x) for x in n)
            casa = [c for c, m, f in linhas_p if m == n]
            (ok if casa else nao).append((cod, n, casa[:1]))
        print(f"{ano} tabela {i + 1} (update {upd.group(1).strip() if upd else '?'}): {len(times)} linhas, batem {len(ok)}")
        for cod, n, _ in nao:
            print(f"    NÃO BATE {cod} V-E-D {n[0]}-{n[1]}-{n[2]} gols {n[3]}-{n[4]}")
