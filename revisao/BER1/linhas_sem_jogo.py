"""Revisão BER1 (24/12/2026): linhas do trecho da 1ª divisão de cada edição (coleta/ber-1/edicoes.py, trechos copiados para
SCRATCH/RC6/BER1/trechos.json) que parecem jogo ("A  2-1  B", "A bt B", "A drw B", "A awd B", "A w/o B", "A - B") e cujo
número de linha não aparece em nenhum fonte_id do pacote. Mostra o que o leitor deixou de fora. Só leitura.
Uso (raiz): python -I revisao/BER1/linhas_sem_jogo.py <trechos.json>"""
import csv, json, re, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from txt import linhas
sys.stdout.reconfigure(encoding='utf-8')
tr = json.load(open(sys.argv[1]))
usados = set()
for j in csv.DictReader(open('data/coleta/ber-1/pacote/partidas.csv', encoding='utf-8')):
    for f in j['fonte_id'].split():
        if f.startswith('rsssf:'):
            _, p, n = f.split(':'); usados.add((p, int(n)))
JOGO = re.compile(r"^\s*([A-Za-z][A-Za-z .'&/-]*?[A-Za-z.])\s+(\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|abd|w/o|o/w|ppd|n/p|-|wo|v)\s+([A-Za-z][A-Za-z .'&/-]*?[A-Za-z.)])(\s{2,}.*|\s*\[.*)?$", re.I)
tipos = Counter()
for t, v in tr.items():
    for p, a, b in v:
        ls = linhas(p)
        for i in range(a, b or len(ls)):
            l = ls[i]
            m = JOGO.match(l)
            if not m or (p, i) in usados or re.match(r'^\s*\d+\.', l):
                continue
            if re.match(r'^\s*(Round|Final|NB|Table|Promoted|Relegated)\b', l):
                continue
            k = m.group(2).lower().replace(' ', '')
            k = 'placar' if re.match(r'\d', k) else k
            tipos[(t, k)] += 1
            print(t, p, i, k, '|', l.strip()[:110])
print()
for (t, k), n in sorted(tipos.items()):
    print(t, k, n)
