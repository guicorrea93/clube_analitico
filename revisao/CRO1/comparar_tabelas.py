"""Revisão CRO1: classificação final do pacote x tabelas oficiais da hnl.hr (última fase: grupo do título + grupo de
rebaixamento; 1995/96: liga za prvaka + liga za "A"; 3 turnos: "završni dio"). Também campeão e vice de edicoes.csv.
Uso (raiz): python -I revisao/CRO1/comparar_tabelas.py > revisao/CRO1/comparar_tabelas.txt"""
import csv, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/CRO1'); sys.stdout.reconfigure(encoding='utf-8')
import hnl
from comparar_hnl import nome_tab

P = 'data/coleta/cro-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
ident = numeros = ordem = 0
for t in hnl.TEMPS:
    tabs = hnl.ler(t)['tabelas']
    fin = [(f, l) for f, l in tabs if 'PRVAKA' in f or 'OSTANAK' in f or 'ZA "A"' in f or 'ZAVR' in f]
    if not fin:
        fin = [tabs[-1]]
    ofi = []
    for f, l in fin:
        for r in l:
            ofi.append(dict(r, nome=nome_tab(t, r['clube']), fase=f))
    pk = sorted(cf[t], key=lambda r: int(r['posicao']))
    e = eds[t]
    print(f"===== {t}: oficial {len(ofi)} ({' + '.join(f for f, _ in fin) or 'tabela única'}), pacote {len(pk)}; campeão {e['campeao']}, vice {e['vice']}")
    if ofi[0]['nome'] != e['campeao']:
        print(f"  CAMPEAO oficial {ofi[0]['nome']} x pacote {e['campeao']}")
    if len(ofi) > 1 and ofi[1]['nome'] != e['vice']:
        print(f"  VICE oficial {ofi[1]['nome']} x pacote {e['vice']}")
    dif = False
    for i in range(max(len(ofi), len(pk))):
        o = ofi[i] if i < len(ofi) else None
        p = pk[i] if i < len(pk) else None
        on = o['nome'] if o else None
        pn = p['clube'] if p else None
        ov = [o[k] for k in ('j', 'v', 'e', 'd', 'gp', 'gc', 'pts')] if o else None
        pv = [int(p[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')] if p else None
        if on != pn:
            dif = True; ordem += 1
            print(f"  ORDEM {i+1}º oficial {on} {ov} ({o['clube'] if o else ''}) | pacote {pn} {pv}")
        elif ov != pv:
            dif = True; numeros += 1
            print(f"  NUM   {i+1}º {pn}: oficial {ov} | pacote {pv} (ajuste {p['ajuste_pontos']}; {p['situacao']})")
    if not dif:
        ident += 1
        print('  idêntica')
print(f'idênticas {ident} de {len(hnl.TEMPS)}; linhas com ordem diferente {ordem}; linhas com números diferentes {numeros}')
