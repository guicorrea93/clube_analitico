# SA21: a tabela (tab) de cada edição no site x classificacao_final de 29166d9b6, bcba5894 e ec0e20ca; jogos (placar e mando) da chi-1
import csv, io, json, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
COMS = ['29166d9b6', 'bcba5894', 'ec0e20ca']
def ler(c, slug, arq):
    t = subprocess.run(['git', 'show', f'{c}:data/coleta/{slug}/pacote/{arq}.csv'], capture_output=True, check=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))
for slug in 'arg-1 arg-2 chi-1 chi-2'.split():
    t = open(f'{S}/site_{slug}.js', encoding='utf-8').read()
    d = json.loads(t[t.index('{'):t.rindex('}') + 1])
    site = {str(e['id']): e for e in d['EDS']}
    print('=' * 10, slug, 'edições no site', len(site))
    cls = {c: defaultdict(dict) for c in COMS}
    for c in COMS:
        for r in ler(c, slug, 'classificacao_final'): cls[c][r['temporada']][r['clube']] = r
    iguais = Counter()
    for c in COMS:
        for tmp, e in site.items():
            tab = {x[0]: x for x in e['tab']}
            p = cls[c].get(tmp, {})
            ok = all(str(x[1]) == p.get(cl, {}).get('posicao') and str(x[2]) == p.get(cl, {}).get('jogos') and str(x[3]) == p.get(cl, {}).get('vitorias') and str(x[6]) == p.get(cl, {}).get('gols_pro') for cl, x in tab.items()) and len(tab) == len(p)
            iguais[c] += ok
            if not ok and c == COMS[1]:
                dif = [(cl, x[1:8], p.get(cl, {}).get('posicao'), p.get(cl, {}).get('jogos'), p.get(cl, {}).get('vitorias'), p.get(cl, {}).get('gols_pro')) for cl, x in tab.items() if str(x[1]) != p.get(cl, {}).get('posicao') or str(x[2]) != p.get(cl, {}).get('jogos') or str(x[6]) != p.get(cl, {}).get('gols_pro')]
                print('  site x bcba5894 difere', tmp, len(tab), len(p), dif[:4])
    print('  edições iguais à tabela do site:', dict(iguais))
    # campeão/vice
    for c in COMS:
        ed = {r['temporada']: r for r in ler(c, slug, 'edicoes')}
        cv = sum(1 for e in d['ED'] if str(e['ano']) in ed and (e['campeao'] or '') == ed[str(e['ano'])]['campeao'] and (e.get('vice') or '') == ed[str(e['ano'])]['vice'])
        print('  campeão e vice iguais', c, cv, 'de', len(d['ED']))
