"""Revisão MTQ1/GLP1 (24/12/2026): rebaixados do pacote contra a palavra "Relegated" nas linhas da própria tabela publicada
(a da linha citada em tabelas_publicadas.csv), e as notas "not relegated"/"remain(ed) with 14 clubs" do bloco da tabela.
Lê as páginas com ler_rsssf.linhas() da própria coleta (só leitura). Uso (raiz): python -I revisao/MTQ1/rebaixados_tabela.py <slug>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
sys.path.insert(0, f'coleta/{S}'); sys.path.insert(1, 'coleta/comum-concacaf')
import ler_rsssf
P = f'data/coleta/{S}/pacote/'
reb = defaultdict(set)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['situacao'] == 'rebaixado':
        reb[r['temporada']].add(r['clube'])
tabs = defaultdict(dict)   # temporada -> (pag, linha) -> {nome_fonte: clube}
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    m = re.search(r'\((\w+), linha (\d+)\)', r['fonte'])
    if m:
        tabs[r['temporada']].setdefault((m.group(1), int(m.group(2))), {})[r['nome_fonte']] = r['clube']
for t in sorted(set(tabs) | set(reb)):
    na_tab, notas = set(), []
    for (pag, n), nomes in tabs.get(t, {}).items():
        ls = ler_rsssf.linhas(pag)
        i = n - 1
        while i < len(ls) and not ls[i].strip():
            i += 1
        k, brancos = i, 0
        while k < len(ls) and brancos < 3 and k < i + 40:
            l = ls[k]
            brancos = brancos + 1 if not l.strip() else 0
            if re.search(r'(?i)relegated', l) and not re.search(r'(?i)not relegated|remain', l):
                for nf, c in nomes.items():
                    if re.search(r'^\s*\d{1,2}\.\s*' + re.escape(nf), l):
                        na_tab.add(c)
            if re.search(r'(?i)not (be )?relegated|remain(ed)? with|reprieve|readmit|kept? \d+ clubs|keep 14', l):
                notas.append(f'{pag}:{k + 1}: {l.strip()}')
            k += 1
    a, b = reb.get(t, set()), na_tab
    if a != b or notas:
        print(f'{t}: pacote marca {sorted(a)} | "Relegated" na tabela {sorted(b)}' + (f' | só no pacote: {sorted(a - b)}' if a - b else '') + (f' | só na tabela: {sorted(b - a)}' if b - a else ''))
        for x in notas:
            print('    nota:', x)
