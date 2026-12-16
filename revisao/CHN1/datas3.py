"""Revisão CHN1: para cada jogo em que a data do pacote difere da do transfermarkt (comparar_tm.py), a data da RSSSF (3ª opinião,
lida com o leitor da própria coleta, coleta/chn-1/fontes.py do commit eaf5088a, cópia em SCRATCH/CHN1/coleta, só leitura). Diz quem tem 2 fontes a favor.
Saída: revisao/CHN1/datas3.txt.  Uso (raiz): python -I revisao/CHN1/datas3.py"""
import re, sys
from pathlib import Path
sys.path.insert(0, r'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/CHN1/coleta')  # código do commit eaf5088a (git show)
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(1, 'coleta/comum-asia')  # datas_rsssf.py (igual ao do commit eaf5088a)
import fontes, ler_rsssf, wiki
from pathlib import Path as _P
ler_rsssf.PASTA = _P('data/coleta/chn-1/rsssf').resolve(); wiki.PASTA = _P('data/coleta/chn-1/wikipedia/temporadas').resolve()  # o código copiado acha as páginas pela pasta dele
linhas = [l for l in open('revisao/CHN1/comparar_tm.txt', encoding='utf-8') if ' DATA ' in l and 'SEM DATA' not in l]
cache, out, cont = {}, [], {}
for l in linhas:
    tp = l[:4]
    m = re.search(r'pacote (\S+) (.+?) (\d+)-(\d+) (.+?) \[(\w+)\] \| tm (\S+) (.+?) (\d+)-(\d+) (.+?) \|', l)
    dp, pm, a, b, pv, fonte, dt, tm_m, c, d, tm_v = m.groups()
    if tp not in cache:
        try:
            cache[tp] = fontes.rsssf_jogos(tp)
        except Exception as e:
            cache[tp] = []
    rs = [j for j in cache[tp] if {j['mandante'], j['visitante']} == {pm, pv} and j.get('data')]
    drs = sorted({j['data'] for j in rs})
    # a data da RSSSF mais perto de qualquer uma das duas
    perto = min(drs, key=lambda x: min(abs(hash(0)) * 0 + abs((__import__('datetime').date.fromisoformat(x) - __import__('datetime').date.fromisoformat(dp)).days), abs((__import__('datetime').date.fromisoformat(x) - __import__('datetime').date.fromisoformat(dt)).days))) if drs else None
    if perto == dp:
        v = 'RSSSF = PACOTE'
    elif perto == dt:
        v = 'RSSSF = TM (pacote contra 2)'
    else:
        v = f'RSSSF {perto} (outra)' if perto else 'RSSSF sem o jogo/sem data'
    cont[v.split(' (')[0]] = cont.get(v.split(' (')[0], 0) + 1
    out.append(f"{v:28} | {l.strip()[:200]} | RSSSF datas do par: {drs}")
out.sort()
out.append(str(cont))
Path('revisao/CHN1/datas3.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
