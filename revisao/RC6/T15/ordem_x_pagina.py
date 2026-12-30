"""RC6/T15 (30/12/2026): nas edições de fase única em liga (pontos corridos, sem grupos), a ordem da classificacao_final do
pacote x a ordem da tabela publicada da página (tabelas_publicadas.csv, 1ª cópia da fase). Mostra as edições em que a
ordem difere, a menor posição que difere e se os pontos/jogos das linhas trocadas são iguais (empate que a página
desfez de outro jeito) ou não. Só leitura. Uso: python -I -X utf8 revisao/RC6/T15/ordem_x_pagina.py PACOTES slug..."""
import csv, os, sys, collections
PAC = sys.argv[1]
def ler(s, f):
    p = os.path.join(PAC, s, 'pacote', f)
    return list(csv.DictReader(open(p, encoding='utf-8'))) if os.path.exists(p) else []
for s in sys.argv[2:]:
    fases = collections.defaultdict(list)
    for r in ler(s, 'fases.csv'): fases[r['temporada']].append(r)
    cf = collections.defaultdict(list)
    for r in ler(s, 'classificacao_final.csv'): cf[r['temporada']].append(r)
    tp = collections.defaultdict(list); vist = set()
    for r in ler(s, 'tabelas_publicadas.csv'):
        k = (r['temporada'], r['fase'], r['grupo'], r['clube'])
        if k in vist: continue
        vist.add(k); tp[(r['temporada'], r['fase'], r['grupo'])].append(r)
    n = 0
    for t, fs in fases.items():
        if len(fs) != 1 or fs[0]['tipo'] != 'liga': continue
        pub = tp.get((t, fs[0]['fase'], ''))
        if not pub or not cf.get(t): continue
        po = [r['clube'] for r in sorted(pub, key=lambda r: int(r['posicao'] or 999))]
        co = [r['clube'] for r in sorted(cf[t], key=lambda r: int(r['posicao'] or 999)) if r['clube'] in po]
        if po == co: continue
        i = next((i for i, (a, b) in enumerate(zip(po, co)) if a != b), len(co))
        if i == len(co): continue
        pp = {r['clube']: (r['jogos'], r['pontos']) for r in pub}
        trocas = [(i + 1, po[i], co[i], pp[po[i]], pp.get(co[i])) for i in range(len(co)) if po[i] != co[i]]
        igual = all(x[3] == x[4] for x in trocas)
        n += 1
        print(s, t, 'difere desde a posição', i + 1, 'EMPATE (mesmos J e pts)' if igual else 'J/PTS DIFERENTES', trocas[:6])
    print(s, 'edições de fase única com ordem diferente da página:', n)
