"""Revisão TAH2 (23/12/2026): pontos da classificação e das tabelas publicadas do PACOTE da tah-2 conferidos com a pontuação da
edição (pontos_vitoria/empate/derrota de edicoes.csv, 4-2-1 ou 3-2-1) + ajuste_pontos. Só leitura.
Uso (raiz): python -I revisao/TAH2/pontos.py [slug]"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1] if len(sys.argv) > 1 else 'tah-2'
P = f'data/coleta/{S}/pacote/'
ed = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
n = ok = 0
for arq in ('classificacao_final.csv', 'tabelas_publicadas.csv'):
    for r in csv.DictReader(open(P + arq, encoding='utf-8')):
        if r['vitorias'] == '' or r['pontos'] == '':
            continue
        e = ed[r['temporada']]
        pv, pe, pd = (int(e[k] or d) for k, d in (('pontos_vitoria', 3), ('pontos_empate', 1), ('pontos_derrota', 0)))
        v, em, d = int(r['vitorias']), int(r['empates']), int(r['derrotas'])
        aj = int(r.get('ajuste_pontos') or 0)
        calc = v * pv + em * pe + d * pd + aj
        n += 1
        msg = []
        if r['jogos'] and v + em + d != int(r['jogos']):
            msg.append(f'V+E+D {v + em + d} != J {r["jogos"]}')
        if calc != int(r['pontos']):
            msg.append(f'pontos {r["pontos"]} != {v}*{pv}+{em}*{pe}+{d}*{pd}{aj:+d} = {calc}')
        if msg:
            print(arq, r['temporada'], r.get('fase', ''), r.get('grupo', ''), r['posicao'], r['clube'], '; '.join(msg))
        else:
            ok += 1
print(f'{ok} de {n} linhas com a conta certa', file=sys.stderr)
