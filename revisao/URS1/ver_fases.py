import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
from ru_tabelas import tabelas
sys.stdout.reconfigure(encoding='utf-8')
slug, temp = sys.argv[1], sys.argv[2]
P = 'URS1' if slug == 'urs-1' else 'RUS1'
tit = json.load(open(f'revisao/{P}/titulos_ruwiki.json', encoding='utf-8'))
ed = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
if slug == 'urs-1': tit = [t for t in tit if t[0] >= '1936']
t = dict(zip(ed, [x[1] for x in tit]))[temp]
m = {a: max(c, key=c.get) for a, c in json.load(open(f'revisao/{P}/mapa_artigos.json', encoding='utf-8')).items()}
for sec, rows in tabelas(wikitext(P, t)):
    print('--', sec)
    for x in rows:
        print(f"   {x['pos']} {m.get(x['artigo'], x['nome'])} {x['j']}-{x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} {x['pts']} {x['ajuste'] or ''} {'REB' if 'ffcccc' in x['cor'].lower() or 'ffc' in x['cor'].lower() else ''}")
print('== pacote')
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    if r['temporada'] == temp:
        print(f"   {r['posicao']} {r['clube']} {r['jogos']}-{r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}-{r['gols_contra']} {r['pontos']} {r['ajuste_pontos']} {r['situacao']} | {r['observacao'][:150]}")
