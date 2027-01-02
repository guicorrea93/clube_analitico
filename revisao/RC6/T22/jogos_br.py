"""RC6/T22 (02/01/2027; novo, de RC6/T21/jogos_pacote.py): Brasil pelo 518a58421. partidas.csv do pacote da base do site
(a de cada liga, como revisao/RC6/BR32/comum.py: f0a64d701, 6121ddd97 ou dfd9b513) x 518a58421, casando por (temporada,
mandante, visitante, data, placar, resultado_especial), sem o id. O que saiu e o que entrou; e, juntando por (temporada,
mandante, visitante), o que só mudou (data, placar ou código). Como banco = pacote 518a58421 e o site antes = a base, é o
que mudou no banco. Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/jogos_br.py [slug ...]"""
import csv, io, subprocess, sys, collections
F0 = "f0a64d701"; SITE = {}
for s in "ac al ap ce df es go ms mt pb pe pi pr rj ro rr sp to".split(): SITE[f"bra-{s}-1"] = F0
for s in ["bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]: SITE[s] = F0
for s in "am ba ma mg pa rs sc se".split(): SITE[f"bra-{s}-1"] = "6121ddd97"
SITE["bra-rn-1"] = "dfd9b513"
B_ = "518a58421"
def L(rev, s):
    r = subprocess.run(['git', 'show', f'{rev}:data/coleta/{s}/pacote/partidas.csv'], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8')))) if r.returncode == 0 else None
# renomeações que já estavam no ar (o cadastro do banco e o site de antes já têm o nome novo; só o pacote da base tem o velho)
NOME = {'Atl. Três Corações': 'Atlético Três Corações', 'Nacional Atl. Muriaé': 'Nacional de Muriaé', '13 De Maio': '13 de Maio'}
n_ = lambda x: NOME.get(x, x)
k = lambda r: (r['temporada'], n_(r['mandante']), n_(r['visitante']), r.get('data') or '', r['gols_mandante'], r['gols_visitante'], r.get('resultado_especial') or '')
for s in (sys.argv[1:] or sorted(SITE)):
    a, b = L(SITE[s], s), L(B_, s)
    ca, cb = collections.Counter(map(k, a)), collections.Counter(map(k, b))
    sa, sb = list((ca - cb).elements()), list((cb - ca).elements())
    ga = collections.defaultdict(list); gb = collections.defaultdict(list)
    for x in sa: ga[x[:3]].append(x)
    for x in sb: gb[x[:3]].append(x)
    oa = {k(r): (r.get('observacao') or '')[:220] for r in a}; ob = {k(r): (r.get('observacao') or '')[:220] for r in b}
    mud, so_a, so_b = [], [], []
    for c in sorted(set(ga) | set(gb)):
        xa, xb = sorted(ga.get(c, [])), sorted(gb.get(c, []))
        n = min(len(xa), len(xb))
        mud += list(zip(xa[:n], xb[:n])); so_a += xa[n:]; so_b += xb[n:]
    print(f'{s} ({SITE[s]}): {len(a)} -> {len(b)} ({len(b) - len(a):+d}); só mudou {len(mud)}; saiu {len(so_a)}; entrou {len(so_b)}')
    for x in so_a: print('   SAIU  ', x, '|', oa.get(x, ''))
    for x in so_b: print('   ENTROU', x, '|', ob.get(x, ''))
    for x, y in mud: print('   MUDOU ', x, '=>', y[3:], '|', ob.get(y, '')[:160])
