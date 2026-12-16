"""Revisão BOT1: tabelas finais das Wikipédias en e fr (artigos de temporada) x classificacao_final.csv do pacote bot-1:
posição, clube, J V E D GP GC Pts. Só leitura. Uso (raiz): python -I revisao/BOT1/wiki_x_pacote.py > revisao/BOT1/wiki_x_pacote.txt"""
import csv, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/BOT1')
from wiki_ler import tabelas
from nomes import nome
sys.stdout.reconfigure(encoding='utf-8')
cf = defaultdict(list)
for r in csv.DictReader(open('data/coleta/bot-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
tot = Counter()
for (lg, t), tab in sorted(tabelas().items(), key=lambda x: (x[0][1], x[0][0])):
    pac = {r['clube']: r for r in cf.get(t, [])}
    difs = []
    for w in tab:
        n = nome(w['nome'])
        tot['linhas'] += 1
        p = pac.get(n)
        if not p:
            difs.append(f"  {w['pos']:>2} {w['nome']} ({n}): FORA DO PACOTE"); tot['fora'] += 1; continue
        wv = (w['pos'], w['j'], w['v'], w['e'], w['d'], w['gp'], w['gc'], w['pts'])
        pv = tuple(int(p[k]) if p[k] not in ('', None) else None for k in ('posicao', 'jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos'))
        if wv == pv:
            tot['iguais'] += 1
        else:
            o = []
            nomes = ('pos', 'J', 'V', 'E', 'D', 'GP', 'GC', 'Pts')
            for a, b, k in zip(wv, pv, nomes):
                if a != b:
                    o.append(f'{k} wiki {a} pacote {b}')
            difs.append(f"  {n}: " + '; '.join(o) + (f" [status wiki {w['status']}]" if w['status'] else '') + f" situação pacote {p['situacao']}")
            tot['dif'] += 1
            if wv[0] != pv[0]: tot['pos_dif'] += 1
            if wv[1:] != pv[1:]: tot['num_dif'] += 1
    w1 = nome(tab[0]['nome']); w2 = nome(tab[1]['nome'])
    p1 = next((r['clube'] for r in cf[t] if r['posicao'] == '1'), None); p2 = next((r['clube'] for r in cf[t] if r['posicao'] == '2'), None)
    print(f"{lg} {t}: {len(tab)} linhas; 1º/2º wiki {w1} / {w2}; pacote {p1} / {p2}; {len(difs)} diferenças")
    for d in difs:
        print(d)
print(dict(tot))
