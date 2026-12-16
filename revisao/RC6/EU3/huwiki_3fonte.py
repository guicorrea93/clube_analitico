"""RC6 EU3 (HUN1-009, 3ª fonte): matriz da Wikipédia húngara (data/cache/revisao/RC6/EU3/huwiki/) x jogos do pacote nas
temporadas cujas matrizes não fecham (1905, 1932/33, 1938/39, 1942/43, 1943/44, 1972/73; 1985/86 do cache HUN1). Para cada
placar diferente: com o placar húngaro, os dois clubes passam a fechar com a tabela publicada (Wikipédia en)?
Uso (raiz): python -I -B revisao/RC6/EU3/huwiki_3fonte.py > revisao/RC6/EU3/huwiki_3fonte.txt"""
import csv, glob, json, os, re, sys
from collections import defaultdict

sys.path.insert(0, 'revisao/HUN1')
sys.stdout.reconfigure(encoding='utf-8')
import comparar_huwiki as ch  # noqa: E402  (só parse e mapa; o main não roda no import)

P = 'data/coleta/hun-1/pacote'
pub = defaultdict(dict)
for r in csv.DictReader(open(f'{P}/tabelas_publicadas.csv', encoding='utf-8')):
    if 'wikipedia' in r['fonte']:
        pub[r['temporada']][r['clube']] = tuple(int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))


def tabela(jogos):
    tb = defaultdict(lambda: [0] * 6)
    for (h, v), (a, b) in jogos.items():
        for c, x, y in ((h, a, b), (v, b, a)):
            t = tb[c]
            t[0] += 1
            t[1 if x > y else 2 if x == y else 3] += 1
            t[4] += x
            t[5] += y
    return {c: tuple(t) for c, t in tb.items()}


arqs = sorted(glob.glob('data/cache/revisao/RC6/EU3/huwiki/*.json')) + ['data/cache/revisao/HUN1/huwiki/1985-1986-os.json']
for f in arqs:
    nome = os.path.basename(f)[:-5]
    a = re.match(r'(\d{4})(?:-(\d{4}))?', nome)
    t = f"{a.group(1)}/{a.group(2)[2:]}" if a.group(2) else a.group(1)
    w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']
    rows = ch.parse(w)
    clubes = {c for par in ch.pk[t] for c in par}
    nomes = [ch.mapa(al, ex, clubes) for al, ex, _ in rows]
    jp = {k: (int(r['gols_mandante']), int(r['gols_visitante'])) for k, r in ch.pk[t].items() if r['gols_mandante'] != ''}
    jh = dict(jp)
    difs = []
    for i, (al, ex, cells) in enumerate(rows):
        for j, c in enumerate(cells):
            mm = re.match(r"'*(\d+)\s*[-–:]\s*(\d+)", c)
            if i == j or not mm or j >= len(nomes) or not nomes[i] or not nomes[j]:
                continue
            k = (nomes[i], nomes[j])
            if k in jp and jp[k] != (int(mm.group(1)), int(mm.group(2))):
                jh[k] = (int(mm.group(1)), int(mm.group(2)))
                difs.append(f'{k[0]} x {k[1]}: pacote {jp[k][0]}-{jp[k][1]} | hu {mm.group(1)}-{mm.group(2)}')
    tp, th = tabela(jp), tabela(jh)
    fp = sum(1 for c in pub[t] if tp.get(c) == pub[t][c])
    fh = sum(1 for c in pub[t] if th.get(c) == pub[t][c])
    print(f'### {t}: linhas hu {len(rows)}, sem mapa {[ex for (al, ex, _), n in zip(rows, nomes) if not n]}; placares diferentes {len(difs)}; '
          f'clubes que fecham com a tabela publicada (en): pacote {fp}/{len(pub[t])}, com o placar hu {fh}/{len(pub[t])}')
    for d in difs:
        print('   ', d)
    for c in pub[t]:
        if th.get(c) != pub[t][c]:
            print(f'    não fecha com hu: {c} jogos {th.get(c)} | publicada {pub[t][c]}')
