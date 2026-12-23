"""Revisão ASA1 (23/12/2026): soma os jogos da plataforma (saída de plataforma.py, linhas "só na plataforma") de uma
edição sem jogos no pacote e compara com a classificação do pacote. Só leitura.
Uso (raiz): python -I revisao/ASA1/plataforma_tabela.py <ano>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
A = sys.argv[1]
s = defaultdict(lambda: [0] * 6)
rx = re.compile(r'só na plataforma: \S+ (.+?) (\d+)-(\d+) (.+?) \(jogo')
for l in open(f'revisao/ASA1/plataforma_{A}.txt', encoding='utf-8'):
    m = rx.search(l)
    if not m: continue
    a, ga, gb, b = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    for c, x, y in ((a, ga, gb), (b, gb, ga)):
        r = s[c]; r[0] += 1; r[4] += x; r[5] += y
        r[1 if x > y else 2 if x == y else 3] += 1
for r in csv.DictReader(open('data/coleta/asa-1/pacote/classificacao_final.csv', encoding='utf-8')):
    if r['temporada'] != A: continue
    p = s.get(r['clube'], [0] * 6)
    pts = p[1] * 3 + p[2]
    print(f"{r['posicao']:>2} {r['clube']:<18} pacote J{r['jogos']} V{r['vitorias']} E{r['empates']} D{r['derrotas']} {r['gols_pro']}-{r['gols_contra']} {r['pontos']}pts"
          f" | plataforma J{p[0]} V{p[1]} E{p[2]} D{p[3]} {p[4]}-{p[5]} {pts}pts")
