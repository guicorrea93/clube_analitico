"""Revisão SKN1 (24/12/2026): linhas de jogo das páginas da RSSSF (no trecho de cada edição da skn-1, edicoes.py) que não
viraram jogo no pacote (fonte_id), por tipo de resultado (placar, drw, bt/lt, awd, w/o, n/p, ppd, "-"). Só leitura.
Uso (raiz): python -I revisao/SKN1/linhas_fora.py"""
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'coleta/comum-concacaf'); sys.path.insert(0, 'coleta/skn-1')
import edicoes, rsssf_concacaf as R
P = 'data/coleta/skn-1/pacote/'
usadas = set()
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    _, pg, k = j['fonte_id'].split(':')
    usadas.add((pg, int(k)))
TOK = r"(\d{1,2}\s*-\s*\d{1,2}|drw|bt|lt|awd|w/o|o/w|n/p|ppd|abd|unk|-)"
RX = re.compile(rf"^\s*([A-Z][A-Za-z.&'/ ]*?[A-Za-z.)])\s{{1,}}{TOK}\s{{1,}}([A-Z][A-Za-z.&'/ ]*?[A-Za-z.])(\s{{2,}}.*|\s*\[.*)?$")
cont = Counter(); fora = defaultdict(list)
for e in edicoes.EDICOES:
    for pg, a, z in e.trechos:
        ls = R.texto(Path(f'data/coleta/skn-1/rsssf/{pg}.html'))
        for k in range(a, z or len(ls)):
            m = RX.match(ls[k])
            if not m or re.match(r'^\s*\d', ls[k]):
                continue
            tok = m.group(2).replace(' ', '')
            t = 'placar' if re.match(r'\d', tok) else tok
            ok = (pg, k) in usadas
            cont[(t, ok)] += 1
            if not ok and t not in ('-', 'ppd'):
                fora[e.temporada].append(f'{pg}:{k} {ls[k].strip()[:110]}')
print('linhas de jogo por tipo (tipo, virou jogo):', sorted(cont.items()))
for t, ls in fora.items():
    print(f'== {t} ({len(ls)})')
    for l in ls: print('   ', l)
