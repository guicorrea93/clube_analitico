"""Revisão QAT1 (26/12/2026): classificação final do pacote da qat-1 (pasta extraída do commit 084313d39) x a tabela do
site da liga (qsl.qa, arquivo de cada temporada, 2008/09 a 2025/26, baixado pela coleta em data/coleta/qat-1/qsl/;
a coleta usou só o campeão, o vice e os artilheiros). No json do qsl.qa, "d" = derrotas e "e" = empates.
Uso (raiz): python -I revisao/QAT1/comparar_qsl.py <pasta do pacote>"""
import csv, json, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
sys.path.insert(0, 'revisao/QAT1')
from comparar_enwiki import clube  # noqa: E402

cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
ok = dif = 0
for fim in range(2009, 2027):
    t = f'{fim - 1}/{str(fim)[2:]}'
    d = json.load(open(f'data/coleta/qat-1/qsl/arquivo_{fim}.json', encoding='utf-8'))
    for x in d['tabela']:
        n = clube(x['clube'])
        r = cf[t].get(n)
        q = (x['pos'], x['v'], x['e'], x['d'], x['gp'], x['gc'], x['pontos'])
        p = (int(r['posicao']), int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']), int(r['pontos'])) if r else None
        if p != q:
            dif += 1
            print(t, n, '| pacote', p, '| qsl.qa', q)
        else:
            ok += 1
    if len(d['tabela']) != len(cf[t]):
        print(t, 'clubes: qsl.qa', len(d['tabela']), 'pacote', len(cf[t]))
print('linhas iguais:', ok, '| diferentes:', dif)
