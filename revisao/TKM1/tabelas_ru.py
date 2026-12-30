"""Revisão TKM1 (30/12/2026): classificação final do pacote (pasta dada, commit 330f3215b) contra as tabelas dos artigos
de temporada da Wikipédia ru (cache da coleta, data/cache/ruwiki-tkm-1/, só leitura). Casa cada linha do pacote pela
posição e pelos números (J V E D GP GC P) com qualquer tabela do artigo. Uso (raiz):
python -I revisao/TKM1/tabelas_ru.py <pasta do pacote>"""
import csv, glob, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
cf = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], []).append(r)
LIN = re.compile(r"^\|\s*(\d+)\.?\s*\|\|.*?\|\|\s*(\d+)\s*\|\|\s*(\d+)\s*\|\|\s*(\d+)\s*\|\|\s*(\d+)\s*\|\|\s*(\d+)\s*\|\|\s*(\d+)\s*\|\|\s*'*(-?\d+)", re.M)
tot = iguais = 0
for f in sorted(glob.glob('data/cache/ruwiki-tkm-1/temporada-*.txt')):
    ano = os.path.basename(f)[10:-4]
    temp = ano if '-' not in ano else ano[:4] + '/' + ano[-2:]
    if temp not in cf:
        continue
    t = open(f, encoding='utf-8').read()
    ru = [tuple(int(x) for x in m.groups()) for m in LIN.finditer(t)]
    numeros = {r[1:] for r in ru}
    pos_num = {(r[0],) + r[1:] for r in ru}
    dif = []
    for r in cf[temp]:
        if not r['jogos']:
            continue
        k = tuple(int(r[c]) for c in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos'))
        tot += 1
        if k in numeros:
            iguais += 1
            if (int(r['posicao']),) + k not in pos_num:
                dif.append(f"{r['posicao']} {r['clube']} números iguais, posição diferente")
        else:
            dif.append(f"{r['posicao']} {r['clube']} {k}")
    print(temp, 'linhas ru:', len(ru), 'diferenças:', len(dif))
    for d in dif:
        print('   ', d)
print('total', tot, 'iguais', iguais)
