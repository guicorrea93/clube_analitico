"""Revisão CHN1: ordem da classificação final do pacote (commit eaf5088a) x a ordem da tabela da Wikipédia en (artigos de temporada
baixados pela coleta, data/coleta/chn-1/wikipedia/temporadas/; lidos com wiki._bloco/_nomes do código do commit, só leitura).
A coleta comparou os números (V/E/D/gols), não a ordem. Saída: revisao/CHN1/ordem_wiki.txt. Uso (raiz): python -I revisao/CHN1/ordem_wiki.py"""
import csv, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, r'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/CHN1/coleta')
sys.path.insert(0, 'revisao/CHN1'); from pac import PAC
sys.stdout.reconfigure(encoding='utf-8')
import wiki
wiki.PASTA = Path('data/coleta/chn-1/wikipedia/temporadas').resolve()  # o código copiado acha as páginas pela pasta dele
C = defaultdict(list)
for r in csv.DictReader(open(PAC + 'classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']].append(r)
out = []
for tp in sorted(C):
    if tp in ('2020', '2021'):
        continue
    t = wiki._texto(tp); ini = 0; achou = None
    while True:
        b = wiki._bloco(t, 'sports table', ini)
        if not b: break
        ini = t.find(b, ini) + len(b)
        m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
        ordem = [x.strip() for x in m.group(1).split(',')] if m else [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]
        if len(ordem) == len(C[tp]):
            try:
                nomes = wiki._nomes(b, tp)
            except SystemExit as e:
                out.append(f'{tp}: {e}'); break
            if all(c in nomes for c in ordem):
                achou = [nomes[c][0] for c in ordem]; break
    pac = [r['clube'] for r in sorted(C[tp], key=lambda r: int(r['posicao']))]
    if not achou:
        out.append(f'{tp}: sem tabela completa na Wikipédia en'); continue
    if achou == pac:
        out.append(f'{tp}: ordem igual ({len(pac)})')
    else:
        d = [f'{i+1}º pacote {a} / wiki {b}' for i, (a, b) in enumerate(zip(pac, achou)) if a != b]
        out.append(f'{tp}: ORDEM DIFERENTE: ' + '; '.join(d))
Path('revisao/CHN1/ordem_wiki.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
