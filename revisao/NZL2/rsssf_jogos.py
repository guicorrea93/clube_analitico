"""Revisão NZL2 (23/12/2026): jogos das ligas regionais que a RSSSF traz rodada a rodada (nzYY.html de
data/coleta/nzl-1/rsssf/; a coleta da nzl-2 não usou esses jogos) x partidas.csv do pacote da nzl-2 (matriz do
Ultimate NZ Soccer). Diz quantos jogos casam (mesmo ano, mesmo grupo, mesmo mandante e visitante), quantos têm o mesmo
placar, quais diferem e quantas datas a RSSSF daria (o pacote não tem datas nas ligas regionais). Só leitura.
Uso (raiz): python -I revisao/NZL2/rsssf_jogos.py   Saída: revisao/NZL2/rsssf_jogos.txt
"""
import csv
import html
import re
import sys
from collections import defaultdict, Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path('revisao/NZL2').resolve()))
from rsssf_tabelas import arq, score  # noqa: E402

P = Path('data/coleta/nzl-2/pacote')
MESES = {m: i for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split(), 1)}
JOGO = re.compile(r"^\s*([A-Za-z][A-Za-z .'`&/()-]*?[A-Za-z.)])\s+(\d{1,2})\s*-\s*(\d{1,2})\s+([A-Za-z][A-Za-z .'`&/()-]*?[A-Za-z.)])\s*(\[.*)?$")
DATA = re.compile(r'^\s*\[?([A-Z][a-z]{2})[a-z]*\s+(\d{1,2})\]?\s*$')

nomes_ano = defaultdict(lambda: defaultdict(set))   # ano -> clube -> nomes da fonte
for r in csv.DictReader(open(P / 'clubes.csv', encoding='utf-8')):
    for item in r['nomes_fonte'].split('|'):
        _, nome, anos = item.split(':')
        a0, _, a1 = anos.partition('-')
        for a in range(int(a0), int(a1 or a0) + 1):
            nomes_ano[a][r['clube']].add(nome)
jogos = defaultdict(list)
grupo_de = defaultdict(dict)
for j in csv.DictReader(open(P / 'partidas.csv', encoding='utf-8')):
    a = int(j['temporada'])
    if j['fase'] != 'Ligas regionais' or j['data']:
        continue
    jogos[(a, j['grupo'], j['mandante'], j['visitante'])].append(j)
    grupo_de[a][j['mandante']] = j['grupo']
    grupo_de[a][j['visitante']] = j['grupo']

cache = {}


def mapa(nome, ano):
    """Nome da RSSSF -> clube do pacote no ano: nota >= 0.9; "2nds"/"B"/"Res" só casa com time B, e o nome sem
    sufixo só com time principal."""
    k = (nome, ano)
    if k in cache:
        return cache[k]
    n = re.sub(r'\s*\((n|2nds)\)', lambda m: ' 2nds' if m[1] == '2nds' else '', nome)
    reserva = bool(re.search(r'(?i)(2nds|b|res|reserves)\.?$', n))
    base = re.sub(r'(?i)\s+(2nds|b|res|reserves)\.?$', '', n)
    best, sc = None, 0
    for c in grupo_de[ano]:
        if c.endswith(' B') != reserva:
            continue
        cb = re.sub(r' [BC]$', '', c)
        s = max([score(base, cb)] + [score(base, x) for x in nomes_ano[ano].get(c, [])])
        if s > sc:
            best, sc = c, s
    cache[k] = best if sc >= 0.9 else None
    return cache[k]


tot = Counter()
difs, datas_por = [], Counter()
for ano in range(1970, 2026):
    f = arq(ano)
    if not f.exists():
        continue
    t = html.unescape(re.sub(r'<[^>]+>', '', f.read_text(encoding='latin-1')))
    secao, data = '', ''
    for ln in t.splitlines():
        s = ln.strip()
        if re.search(r'(?i)chatham cup|\bcup\b|trophy|shield|knock-?out', s) and not JOGO.match(ln):
            secao = 'copa'
        elif re.search(r'(?i)league|premier|federation|zone|division', s) and not JOGO.match(ln):
            secao = 'liga'
        if (m := DATA.match(ln)) and m[1].lower() in MESES:
            data = f'{ano}-{MESES[m[1].lower()]:02d}-{int(m[2]):02d}'
            continue
        m = JOGO.match(ln)
        if not m or secao != 'liga':
            continue
        h, a = mapa(m[1].strip(), ano), mapa(m[4].strip(), ano)
        if not h or not a or h == a or grupo_de[ano][h] != grupo_de[ano][a]:
            continue
        g = grupo_de[ano][h]
        gh, ga = int(m[2]), int(m[3])
        cand = jogos.get((ano, g, h, a), [])
        tot['linhas casadas a clubes do mesmo grupo'] += 1
        if not cand:
            inv = jogos.get((ano, g, a, h), [])
            if any(int(x['gols_mandante'] or -1) == ga and int(x['gols_visitante'] or -1) == gh for x in inv):
                tot['mando invertido (placar igual)'] += 1
            else:
                tot['sem o jogo no pacote'] += 1
                difs.append(f'{ano}\t{g}\t{data}\tRSSSF {m[1].strip()} {gh}-{ga} {m[4].strip()}\tpacote: sem {h} x {a}'
                            f" (no outro mando: {[x['gols_mandante'] + '-' + x['gols_visitante'] for x in inv]})")
            continue
        if any(x['gols_mandante'] != '' and int(x['gols_mandante']) == gh and int(x['gols_visitante']) == ga for x in cand):
            tot['placar igual'] += 1
            if data:
                datas_por[(ano, g)] += 1
        else:
            tot['placar diferente'] += 1
            difs.append(f'{ano}\t{g}\t{data}\tRSSSF {m[1].strip()} {gh}-{ga} {m[4].strip()}\tpacote: '
                        + ', '.join(f"{h} {x['gols_mandante']}-{x['gols_visitante']} {a} {x['resultado_especial']}"
                                    f" {x['observacao'][:80]}" for x in cand))
with open('revisao/NZL2/rsssf_jogos.txt', 'w', encoding='utf-8') as f:
    f.write(str(dict(tot)) + '\n\nDatas que a RSSSF daria (jogos com placar igual e data no texto), por ano e grupo:\n')
    for (a, g), n in sorted(datas_por.items()):
        f.write(f'{a}\t{g}\t{n}\n')
    f.write('\nDiferenças:\n' + '\n'.join(difs) + '\n')
print(dict(tot), sum(datas_por.values()), 'datas')
