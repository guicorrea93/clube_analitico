# INVS (revisão RC6, 30/12/2026): resume os pacotes da América do Sul (fases, grupos, nomes oficiais, observações)
# e lista as linhas do inventário por país. Só leitura. Uso: python resumo_pacotes.py <dir_saida> <competicoes.csv>
import csv, json, os, sys, collections, re
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
saida, comp = sys.argv[1], sys.argv[2]
PAISES = ['arg','bol','bra','chi','col','ecu','par','per','uru','ven']
rows = list(csv.DictReader(open(comp, encoding='utf-8'), delimiter=';'))
for p in PAISES:
    out = open(os.path.join(saida, f'pac_{p}.txt'), 'w', encoding='utf-8')
    for slug in sorted(os.listdir(os.path.join(RAIZ, 'data', 'coleta'))):
        if not slug.startswith(p + '-'): continue
        d = os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote')
        if not os.path.isdir(d): continue
        try: cj = json.load(open(os.path.join(d, 'competicao.json'), encoding='utf-8'))
        except Exception: cj = {}
        out.write(f'##### {slug} | {cj.get("nome")} | {cj.get("observacao","")}\n')
        ed = list(csv.DictReader(open(os.path.join(d, 'edicoes.csv'), encoding='utf-8')))
        if ed: out.write(f'  edicoes {len(ed)}: {ed[0]["temporada"]} .. {ed[-1]["temporada"]}\n')
        noms = collections.Counter(re.sub(r'\d{4}(/\d{2,4})?', '#', e.get('nome_oficial') or '') for e in ed)
        out.write('  nomes: ' + ' | '.join(f'{k} ({v})' for k, v in noms.most_common()) + '\n')
        for e in ed:
            ob = (e.get('observacao') or '')
            if ob: out.write(f'   [{e["temporada"]}] {ob[:400]}\n')
        pf = os.path.join(d, 'partidas.csv')
        if os.path.exists(pf):
            fg = collections.defaultdict(set)
            n = 0
            for r in csv.DictReader(open(pf, encoding='utf-8')):
                n += 1
                fg[(r.get('fase') or '')].add(r.get('grupo') or '')
            out.write(f'  partidas {n}\n')
            for f, gs in sorted(fg.items()):
                gs = sorted(g for g in gs if g)
                out.write(f'   fase: {f} | grupos: {"; ".join(gs)[:600]}\n')
    out.close()
    out = open(os.path.join(saida, f'inv_{p}.txt'), 'w', encoding='utf-8')
    for r in rows:
        if r['pais'].lower() != p: continue
        out.write(f"{r['id']} | {r['escopo']} {r['uf']} | {r['nome']} | div {r['divisao']} | {r['tipo']} | {r['inicio']}-{r['fim']} | {r['situacao']} | slug {r['slug']} | parte_de {r['parte_de']}\n    OBS: {r['observacao']}\n    FONTE: {r['fonte']}\n")
    out.close()
