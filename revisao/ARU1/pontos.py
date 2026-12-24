"""Revisão do grupo de 24/12/2026: confere pontos = V*pv + E*pe + D*pd + ajuste nas linhas completas da classificação,
com a pontuação de edicoes.csv (pontos_empate e pontos_derrota quando existem). Só leitura.
Uso (raiz): python -I revisao/ARU1/pontos.py <slug>"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
ed = {e['temporada']: e for e in csv.DictReader(open(f'data/coleta/{S}/pacote/edicoes.csv', encoding='utf-8'))}
n = ruins = 0
for r in csv.DictReader(open(f'data/coleta/{S}/pacote/classificacao_final.csv', encoding='utf-8')):
    if '' in (r['vitorias'], r['empates'], r['derrotas'], r['pontos']):
        continue
    e = ed[r['temporada']]
    pv = int(e['pontos_vitoria'] or 2); pe = int(e.get('pontos_empate') or 1); pd = int(e.get('pontos_derrota') or 0)
    calc = int(r['vitorias']) * pv + int(r['empates']) * pe + int(r['derrotas']) * pd + int(r['ajuste_pontos'] or 0)
    n += 1
    if calc != int(r['pontos']):
        ruins += 1
        print(S, r['temporada'], r['posicao'], r['clube'], f"{r['vitorias']}-{r['empates']}-{r['derrotas']}", 'pts', r['pontos'],
              'calc', calc, f'({pv}-{pe}-{pd}, aj {r["ajuste_pontos"]})', r['observacao'][:80])
print(S, 'linhas completas:', n, '| pontos que não fecham:', ruins)
