"""Revisão DMA1 (24/12/2026, revisor cc; cópia de revisao/GRN1/cc_wiki_tabelas.py): tabelas das páginas de temporada da Wikipédia en (Sports table, ou tabela em
texto) contra a classificacao_final do pacote, pela posição (V-E-D, gols, nome). Só leitura.
Uso (raiz): python -I revisao/GRN1/cc_wiki_tabelas.py <slug> <PREFIXO> <temporada>=<arquivo.json> [...]"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
S, PFX = sys.argv[1], sys.argv[2]
C = {}
for r in csv.DictReader(open(f'data/coleta/{S}/pacote/classificacao_final.csv', encoding='utf-8')):
    C.setdefault(r['temporada'], []).append(r)
ok = tot = 0
for arg in sys.argv[3:]:
    t, f = arg.split('=')
    w = json.load(open(f'data/cache/revisao/{PFX}/{f}', encoding='utf-8'))['parse']['wikitext']['*']
    linhas = []
    ordem = re.search(r'team1=.*', w)
    if 'win_' in w and ordem:
        cods = re.findall(r'team\d+\s*=\s*(\w+)', w[ordem.start():ordem.start() + 600])
        for c in cods:
            g = lambda k: int(re.search(rf'{k}_{c}\s*=\s*(\d+)', w).group(1))
            nome = re.search(rf'name_{c}\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]|name_{c}\s*=\s*([^\n|]+)', w)
            linhas.append(((nome.group(1) or nome.group(2)).strip(), g('win'), g('draw'), g('loss'), g('gf'), g('ga')))
    else:
        for m in re.finditer(r'^\s*\d+\.\s*(?:\[\[(?:[^|\]]*\|)?([^\]]+)\]\]|(\S.*?))\s+\d+\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)', w, re.M):
            linhas.append(((m.group(1) or m.group(2)).strip(), *map(int, m.groups()[2:])))
    pac = sorted(C.get(t, []), key=lambda r: int(r['posicao']))
    for i, (n, v, e, d, gp, gc) in enumerate(linhas):
        tot += 1
        r = pac[i] if i < len(pac) else None
        igual = r and (int(r['vitorias'] or -1), int(r['empates'] or -1), int(r['derrotas'] or -1), int(r['gols_pro'] or -1), int(r['gols_contra'] or -1)) == (v, e, d, gp, gc)
        ok += bool(igual)
        print(t, i + 1, 'OK ' if igual else 'DIF', f'en: {n} {v}-{e}-{d} {gp}-{gc}', '| pacote:', r and f"{r['clube']} {r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}-{r['gols_contra']} {r['situacao']}")
print('iguais', ok, 'de', tot)
