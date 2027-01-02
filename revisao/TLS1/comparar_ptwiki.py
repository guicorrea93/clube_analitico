"""Revisão TLS1 (02/01/2027): tabela final do pacote x tabela da Wikipédia pt (artigos "Campeonato Timorense de Futebol de <ano>",
fonte que a coleta não usou; data/cache/revisao/TLS1/pt_<ano>.json). Casa pela posição. Uso: python -I revisao/TLS1/comparar_ptwiki.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
cf = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], {})[int(r['posicao'])] = r
ANOS = {'2015': '2016', '2017': '2017', '2018': '2018', '2019': '2019', '2020': '2021', '2022': '2023', '2025': '2025', '2026': '2026'}
tot = ok = 0
for a, temp in ANOS.items():
    t = json.load(open(f'data/cache/revisao/TLS1/pt_{a}.json', encoding='utf-8'))['parse']['wikitext']['*']
    for m in re.finditer(r'\{\{Fb cl2 team\s*\|p=\s*(\d+)\s*\|t=(.*?)\|w=\s*(\d+)\s*\|d=\s*(\d+)\s*\|l=\s*(\d+)\s*\|gf=\s*(\d+)\s*\|ga=\s*(\d+)', t):
        p, nome, w, d, l, gf, ga = m.groups()
        r = cf.get(temp, {}).get(int(p))
        if not r:
            print(temp, p, 'sem linha no pacote', nome); continue
        tot += 1
        pac = (r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'])
        if pac == (w, d, l, gf, ga): ok += 1
        else: print(f'{temp} {p}º pacote {r["clube"]} {pac} | pt {re.sub(r"[\[\]\']", "", nome).strip()} {(w, d, l, gf, ga)}')
print(f'linhas comparadas {tot}, iguais {ok}')
