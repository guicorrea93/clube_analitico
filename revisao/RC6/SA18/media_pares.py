"""SA18: pares vizinhos da classificacao_final com os mesmos pontos em que a média de gols (gp/gc) inverteria a ordem do
pacote, por edição até 1970; diz se a edição tem tabela publicada (fase sem grupo) e a ordem dela para o par.
Uso: python -I -X utf8 media_pares.py <dir_pacotes> slug..."""
import csv, sys, os, collections, re
D = sys.argv[1]
def med(r):
    gp, gc = int(r['gols_pro'] or 0), int(r['gols_contra'] or 0)
    return gp / gc if gc else float('inf')
for s in sys.argv[2:]:
    cf = collections.defaultdict(list); tp = collections.defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(D, s, 'classificacao_final.csv'), encoding='utf-8')): cf[r['temporada']].append(r)
    for r in csv.DictReader(open(os.path.join(D, s, 'tabelas_publicadas.csv'), encoding='utf-8')):
        if r['grupo'] == '': tp[r['temporada']].setdefault(r['clube'], int(r['posicao'] or 999))
    n = collections.Counter()
    for t, rows in cf.items():
        a = int(re.match(r'\d{4}', t).group())
        if a > 1970: continue
        rows.sort(key=lambda r: int(r['posicao']))
        for x, y in zip(rows, rows[1:]):
            if x['pontos'] != y['pontos'] or x['jogos'] != y['jogos']: continue
            if x['situacao'] in ('campeao',) : continue
            if med(y) > med(x):
                pag = tp.get(t, {})
                if x['clube'] in pag and y['clube'] in pag:
                    q = 'página: ' + ('como o pacote' if pag[x['clube']] < pag[y['clube']] else 'como a média')
                else: q = 'sem tabela da página'
                n[q] += 1
                print(s, t, f"{x['posicao']}/{y['posicao']}", x['clube'], f"{x['gols_pro']}:{x['gols_contra']}", '>', y['clube'], f"{y['gols_pro']}:{y['gols_contra']}", '|', q)
    print(s, dict(n))
